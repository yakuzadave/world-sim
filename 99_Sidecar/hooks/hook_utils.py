from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any


HOOK_DIR = Path(__file__).resolve().parent
DEFAULT_ROOT = HOOK_DIR.parent.parent
MAX_CAPTURE = 4000

READ_ONLY_TOOL_MARKERS = (
    "file_search",
    "get_terminal_output",
    "grep_search",
    "list_dir",
    "read_file",
    "semantic_search",
    "view_image",
    "vscode_listcodeusages",
)
WRITE_TOOL_MARKERS = (
    "apply_patch",
    "create_file",
    "edit",
    "editfiles",
    "rename",
    "run_in_terminal",
    "send_to_terminal",
    "write",
    "writefile",
)
TERMINAL_TOOL_MARKERS = ("run_in_terminal", "send_to_terminal", "terminal")
TOOL_NAME_KEYS = ("tool_name", "toolName", "name", "recipient_name")
TOOL_INPUT_KEYS = ("tool_input", "toolInput", "input",
                   "parameters", "arguments", "args")
TOOL_RESPONSE_KEYS = ("tool_response", "toolResponse",
                      "tool_result", "toolResult", "result")
TOOL_WRAPPER_KEYS = (
    "tool",
    "toolUse",
    "tool_use",
    "invocation",
    "request",
    "hookSpecificInput",
)

DIRECT_WRITE_COMMAND_RE = re.compile(
    r">>|>|\b(remove-item|del|erase|rm|set-content|add-content|out-file|"
    r"move-item|copy-item|new-item|ni|sc)\b|"
    r"\b(write_text|write_bytes)\s*\(|\bopen\s*\([^)]*,\s*['\"]w",
    re.IGNORECASE,
)
EXPORT_GENERATOR_RE = re.compile(
    r"\bvantarum(?:\.exe)?\s+(compile-runtime|compile-voyage|report)\b",
    re.IGNORECASE,
)


def load_payload() -> dict[str, Any]:
    try:
        raw = sys.stdin.read()
        value = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        value = {}
    return value if isinstance(value, dict) else {}


def emit_json(data: dict[str, Any]) -> None:
    print(json.dumps(data, ensure_ascii=False))


def project_root(payload: dict[str, Any] | None = None) -> Path:
    payload = payload or {}
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd.strip():
        candidate = Path(cwd).expanduser()
        if candidate.exists():
            return candidate.resolve()

    cwd_path = Path.cwd()
    if (cwd_path / "AGENTS.md").exists() and (cwd_path / "99_Sidecar").exists():
        return cwd_path.resolve()

    return DEFAULT_ROOT


def sidecar_dir(root: Path) -> Path:
    return root / "99_Sidecar"


def venv_bin_dir(root: Path) -> Path:
    windows_scripts = root / ".venv" / "Scripts"
    if windows_scripts.exists():
        return windows_scripts
    return root / ".venv" / "bin"


def executable_command(root: Path, name: str) -> list[str]:
    suffixes = (".exe", ".cmd", ".bat", "") if os.name == "nt" else ("",)
    for suffix in suffixes:
        candidate = venv_bin_dir(root) / f"{name}{suffix}"
        if candidate.exists():
            return [str(candidate)]
    return [name]


def python_command(root: Path) -> list[str]:
    name = "python.exe" if os.name == "nt" else "python"
    candidate = venv_bin_dir(root) / name
    if candidate.exists():
        return [str(candidate)]
    return [sys.executable]


def vantarum_command(root: Path, *args: str) -> list[str]:
    return [*executable_command(root, "vantarum"), *args]


def pytest_command(root: Path) -> list[str]:
    return [*python_command(root), "-B", "-m", "pytest", "-p", "no:cacheprovider", "tests"]


def ruff_command(root: Path) -> list[str]:
    return [*executable_command(root, "ruff"), "check", "--no-cache", "."]


def run_command(command: list[str], cwd: Path, timeout: int = 120) -> dict[str, Any]:
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
            check=False,
            timeout=timeout,
        )
        return {
            "command": command,
            "returncode": result.returncode,
            "stdout": result.stdout[-MAX_CAPTURE:],
            "stderr": result.stderr[-MAX_CAPTURE:],
        }
    except FileNotFoundError as exc:
        return {"command": command, "returncode": 127, "stdout": "", "stderr": str(exc)}
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        if isinstance(stdout, bytes):
            stdout = stdout.decode(errors="replace")
        if isinstance(stderr, bytes):
            stderr = stderr.decode(errors="replace")
        return {
            "command": command,
            "returncode": 124,
            "stdout": stdout[-MAX_CAPTURE:],
            "stderr": stderr[-MAX_CAPTURE:] + "\nCommand timed out.",
        }


def run_vantarum(root: Path, *args: str, timeout: int = 120) -> dict[str, Any]:
    return run_command(vantarum_command(root, *args), root, timeout=timeout)


def iter_dicts(value: Any, *, max_depth: int = 5) -> Iterable[dict[str, Any]]:
    queue: list[tuple[Any, int]] = [(value, 0)]
    while queue:
        item, depth = queue.pop(0)
        if not isinstance(item, dict):
            continue
        yield item
        if depth >= max_depth:
            continue
        for nested in item.values():
            if isinstance(nested, dict):
                queue.append((nested, depth + 1))


def nested_value(payload: dict[str, Any], keys: tuple[str, ...]) -> Any:
    for container in iter_dicts(payload):
        for key in keys:
            if key in container:
                return container[key]
    return {}


def tool_name(payload: dict[str, Any]) -> str:
    value = nested_value(payload, TOOL_NAME_KEYS)
    return value.lower() if isinstance(value, str) else ""


def tool_input(payload: dict[str, Any]) -> Any:
    for key in TOOL_INPUT_KEYS:
        if key in payload:
            return payload[key]
    for wrapper_key in TOOL_WRAPPER_KEYS:
        wrapper = payload.get(wrapper_key)
        if isinstance(wrapper, dict):
            for key in TOOL_INPUT_KEYS:
                if key in wrapper:
                    return wrapper[key]
    return nested_value(payload, TOOL_INPUT_KEYS)


def tool_response(payload: dict[str, Any]) -> Any:
    return nested_value(payload, TOOL_RESPONSE_KEYS)


def extract_patch_paths(strings: Iterable[str]) -> list[str]:
    paths: list[str] = []
    patch_line_re = re.compile(
        r"^\*\*\* (?:Add|Update|Delete) File: (.+)$|^\*\*\* Move to: (.+)$"
    )
    for text in strings:
        for line in text.splitlines():
            match = patch_line_re.match(line.strip())
            if match:
                paths.append(next(group for group in match.groups() if group))
    return paths


def collect_strings(value: Any) -> list[str]:
    strings: list[str] = []

    def visit(item: Any) -> None:
        if isinstance(item, str):
            strings.append(item)
        elif isinstance(item, dict):
            for key, nested in item.items():
                if isinstance(key, str):
                    strings.append(key)
                visit(nested)
        elif isinstance(item, list | tuple):
            for nested in item:
                visit(nested)

    visit(value)
    strings.extend(extract_patch_paths(strings))
    return strings


def collect_target_paths(value: Any) -> list[str]:
    paths: list[str] = []
    path_keys = {"filepath", "filePath", "path", "uri"}

    def visit(item: Any) -> None:
        if isinstance(item, str):
            paths.extend(extract_patch_paths([item]))
        elif isinstance(item, dict):
            for key, nested in item.items():
                if key in path_keys and isinstance(nested, str):
                    paths.append(nested)
                visit(nested)
        elif isinstance(item, list | tuple):
            for nested in item:
                visit(nested)

    visit(value)
    return paths


def payload_strings(payload: dict[str, Any]) -> list[str]:
    return collect_strings({"input": tool_input(payload), "response": tool_response(payload)})


def payload_target_paths(payload: dict[str, Any]) -> list[str]:
    return collect_target_paths(tool_input(payload))


def normalized(text: str) -> str:
    return re.sub(r"/+", "/", text.replace("\\", "/")).lower()


def contains_path(text: str, pattern: str) -> bool:
    value = normalized(text)
    needle = normalized(pattern).strip("/")
    if not needle:
        return False
    return needle in value or f"./{needle}" in value


def any_contains_path(strings: Iterable[str], patterns: Iterable[str]) -> bool:
    return any(contains_path(text, pattern) for text in strings for pattern in patterns)


def command_text(strings: Iterable[str]) -> str:
    return "\n".join(strings)


def is_read_only_tool(name: str) -> bool:
    return any(marker in name for marker in READ_ONLY_TOOL_MARKERS)


def is_write_capable_tool(name: str) -> bool:
    return any(marker in name for marker in WRITE_TOOL_MARKERS)


def is_terminal_tool(name: str) -> bool:
    return any(marker in name for marker in TERMINAL_TOOL_MARKERS)


def command_is_direct_write(command: str) -> bool:
    return bool(DIRECT_WRITE_COMMAND_RE.search(command))


def command_is_export_generator(command: str) -> bool:
    return bool(EXPORT_GENERATOR_RE.search(command))


def command_display(result: dict[str, Any]) -> str:
    command = result.get("command", [])
    if isinstance(command, list):
        return " ".join(str(part) for part in command)
    return str(command)


def result_block(result: dict[str, Any]) -> str:
    return (
        f"Command: {command_display(result)}\n"
        f"Exit code: {result.get('returncode')}\n"
        f"STDOUT:\n{result.get('stdout', '')}\n"
        f"STDERR:\n{result.get('stderr', '')}"
    )

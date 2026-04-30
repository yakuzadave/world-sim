from __future__ import annotations

import json
import re
import sys
from collections.abc import Iterable
from typing import Any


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
    "rename",
    "run_in_terminal",
    "send_to_terminal",
    "write",
)

TERMINAL_TOOL_MARKERS = ("run_in_terminal", "send_to_terminal")
TOOL_NAME_KEYS = ("tool_name", "toolName", "name", "recipient_name")
TOOL_INPUT_KEYS = (
    "tool_input",
    "toolInput",
    "input",
    "parameters",
    "arguments",
    "args",
)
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

DESTRUCTIVE_WORKSPACE_COMMAND_RE = re.compile(
    r"\bgit\s+clean\s+-[a-z]*[xdf][a-z]*\b|"
    r"\brm\s+-rf\b|"
    r"\bremove-item\b(?=[^\n;]*-recurse)(?=[^\n;]*-force)|"
    r"\b(?:remove-item|rm)\b(?=[^\n;]*(?:-recurse|-r|-rf|/s))"
    r"(?=[^\n;]*(?:\s(?:\.|\.\\|\./|\*)\s*$|\s(?:\.|\.\\|\./|\*)\s|['\"](?:\.|\.\\|\./|\*)['\"]))",
    re.IGNORECASE,
)

EXPORT_GENERATOR_RE = re.compile(
    r"\bvantarum(?:\.exe)?\s+(compile-runtime|compile-voyage|report)\b",
    re.IGNORECASE,
)

PROTECTED_RULES = (
    {
        "id": "obsidian-plugin",
        "label": "Obsidian plugin implementation files",
        "patterns": (".obsidian/plugins",),
        "reason": "Plugin files are not part of the Vantarum vault/sidecar workflow unless explicitly requested.",
    },
    {
        "id": "generated-exports",
        "label": "generated export artifacts",
        "patterns": ("09_Exports",),
        "reason": "Generated exports should normally be regenerated from source notes or sidecar code, not hand-edited.",
    },
    {
        "id": "virtual-env",
        "label": "Python virtual environment files",
        "patterns": (".venv",),
        "reason": "The project virtual environment should be recreated with the setup task rather than edited directly.",
    },
)


def load_payload() -> Any:
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        return {}


def emit_json(data: dict[str, Any]) -> None:
    print(json.dumps(data, ensure_ascii=False))


def iter_dicts(value: Any, *, max_depth: int = 4) -> Iterable[dict[str, Any]]:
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


def tool_name(payload: Any) -> str:
    if not isinstance(payload, dict):
        return ""

    for container in iter_dicts(payload):
        for key in TOOL_NAME_KEYS:
            value = container.get(key)
            if isinstance(value, str):
                return value.lower()

    return ""


def tool_input(payload: Any) -> Any:
    if not isinstance(payload, dict):
        return payload

    for key in TOOL_INPUT_KEYS:
        if key in payload:
            return payload[key]

    for wrapper_key in TOOL_WRAPPER_KEYS:
        wrapper = payload.get(wrapper_key)
        if isinstance(wrapper, dict):
            for key in TOOL_INPUT_KEYS:
                if key in wrapper:
                    return wrapper[key]

    pathish_keys = {"command", "filePath", "filepath", "path", "input"}
    if any(key in payload for key in pathish_keys):
        return payload

    return {}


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


def normalized(text: str) -> str:
    return text.replace("\\", "/").lower()


def contains_path(text: str, pattern: str) -> bool:
    value = normalized(text)
    needle = normalized(pattern).strip("/")
    if not needle:
        return False

    variants = {needle, f"./{needle}"}
    before = r"(^|[\s'\"`=:(,;]|/)"
    after = r"(/|$|[\s'\"`),;])"
    return any(
        re.search(before + re.escape(variant) + after, value) is not None
        for variant in variants
    )


def matched_rules(strings: Iterable[str]) -> list[dict[str, Any]]:
    matches: list[dict[str, Any]] = []
    seen: set[str] = set()
    for text in strings:
        for rule in PROTECTED_RULES:
            if rule["id"] in seen:
                continue
            if any(contains_path(text, pattern) for pattern in rule["patterns"]):
                matches.append(rule)
                seen.add(rule["id"])
    return matches


def is_read_only_tool(name: str) -> bool:
    return any(marker in name for marker in READ_ONLY_TOOL_MARKERS)


def is_write_capable_tool(name: str) -> bool:
    return any(marker in name for marker in WRITE_TOOL_MARKERS)


def is_terminal_tool(name: str) -> bool:
    return any(marker in name for marker in TERMINAL_TOOL_MARKERS)


def command_text(strings: Iterable[str]) -> str:
    return "\n".join(strings)


def command_is_direct_write(command: str) -> bool:
    return bool(DIRECT_WRITE_COMMAND_RE.search(command))


def command_is_export_generator(command: str) -> bool:
    return bool(EXPORT_GENERATOR_RE.search(command))


def command_is_destructive_workspace(command: str) -> bool:
    return bool(DESTRUCTIVE_WORKSPACE_COMMAND_RE.search(command))

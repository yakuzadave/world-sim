from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PYTHON = sys.executable
SCRIPTS = ROOT / ".github" / "hooks" / "scripts"


def run_hook(script_name: str, payload: dict[str, object]) -> str:
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        [PYTHON, "-B", str(SCRIPTS / script_name)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
        cwd=ROOT,
        env=env,
    )
    if result.returncode != 0:
        raise AssertionError(
            f"{script_name} exited {result.returncode}: {result.stderr}"
        )
    return result.stdout.strip()


def assert_contains(name: str, actual: str, expected: str) -> None:
    if expected not in actual:
        raise AssertionError(f"{name}: expected {expected!r} in {actual!r}")


def assert_empty(name: str, actual: str) -> None:
    if actual:
        raise AssertionError(f"{name}: expected empty stdout, got {actual!r}")


def assert_autopilot_safe(name: str, actual: str) -> None:
    if '\"permissionDecision\": \"ask\"' in actual:
        raise AssertionError(
            f"{name}: hook must not ask in Autopilot mode: {actual!r}")
    if '\"decision\": \"block\"' in actual:
        raise AssertionError(
            f"{name}: hook must not block in Autopilot mode: {actual!r}")
    if '\"systemMessage\"' in actual:
        raise AssertionError(
            f"{name}: use additionalContext, not systemMessage: {actual!r}")


def main() -> None:
    cases = [
        (
            "nested_payload_generated_export_patch",
            "vantarum_pre_tool_guard.py",
            {
                "hook_event_name": "PreToolUse",
                "toolUse": {
                    "name": "functions.apply_patch",
                    "input": {
                        "input": "*** Begin Patch\n*** Update File: d:\\\\dcarm\\\\Documents\\\\world-sim\\\\09_Exports\\\\runtime_bundle.json\n@@\n"
                    },
                },
            },
            "deny",
        ),
        (
            "terminal_runs_hook_script_allowed",
            "vantarum_pre_tool_guard.py",
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {
                    "command": "python .github/hooks/scripts/test_vantarum_hooks.py"
                },
            },
            "allow",
        ),
        (
            "terminal_direct_writes_hook_policy_allowed",
            "vantarum_pre_tool_guard.py",
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {
                    "command": "Set-Content .github/hooks/example.json '{}'"
                },
            },
            "allow",
        ),
        (
            "terminal_venv_execution_allowed",
            "vantarum_pre_tool_guard.py",
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {"command": ".\\.venv\\Scripts\\vantarum validate --vault ."},
            },
            "allow",
        ),
        (
            "terminal_venv_delete_denied",
            "vantarum_pre_tool_guard.py",
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {"command": "Remove-Item -Recurse -Force .venv"},
            },
            "Blocked destructive workspace command",
        ),
        (
            "terminal_workspace_delete_denied",
            "vantarum_pre_tool_guard.py",
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {"command": "Remove-Item -Recurse -Force ."},
            },
            "Blocked destructive workspace command",
        ),
        (
            "post_ignores_pytest_command",
            "vantarum_post_tool_reminder.py",
            {
                "hook_event_name": "PostToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {
                    "command": ".\\.venv\\Scripts\\python -m pytest -p no:cacheprovider .\\99_Sidecar\\tests"
                },
            },
            "",
        ),
        (
            "post_mentions_export_generator",
            "vantarum_post_tool_reminder.py",
            {
                "hook_event_name": "PostToolUse",
                "tool_name": "functions.run_in_terminal",
                "tool_input": {
                    "command": ".\\.venv\\Scripts\\vantarum compile-runtime --vault . --output .\\09_Exports\\runtime_bundle.json"
                },
            },
            "Generated exports changed",
        ),
    ]

    for name, script, payload, expected in cases:
        actual = run_hook(script, payload)
        assert_autopilot_safe(name, actual)
        if expected:
            assert_contains(name, actual, expected)
        else:
            assert_empty(name, actual)
        print(f"{name}: ok")


if __name__ == "__main__":
    main()

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HOOK_DIR = ROOT / "99_Sidecar" / "hooks"
WORKSPACE_HOOK_DIR = ROOT / ".github" / "hooks"
LEGACY_SCRIPT_DIR = WORKSPACE_HOOK_DIR / "scripts"


def run_hook(script_name: str, payload: dict[str, Any]) -> dict[str, Any]:
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        [sys.executable, "-B", str(HOOK_DIR / script_name)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
        cwd=ROOT,
        env=env,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip(), f"{script_name} produced no JSON output"
    return json.loads(result.stdout)


def script_path_from_command(command: str) -> Path:
    parts = command.replace("\\", "/").split()
    script = next(part for part in parts if part.endswith(".py"))
    return ROOT / script


def assert_autopilot_safe(output: dict[str, Any]) -> None:
    text = json.dumps(output, sort_keys=True)
    assert output.get("continue", True) is True
    assert '"permissionDecision": "ask"' not in text
    assert '"decision": "block"' not in text
    assert '"systemMessage"' not in text


def test_workspace_hook_json_commands_point_to_existing_scripts() -> None:
    for path in WORKSPACE_HOOK_DIR.glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        for commands in data.get("hooks", {}).values():
            for command in commands:
                assert script_path_from_command(
                    command["command"]).exists(), path
                if "windows" in command:
                    assert script_path_from_command(
                        command["windows"]).exists(), path


def test_hook_scripts_do_not_contain_autopilot_blocking_outputs() -> None:
    for directory in (HOOK_DIR, LEGACY_SCRIPT_DIR):
        for path in directory.glob("*.py"):
            if path.name.startswith("test_"):
                continue
            text = path.read_text(encoding="utf-8")
            assert '"ask"' not in text, path
            assert '"decision": "block"' not in text, path
            assert '"continue": False' not in text, path
            assert '"systemMessage"' not in text, path


def test_user_prompt_context_injects_vantarum_guidance() -> None:
    output = run_hook("user_prompt_context.py", {
                      "prompt": "Update Voyage export flow"})

    context = output["hookSpecificOutput"]["additionalContext"]
    assert_autopilot_safe(output)
    assert output["continue"] is True
    assert "Markdown notes are source of truth" in context
    assert "09_Exports" in context


def test_user_prompt_context_noops_for_unrelated_prompt() -> None:
    output = run_hook("user_prompt_context.py", {
                      "prompt": "What is two plus two?"})

    assert output == {"continue": True}


def test_pre_tool_safety_denies_generated_export_patch() -> None:
    output = run_hook(
        "pre_tool_safety.py",
        {
            "hookEventName": "PreToolUse",
            "tool_name": "functions.apply_patch",
            "tool_input": {
                "input": "*** Begin Patch\n"
                "*** Update File: d:\\\\dcarm\\\\Documents\\\\world-sim\\\\09_Exports\\\\runtime_bundle.json\n"
                "@@\n"
            },
        },
    )

    decision = output["hookSpecificOutput"]["permissionDecision"]
    assert_autopilot_safe(output)
    assert decision == "deny"
    assert "generated Vantarum export" in output["hookSpecificOutput"]["permissionDecisionReason"]


def test_pre_tool_safety_denies_destructive_command() -> None:
    output = run_hook(
        "pre_tool_safety.py",
        {
            "hookEventName": "PreToolUse",
            "tool_name": "functions.run_in_terminal",
            "tool_input": {"command": "Remove-Item -Recurse -Force ."},
        },
    )

    assert_autopilot_safe(output)
    assert output["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert "destructive command" in output["hookSpecificOutput"]["permissionDecisionReason"]


def test_pre_tool_safety_allows_sidecar_export_generation() -> None:
    output = run_hook(
        "pre_tool_safety.py",
        {
            "hookEventName": "PreToolUse",
            "tool_name": "functions.run_in_terminal",
            "tool_input": {
                "command": ".\\.venv\\Scripts\\vantarum compile-runtime --vault . "
                "--output .\\09_Exports\\runtime_bundle.json"
            },
        },
    )

    assert_autopilot_safe(output)
    assert output["hookSpecificOutput"]["permissionDecision"] == "allow"


def test_post_tool_validate_noops_for_read_only_tool() -> None:
    output = run_hook(
        "post_tool_validate.py",
        {
            "hookEventName": "PostToolUse",
            "tool_name": "functions.read_file",
            "tool_input": {"filePath": "AGENTS.md"},
        },
    )

    assert output == {"continue": True}


def test_post_tool_validate_noops_for_pyc_cleanup_command() -> None:
    output = run_hook(
        "post_tool_validate.py",
        {
            "hookEventName": "PostToolUse",
            "tool_name": "functions.run_in_terminal",
            "tool_input": {
                "command": "python -c \"from pathlib import Path; "
                "[p.unlink() for p in Path('99_Sidecar').rglob('*.pyc')]\""
            },
        },
    )

    assert output == {"continue": True}


def test_hook_pytest_command_disables_bytecode_writes() -> None:
    sys.path.insert(0, str(HOOK_DIR))
    try:
        from hook_utils import pytest_command

        command = pytest_command(ROOT)
    finally:
        sys.path.remove(str(HOOK_DIR))

    assert "-B" in command

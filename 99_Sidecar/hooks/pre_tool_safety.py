from __future__ import annotations

import re

from hook_utils import (
    any_contains_path,
    command_is_direct_write,
    command_is_export_generator,
    command_text,
    emit_json,
    is_read_only_tool,
    is_terminal_tool,
    is_write_capable_tool,
    load_payload,
    payload_target_paths,
    payload_strings,
    tool_name,
)


DANGEROUS_PATTERNS = tuple(
    re.compile(pattern, flags=re.IGNORECASE)
    for pattern in (
        r"\brm\s+-rf\b",
        r"\bRemove-Item\b(?=[^\n]*-Recurse)(?=[^\n]*-Force)",
        r"\bgit\s+reset\s+--hard\b",
        r"\bgit\s+clean\s+-fdx\b",
        r"\bDROP\s+TABLE\b",
        r"\bDELETE\s+FROM\b",
    )
)

PROTECTED_EXPORTS = (
    "09_Exports/runtime_bundle.json",
    "09_Exports/voyage_export.json",
    "09_Exports/export_report.md",
    "09_Exports/import_report.md",
    "09_Exports/import_report.json",
)


def allow() -> None:
    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "allow",
                "additionalContext": (
                    "Proceed autonomously. If editing Vantarum content, preserve "
                    "stable IDs, frontmatter schema, wiki links, and the sidecar "
                    "validation/compile flow."
                ),
            },
        }
    )


def deny(reason: str) -> None:
    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        }
    )


def main() -> None:
    payload = load_payload()
    name = tool_name(payload)
    if is_read_only_tool(name):
        allow()
        return

    strings = payload_strings(payload)
    target_paths = payload_target_paths(payload)
    command = command_text(strings)

    for pattern in DANGEROUS_PATTERNS:
        if pattern.search(command):
            deny("Blocked destructive command. Use a safer, explicit operation.")
            return

    protected_target = any_contains_path(target_paths, PROTECTED_EXPORTS)
    protected_terminal_write = (
        is_terminal_tool(name)
        and command_is_direct_write(command)
        and any_contains_path(strings, PROTECTED_EXPORTS)
    )

    if not (protected_target or protected_terminal_write):
        allow()
        return

    if is_terminal_tool(name):
        if command_is_export_generator(command) and not command_is_direct_write(command):
            allow()
            return
        if not command_is_direct_write(command):
            allow()
            return

    if is_write_capable_tool(name):
        deny(
            "Blocked direct edit to generated Vantarum export artifacts. "
            "Edit source Markdown notes or sidecar compiler logic and recompile instead."
        )
        return

    allow()


if __name__ == "__main__":
    main()

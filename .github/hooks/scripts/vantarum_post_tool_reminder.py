from __future__ import annotations

from vantarum_hook_utils import (
    command_is_direct_write,
    command_is_export_generator,
    command_text,
    collect_strings,
    contains_path,
    emit_json,
    is_read_only_tool,
    is_terminal_tool,
    is_write_capable_tool,
    load_payload,
    tool_input,
    tool_name,
)


VAULT_CONTENT_DIRS = (
    "00_System",
    "01_Rules",
    "02_World",
    "03_Factions",
    "04_Characters",
    "05_Player",
    "06_Campaigns",
    "07_Indexes",
    "08_Templates",
)


def touched(strings: list[str], patterns: tuple[str, ...]) -> bool:
    return any(contains_path(text, pattern) for text in strings for pattern in patterns)


def main() -> None:
    payload = load_payload()
    name = tool_name(payload)
    if is_read_only_tool(name) or not is_write_capable_tool(name):
        return

    strings = collect_strings(tool_input(payload))
    command = command_text(strings)
    export_generator = command_is_export_generator(command)

    if is_terminal_tool(name) and not (
        command_is_direct_write(command) or export_generator
    ):
        return

    reminders: list[str] = []

    if touched(strings, VAULT_CONTENT_DIRS):
        reminders.append(
            "Vault content changed: run `vantarum validate --vault .` and regenerate exports if runtime/Voyage output is affected."
        )
    if touched(strings, ("99_Sidecar",)):
        reminders.append(
            "Sidecar code changed: run validation, compile-runtime, compile-voyage, pytest, and Ruff before completion."
        )
    if touched(strings, (".github",)):
        reminders.append(
            "Project customization changed: validate JSON/YAML/frontmatter and run vault validation to confirm `.github` stays excluded."
        )
    if export_generator or touched(strings, ("09_Exports",)):
        reminders.append(
            "Generated exports changed: confirm they were produced by the sidecar rather than hand-edited."
        )

    if reminders:
        emit_json(
            {
                "continue": True,
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "additionalContext": "Vantarum follow-up reminder:\n- "
                    + "\n- ".join(reminders),
                },
            }
        )


if __name__ == "__main__":
    main()

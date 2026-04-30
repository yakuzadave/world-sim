from __future__ import annotations

from vantarum_hook_utils import (
    command_is_direct_write,
    command_is_destructive_workspace,
    command_is_export_generator,
    command_text,
    collect_strings,
    collect_target_paths,
    emit_json,
    is_read_only_tool,
    is_terminal_tool,
    is_write_capable_tool,
    load_payload,
    matched_rules,
    tool_input,
    tool_name,
)


def allow(additional_context: str = "") -> None:
    output: dict[str, object] = {
        "continue": True,
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "allow",
        },
    }
    if additional_context:
        # type: ignore[index]
        output["hookSpecificOutput"]["additionalContext"] = additional_context
    emit_json(output)


def deny(reason: str) -> None:
    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            },
        }
    )


def main() -> None:
    payload = load_payload()
    name = tool_name(payload)
    if is_read_only_tool(name):
        allow()
        return

    strings = collect_strings(tool_input(payload))
    target_paths = collect_target_paths(tool_input(payload))
    command = command_text(strings)

    if is_terminal_tool(name) and command_is_destructive_workspace(command):
        deny(
            "Blocked destructive workspace command. Use a safer, explicit operation."
        )
        return

    rules = matched_rules(target_paths)
    if is_terminal_tool(name) and command_is_direct_write(command):
        rules.extend(
            rule for rule in matched_rules(strings) if rule["id"] == "generated-exports"
        )
    if not rules:
        allow()
        return

    gated_rules = rules

    if is_terminal_tool(name):
        if command_is_export_generator(command):
            gated_rules = [
                rule for rule in gated_rules if rule["id"] != "generated-exports"]
        if not command_is_direct_write(command):
            gated_rules = []

    if not gated_rules or not is_write_capable_tool(name):
        allow()
        return

    labels = ", ".join(rule["label"] for rule in gated_rules)
    reasons = " ".join(rule["reason"] for rule in gated_rules)
    generated_export = any(
        rule["id"] == "generated-exports" for rule in gated_rules)
    if generated_export:
        deny(
            "Blocked direct edit to generated Vantarum export artifacts. "
            "Edit source Markdown notes or sidecar compiler logic and recompile instead."
        )
        return

    allow(
        f"Protected Vantarum area detected: {labels}. {reasons} "
        "Proceed only if this was explicitly requested; otherwise prefer source notes, "
        "sidecar commands, or documented setup tasks."
    )


if __name__ == "__main__":
    main()

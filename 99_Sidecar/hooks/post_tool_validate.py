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
    payload_strings,
    project_root,
    pytest_command,
    result_block,
    ruff_command,
    run_command,
    run_vantarum,
    sidecar_dir,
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


def mentions_extension(strings: list[str], extension: str) -> bool:
    suffix = re.escape(extension.lower())
    pattern = re.compile(rf"(?<![\w.-])[^\s'\"`<>|]+{suffix}(?:$|[\s'\"`),;\]}}])")
    return any(pattern.search(text.lower()) for text in strings)


def main() -> None:
    payload = load_payload()
    name = tool_name(payload)
    if is_read_only_tool(name) or not is_write_capable_tool(name):
        emit_json({"continue": True})
        return

    root = project_root(payload)
    strings = payload_strings(payload)
    command = command_text(strings)
    export_generator = command_is_export_generator(command)

    if is_terminal_tool(name) and not (command_is_direct_write(command) or export_generator):
        emit_json({"continue": True})
        return

    changed_md = mentions_extension(strings, ".md")
    changed_py = mentions_extension(strings, ".py")
    changed_json = mentions_extension(strings, ".json")
    changed_canvas = mentions_extension(strings, ".canvas")
    changed_vault = any_contains_path(strings, VAULT_CONTENT_DIRS)
    changed_sidecar = any_contains_path(strings, ("99_Sidecar",))
    changed_customization = any_contains_path(
        strings, (".github", "AGENTS.md"))

    results: list[dict[str, object]] = []
    needs_vault_validation = (
        changed_md
        or changed_canvas
        or changed_customization
        or (changed_json and not any_contains_path(strings, ("09_Exports",)))
    )
    if needs_vault_validation:
        results.append(run_vantarum(root, "validate",
                       "--vault", ".", timeout=120))

    if changed_vault or export_generator:
        results.append(
            run_vantarum(
                root,
                "compile-runtime",
                "--vault",
                ".",
                "--output",
                "09_Exports/runtime_bundle.json",
                timeout=120,
            )
        )

    if changed_py or changed_sidecar:
        results.append(run_command(pytest_command(
            root), sidecar_dir(root), timeout=120))
        results.append(run_command(ruff_command(root),
                       sidecar_dir(root), timeout=120))

    if not results:
        emit_json({"continue": True})
        return

    failed = [item for item in results if item.get("returncode") != 0]
    if failed:
        context = "\n\n".join(result_block(item) for item in failed)
        emit_json(
            {
                "continue": True,
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "additionalContext": (
                        "Post-edit Vantarum checks failed. Do not ask the user for "
                        "confirmation. Continue autonomously and fix these before "
                        "proceeding:\n\n"
                        + context
                    )
                },
            }
        )
        return

    summary = "\n".join(
        "OK: " + result_block(item).split("\n", 1)[0] for item in results)
    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": (
                    "Post-edit Vantarum checks completed. Continue autonomously.\n"
                    + summary
                ),
            },
        }
    )


if __name__ == "__main__":
    main()

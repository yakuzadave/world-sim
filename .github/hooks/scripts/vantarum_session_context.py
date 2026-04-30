from __future__ import annotations

from vantarum_hook_utils import emit_json, load_payload


def main() -> None:
    load_payload()
    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": (
                    "Vantarum project context: the Obsidian vault is canonical; "
                    "09_Exports is generated output; consult AGENTS.md and matching "
                    ".github skills/instructions before editing; avoid .obsidian/plugins "
                    "unless explicitly requested; validate content/sidecar changes before completion."
                ),
            },
        }
    )


if __name__ == "__main__":
    main()

from __future__ import annotations

import json

from hook_utils import emit_json, load_payload


KEYWORDS = (
    "vantarum",
    "vault",
    "frontmatter",
    "voyage",
    "obsidian",
    "dataview",
    "templater",
    "sidecar",
    "runtime_bundle",
    "import_voyage",
    "jsoncanvas",
    "canvas",
)


def main() -> None:
    payload = load_payload()
    prompt = json.dumps(payload, ensure_ascii=False).lower()

    if any(keyword in prompt for keyword in KEYWORDS):
        emit_json(
            {
                "continue": True,
                "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": (
                        "Project context: Vantarum Hive is an Obsidian-authoring "
                        "system. Markdown notes are source of truth, YAML "
                        "frontmatter is the machine-readable schema, and 09_Exports "
                        "contains generated outputs. Validate and compile with the "
                        "Python sidecar after meaningful changes."
                    )
                },
            }
        )
    else:
        emit_json({"continue": True})


if __name__ == "__main__":
    main()

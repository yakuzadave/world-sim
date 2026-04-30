from __future__ import annotations

from hook_utils import emit_json, load_payload, project_root, run_vantarum


def main() -> None:
    payload = load_payload()
    root = project_root(payload)
    result = run_vantarum(root, "validate", "--vault", ".", timeout=90)

    if result["returncode"] != 0:
        output = str(result.get("stdout", "")) + str(result.get("stderr", ""))
        emit_json(
            {
                "continue": True,
                "hookSpecificOutput": {
                    "hookEventName": "SubagentStop",
                    "additionalContext": (
                        "Subagent work failed Vantarum validation. Do not ask the "
                        "user for confirmation; continue autonomously and fix these "
                        "issues before accepting the handoff.\n\n" +
                        output[-4000:]
                    ),
                },
            }
        )
        return

    emit_json({"continue": True})


if __name__ == "__main__":
    main()

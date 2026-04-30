from __future__ import annotations

import json
from datetime import datetime, timezone

from hook_utils import emit_json, load_payload, project_root, run_vantarum


def main() -> None:
    payload = load_payload()
    root = project_root(payload)
    log_dir = root / "09_Exports" / "copilot_hook_logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    index = run_vantarum(root, "index", "--vault", ".", timeout=30)
    validate = run_vantarum(root, "validate", "--vault", ".", timeout=30)

    snapshot = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "hook": "SessionStart",
        "index": index,
        "validate": validate,
    }
    (log_dir / "session_start_latest.json").write_text(
        json.dumps(snapshot, indent=2), encoding="utf-8"
    )

    validation_status = "passed" if validate["returncode"] == 0 else "failed"
    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": (
                    "Vantarum baseline captured; validation "
                    f"{validation_status}. Preserve stable IDs, use Markdown notes as "
                    "source, and regenerate exports instead of editing them by hand."
                )
            },
        }
    )


if __name__ == "__main__":
    main()

from __future__ import annotations

from datetime import datetime, timezone

from hook_utils import emit_json, load_payload, project_root, run_vantarum


def fenced(text: str) -> str:
    return "```text\n" + text[-6000:] + "\n```"


def main() -> None:
    payload = load_payload()
    root = project_root(payload)
    out_path = root / "06_Campaigns" / \
        "Active Campaign" / "Copilot Session Snapshot.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).isoformat()
    validate = run_vantarum(root, "validate", "--vault", ".", timeout=60)
    report = run_vantarum(root, "report", "--vault", ".", timeout=60)
    validate_output = validate.get("stdout", "") + validate.get("stderr", "")
    report_output = report.get("stdout", "") + report.get("stderr", "")

    out_path.write_text(
        "---\n"
        "id: session.copilot_snapshot_latest\n"
        "type: session\n"
        "name: Copilot Session Snapshot\n"
        "status: ready\n"
        "known: true\n"
        "export:\n"
        "  voyage: false\n"
        "  bespoke: true\n"
        "sessionNumber: 0\n"
        f"date: {timestamp}\n"
        "tags:\n"
        "  - vantarum/session\n"
        "  - copilot/snapshot\n"
        "---\n\n"
        "# Copilot Session Snapshot\n\n"
        f"Updated: {timestamp}\n\n"
        "## Validation\n\n"
        f"{fenced(str(validate_output))}\n\n"
        "## Report\n\n"
        f"{fenced(str(report_output))}\n",
        encoding="utf-8",
    )

    emit_json({"continue": True})


if __name__ == "__main__":
    main()

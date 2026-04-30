from __future__ import annotations

from datetime import datetime, timezone

from hook_utils import emit_json, load_payload, project_root, result_block, run_vantarum


def main() -> None:
    payload = load_payload()
    if payload.get("stop_hook_active") is True:
        emit_json({"continue": True})
        return

    root = project_root(payload)
    out_path = root / "09_Exports" / "copilot_session_report.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    checks = [
        ("index", ("index", "--vault", ".")),
        ("validate", ("validate", "--vault", ".")),
        (
            "compile-runtime",
            (
                "compile-runtime",
                "--vault",
                ".",
                "--output",
                "09_Exports/runtime_bundle.json",
            ),
        ),
        (
            "compile-voyage",
            (
                "compile-voyage",
                "--vault",
                ".",
                "--output",
                "09_Exports/voyage_export.json",
            ),
        ),
        ("report", ("report", "--vault", ".")),
    ]

    sections: list[str] = []
    results: list[dict[str, object]] = []
    for label, args in checks:
        result = run_vantarum(root, *args, timeout=180)
        results.append(result)
        output = f"{result.get('stdout', '')}{result.get('stderr', '')}"[
            -8000:]
        sections.append(
            f"## vantarum {label}\n\n"
            f"Exit code: {result.get('returncode')}\n\n"
            "```text\n"
            f"{output}"
            "\n```"
        )

    out_path.write_text(
        "# Copilot Session Report\n\n"
        f"Generated: {datetime.now(timezone.utc).isoformat()}\n\n"
        + "\n\n".join(sections),
        encoding="utf-8",
    )

    failed = [item for item in results if item.get("returncode") != 0]
    if failed:
        emit_json(
            {
                "continue": True,
                "hookSpecificOutput": {
                    "hookEventName": "Stop",
                    "additionalContext": "Stop report found failures:\n\n"
                    + "\n\n".join(result_block(item) for item in failed)
                },
            }
        )
        return

    emit_json(
        {
            "continue": True,
            "hookSpecificOutput": {
                "hookEventName": "Stop",
                "additionalContext": "Vantarum final report generated and exports recompiled."
            },
        }
    )


if __name__ == "__main__":
    main()

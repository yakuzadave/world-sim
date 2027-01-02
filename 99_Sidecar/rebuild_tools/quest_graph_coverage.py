"""Quest graph coverage audit, queue item 135.

Every quest in the corpus either has a branch graph in
corpus/06_Campaigns/QuestBranches or a named exception in EXCEPTIONS
below with a stated reason. An exception that outlives its gap is an
error, so the list cannot quietly become permanent. The audit also
recompiles the export bundles and checks that the quest branch counts
in the runtime bundle, the Voyage export, and the export report all
match the graphs on disk, with draft graphs barred from Voyage.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "quest-graph-coverage-60.md"

# Named exceptions: quest id to the reason it has no branch graph yet.
# Remove the entry in the same run that adds the graph. The audit
# errors on a stale exception, an unknown quest, or an empty reason.
# Item 145 emptied this list, item 146 added the Gate Book Names
# draft quest with a named exception, and item 151 built its branch
# graph and removed the exception in the same run. Item 153 added
# the Second Soft Glove draft quest with a named exception, and
# item 159 built its branch graph and removed the exception in the
# same run, leaving zero exceptions. Item 160 added The
# Settling Seals draft quest with a named exception, and
# item 165 built its branch graph and removed the exception
# in the same run, leaving zero exceptions again. Item 166
# added The Stamped Tag Row draft quest with a named exception, and
# item 172 built its branch graph and removed the exception
# in the same run, leaving zero exceptions again. Item 173
# added The Sealed Writ Box draft quest with a named exception, and
# item 179 built its branch graph and removed the exception
# in the same run, leaving zero exceptions again. Item 180
# added The Verse at the Gate draft quest with a named
# exception.
EXCEPTIONS = {
    "quest.the_verse_at_the_gate": (
        "draft quest added in content batch fifteen, branch "
        "graph queued as a later increment"),
}


def expected_export_counts(graphs):
    """Quest branch counts the export bundles should carry."""
    voyage = [g for g in graphs
              if g.get("status") == "ready"
              and (g.get("export") or {}).get("voyage")]
    barred = [g for g in graphs if g not in voyage]
    return {"runtime": len(graphs), "voyage": len(voyage),
            "barred": len(barred),
            "barredQuestBranches": sorted(g.get("id") for g in barred)}


def audit(quests, graphs, exceptions=None, export_counts=None):
    """Coverage audit over plain quest and graph dicts.

    quests carry id, name, and status. graphs carry id, questId,
    status, and export. export_counts, when given, is the counts dict
    from an export report and must match the graphs on disk.
    """
    exceptions = dict(EXCEPTIONS if exceptions is None else exceptions)
    errors = []
    quest_ids = [q.get("id") for q in quests]
    for quest_id, count in Counter(quest_ids).items():
        if count > 1:
            errors.append(f"duplicate quest id {quest_id}")
    graph_quest_ids = [g.get("questId") for g in graphs]
    for quest_id, count in Counter(graph_quest_ids).items():
        if count > 1:
            errors.append(f"duplicate branch graph for {quest_id}")
    graph_ids = [g.get("id") for g in graphs]
    for graph_id, count in Counter(graph_ids).items():
        if count > 1:
            errors.append(f"duplicate branch graph id {graph_id}")
    by_quest = {g.get("questId"): g for g in graphs}
    quest_set = set(quest_ids)
    for graph in graphs:
        if graph.get("questId") not in quest_set:
            errors.append(
                f"branch graph {graph.get('id')} names unknown quest "
                f"{graph.get('questId')}")
    rows = []
    for quest in sorted(quests, key=lambda q: q.get("id") or ""):
        graph = by_quest.get(quest.get("id"))
        exception = exceptions.get(quest.get("id"))
        if graph is None and not exception:
            errors.append(
                f"{quest.get('id')} has no branch graph and no named "
                "exception")
        rows.append({
            "questId": quest.get("id"),
            "name": quest.get("name"),
            "questStatus": quest.get("status"),
            "graphId": graph.get("id") if graph else None,
            "graphStatus": graph.get("status") if graph else None,
            "exception": exception if graph is None else None,
        })
    for quest_id, reason in sorted(exceptions.items()):
        if quest_id not in quest_set:
            errors.append(f"exception names unknown quest {quest_id}")
        elif quest_id in by_quest:
            errors.append(
                f"stale exception for {quest_id}, a branch graph "
                "exists, remove the exception")
        if not str(reason or "").strip():
            errors.append(f"exception for {quest_id} needs a reason")
    expected = expected_export_counts(graphs)
    if export_counts is not None:
        for key in ("runtime", "voyage", "barred"):
            if export_counts.get(key) != expected[key]:
                errors.append(
                    f"export questBranches {key} is "
                    f"{export_counts.get(key)}, graphs on disk say "
                    f"{expected[key]}")
        barred = export_counts.get("barredQuestBranches")
        if barred is not None and sorted(barred) != expected[
                "barredQuestBranches"]:
            errors.append(
                "export barredQuestBranches does not match the draft "
                "graphs on disk")
    covered = [r for r in rows if r["graphId"]]
    return {
        "quests": len(rows),
        "graphs": len(graphs),
        "covered": len(covered),
        "exceptions": [r["questId"] for r in rows if r["exception"]],
        "uncovered": [r["questId"] for r in rows
                      if not r["graphId"] and not r["exception"]],
        "graphStatus": dict(sorted(Counter(
            g.get("status") or "unknown" for g in graphs).items())),
        "exportCounts": expected,
        "rows": rows,
        "errors": errors,
    }


def live_audit():
    """Audit the live corpus, graphs, and recompiled export bundles."""
    from corpus_loader import by_type
    from export_compiler import (build_report, compile_runtime,
                                 compile_voyage, load, load_graphs)
    from quest_branches import validate_all
    quests = [{"id": p["id"], "name": p.get("name"),
               "status": p.get("status")} for p in by_type("quest")]
    graphs = load_graphs()
    objs = sorted(load(), key=lambda x: x[1]["id"])
    runtime = compile_runtime(objs, graphs)
    voyage, barred = compile_voyage(objs, graphs)
    report = build_report(objs, runtime, voyage, barred)
    counts = dict(report["questBranches"])
    counts["barredQuestBranches"] = report["barredQuestBranches"]
    result = audit(quests, graphs, export_counts=counts)
    graph_errors = validate_all()[1]
    result["errors"].extend(graph_errors)
    bundle_counts = {
        "runtime": runtime["counts"]["questBranches"]["total"],
        "voyage": voyage["counts"]["questBranches"]["total"],
    }
    for key, value in bundle_counts.items():
        if value != result["exportCounts"][key]:
            result["errors"].append(
                f"{key} bundle questBranches count is {value}, "
                f"graphs on disk say {result['exportCounts'][key]}")
    result["export"] = {
        "schemaVersion": report["schemaVersion"],
        "runtime": report["runtime"],
        "voyage": report["voyage"],
        "barred": report["barredDraftOrBespoke"],
    }
    return result


def render_report(result, date="2026-12-30"):
    """Synthesis report from an audit result."""
    counts = result["exportCounts"]
    lines = [
        "---",
        "id: vantarum.synthesis.quest_graph_coverage",
        "type: synthesis",
        "name: Quest Graph Coverage",
        "status: ready",
        "promoted: 2026-12-31",
        "known: true",
        "origin: claude_draft",
        "export:",
        "  bespoke: true",
        "  voyage: true",
        f"received: {date}",
        "tags:",
        "  - vantarum/synthesis",
        "---",
        "",
        "# Quest Graph Coverage",
        "",
        f"Queue item 135, {date}. Promoted by Dave 2026-12-31, "
        "origin claude_draft. Generated by "
        "tools/quest_graph_coverage.py, regenerate rather than hand "
        "edit. The tool verifies that every quest has a branch graph "
        "or a named exception, and that the export quest branch "
        "counts match the graphs on disk.",
        "",
        "## Counts",
        "",
        f"Quests {result['quests']}, branch graphs "
        f"{result['graphs']}, covered {result['covered']}, named "
        f"exceptions {len(result['exceptions'])}, uncovered "
        f"{len(result['uncovered'])}, errors "
        f"{len(result['errors'])}.",
        "",
        f"Graph status: {result['graphStatus']}. Export quest "
        f"branches runtime {counts['runtime']}, voyage "
        f"{counts['voyage']}, barred {counts['barred']}. Barred "
        "graphs are the draft graphs, named in the export report "
        "and absent from the Voyage export.",
        "",
        "## Coverage",
        "",
    ]
    for row in result["rows"]:
        if row["graphId"]:
            lines.append(
                f"- {row['questId']} ({row['questStatus']}): "
                f"{row['graphId']} ({row['graphStatus']}).")
        else:
            lines.append(
                f"- {row['questId']} ({row['questStatus']}): no "
                f"graph. Exception: {row['exception']}")
    lines += ["", "## Findings", ""]
    if result["errors"]:
        lines.append("Errors:")
        lines += [f"- {error}" for error in result["errors"]]
    else:
        lines.append(
            "No errors. Every quest is covered or named as an "
            "exception, no graph names an unknown quest, no "
            "exception is stale, and the runtime bundle, Voyage "
            "export, and export report quest branch counts all "
            "match the graphs on disk.")
    lines += [
        "",
        "The exception list is a gate, not a parking lot. Adding a "
        "quest without a graph fails the audit until the quest gets "
        "a graph or a named exception with a reason, and adding a "
        "graph for an excepted quest fails the audit until the "
        "exception is removed in the same run. Draft graphs stay "
        "barred from the Voyage export until Dave promotes them, "
        "which the barred count tracks graph by graph.",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=str(REPORT),
                    help="report path, empty string writes none")
    ap.add_argument("--date", default="2026-12-30")
    args = ap.parse_args()
    result = live_audit()
    if args.report:
        Path(args.report).write_text(
            render_report(result, date=args.date))
    summary = {k: result[k] for k in (
        "quests", "graphs", "covered", "exceptions", "uncovered",
        "graphStatus", "exportCounts", "export", "errors")}
    print(json.dumps(summary, indent=2))
    raise SystemExit(1 if result["errors"] else 0)


if __name__ == "__main__":
    main()

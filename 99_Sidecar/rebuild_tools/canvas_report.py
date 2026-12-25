"""Report on Obsidian canvas files using PyJSONCanvas.

Usage:
    canvas_report.py FILE.canvas [FILE.canvas ...]

Prints a Markdown report: validation result, node counts by type,
file references, edge labels, orphan nodes, and a round trip check
through Canvas.from_json and Canvas.to_json.
"""

import json
import sys
from collections import Counter
from pathlib import Path

from pyjsoncanvas import Canvas


def node_label(node):
    text = getattr(node, "text", None) or getattr(node, "file", None)
    text = text or getattr(node, "url", None) or getattr(node, "label", None)
    text = (text or "").strip().splitlines()
    return text[0][:100] if text else "(unlabeled)"


def report(path):
    raw = Path(path).read_text(encoding="utf-8")
    canvas = Canvas.from_json(raw)
    canvas.validate()

    nodes = list(canvas.nodes)
    edges = list(canvas.edges)
    by_type = Counter(
        str(getattr(n, "type", "unknown")).rsplit(".", 1)[-1].lower() for n in nodes
    )

    degree = Counter()
    for edge in edges:
        degree[edge.fromNode] += 1
        degree[edge.toNode] += 1
    orphans = [
        n for n in nodes
        if not str(getattr(n, "type", "")).lower().endswith("group") and degree[n.id] == 0
    ]

    file_refs = sorted(
        getattr(n, "file") for n in nodes if getattr(n, "file", None)
    )
    edge_labels = Counter(e.label for e in edges if getattr(e, "label", None))

    roundtrip = Canvas.from_json(canvas.to_json())
    roundtrip_ok = (
        {n.id for n in roundtrip.nodes} == {n.id for n in nodes}
        and {e.id for e in roundtrip.edges} == {e.id for e in edges}
    )

    # Cross check against the raw JSON so library parsing stays honest.
    raw_data = json.loads(raw)
    raw_ok = (
        len(raw_data.get("nodes", [])) == len(nodes)
        and len(raw_data.get("edges", [])) == len(edges)
    )

    lines = [
        f"## {Path(path).name}",
        "",
        f"- Validation: passed",
        f"- Nodes: {len(nodes)} ({', '.join(f'{k} {v}' for k, v in sorted(by_type.items()))})",
        f"- Edges: {len(edges)}",
        f"- Round trip through PyJSONCanvas: {'ok' if roundtrip_ok else 'MISMATCH'}",
        f"- Counts match raw JSON: {'yes' if raw_ok else 'NO'}",
        f"- Orphan nodes: {len(orphans)}",
    ]
    for node in orphans:
        lines.append(f"  - {node_label(node)}")
    if file_refs:
        lines.append("- File references:")
        lines.extend(f"  - {ref}" for ref in file_refs)
    if edge_labels:
        lines.append(
            "- Edge labels: "
            + ", ".join(f"{label} ({count})" for label, count in sorted(edge_labels.items()))
        )
    lines.append("")
    return "\n".join(lines)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    print("---")
    print("id: vantarum.intake.canvas_report_06")
    print("type: intake")
    print("name: Vantarum Canvas Report")
    print("status: draft")
    print("known: true")
    print("tags:")
    print("  - vantarum/intake")
    print("  - vantarum/workflow")
    print("---")
    print()
    print("# Canvas Report")
    print()
    print("Generated with PyJSONCanvas. Validation, counts, file references, orphans, round trip.")
    print()
    for path in argv:
        print(report(path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

"""Batch runner. Delegate repetitive checks to Python.

Runs audit, schema lint, route graph, export, export diff, canvas
report, tests. Returns one JSON summary, cognition saved for design.
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = ROOT / ".venv/bin/python"

def run(cmd, cwd=ROOT):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return {"cmd": " ".join(str(c) for c in cmd), "exit": result.returncode,
            "tail": (result.stdout + result.stderr).strip().splitlines()[-5:]}

def batch():
    steps = [
        run([PY, "tools/audit_corpus.py"]),
        run([PY, "tools/schema_lint.py"]),
        run([PY, "tools/contract_validator.py"]),
        run([PY, "tools/rubric_scorer.py"]),
        run([PY, "tools/route_graph.py"]),
        run([PY, "tools/export_compiler.py"]),
        run([PY, "tools/export_diff.py"]),
        run([PY, "-m", "unittest", "discover", "-s", "tools", "-p", "test_*.py"]),
    ]
    return {"ok": all(s["exit"] == 0 for s in steps), "steps": steps}

if __name__ == "__main__":
    print(json.dumps(batch(), indent=2))

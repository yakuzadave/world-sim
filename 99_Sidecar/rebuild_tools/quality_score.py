"""Linting score and coverage percentage actionable report."""
import json, subprocess, sys
from pathlib import Path
from corpus_loader import load_objects
from contract_validator import validate
from rubric_scorer import score_corpus
from parser import parse_folder

ROOT = Path(__file__).resolve().parent.parent

def coverage():
    tools = [p for p in (ROOT / "tools").glob("*.py") if not p.name.startswith("test_")]
    tests = list((ROOT / "tools").glob("test_*.py"))
    tested = set()
    for test in tests:
        text = test.read_text()
        for tool in tools:
            if tool.stem in text:
                tested.add(tool.stem)
    return {"tools": len(tools), "testFiles": len(tests), "testedTools": len(tested),
            "coveragePercent": round(100 * len(tested) / len(tools), 1) if tools else 0,
            "untested": sorted(p.stem for p in tools if p.stem not in tested)}

def lint_score():
    contract = validate(); rubric = score_corpus(); parsed = parse_folder(ROOT / "corpus")
    deductions = contract["errorCount"] * 5 + len(rubric["belowAccept"]) * 2 + parsed["contractMissing"]
    score = max(0, 100 - deductions)
    return {"score": score, "contractErrors": contract["errorCount"],
            "belowAccept": rubric["belowAccept"], "parserContractMissing": parsed["contractMissing"],
            "parserGatePass": parsed["rubricGatePass"], "parserFiles": parsed["files"],
            "improvementAreas": ["template Templater syntax parser gate",
                                 "untested tools coverage", "empty fields census"]}

def report():
    return {"lint": lint_score(), "coverage": coverage(), "corpus": len(load_objects())}

if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

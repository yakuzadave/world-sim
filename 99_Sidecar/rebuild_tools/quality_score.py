"""Linting score and coverage percentage actionable report.

Improvement areas derive from live checks, item 76. A resolved area
drops off the list on its own. An empty list means every check passed.
"""
import json, subprocess, sys
from pathlib import Path
from corpus_loader import load_objects
from contract_validator import validate
from rubric_scorer import score_corpus
from parser import parse_folder
from schema_lint import lint as schema_lint

ROOT = Path(__file__).resolve().parent.parent

# Empty fields that are intentional, with the count allowed. The Debt
# Marked trait carries no prerequisites, item 65. Growth past the
# allowed count flags again.
INTENTIONAL_EMPTY = {"requirements": 1}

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

def improvement_areas(contract_errors=0, schema_errors=(), below_accept=(), parser_missing=0,
                      parser_gate_pass=0, parser_files=0, untested=(),
                      empty_fields=None):
    """One area per failing live check. Clean checks add nothing."""
    areas = []
    if contract_errors:
        areas.append(f"contract errors: {contract_errors}")
    if schema_errors:
        areas.append(f"schema lint errors: {len(schema_errors)}")
    if below_accept:
        areas.append("objects below rubric accept: " + ", ".join(sorted(below_accept)))
    gate_failures = parser_files - parser_gate_pass
    if parser_missing or gate_failures > 0:
        areas.append(f"parser gate failures: {gate_failures} of {parser_files} files, "
                     f"{parser_missing} missing contract fields")
    if untested:
        areas.append("untested tools coverage: " + ", ".join(sorted(untested)))
    excess = {field: count - INTENTIONAL_EMPTY.get(field, 0)
              for field, count in (empty_fields or {}).items()
              if count > INTENTIONAL_EMPTY.get(field, 0)}
    if excess:
        census = ", ".join(f"{field} {count}" for field, count in sorted(excess.items()))
        areas.append(f"empty fields census: {census}")
    return areas

def lint_score(cov=None):
    contract = validate(); rubric = score_corpus(); parsed = parse_folder(ROOT / "corpus")
    schema = schema_lint(); cov = cov if cov is not None else coverage()
    deductions = contract["errorCount"] * 5 + len(rubric["belowAccept"]) * 2 + parsed["contractMissing"]
    score = max(0, 100 - deductions)
    return {"score": score, "contractErrors": contract["errorCount"],
            "belowAccept": rubric["belowAccept"], "parserContractMissing": parsed["contractMissing"],
            "parserGatePass": parsed["rubricGatePass"], "parserFiles": parsed["files"],
            "emptyFields": schema["emptyFields"], "schemaErrors": schema["errors"],
            "improvementAreas": improvement_areas(
                contract_errors=contract["errorCount"], schema_errors=schema["errors"],
                below_accept=rubric["belowAccept"],
                parser_missing=parsed["contractMissing"],
                parser_gate_pass=parsed["rubricGatePass"],
                parser_files=parsed["files"],
                untested=cov["untested"],
                empty_fields=schema["emptyFields"])}

def report():
    cov = coverage()
    return {"lint": lint_score(cov), "coverage": cov, "corpus": len(load_objects())}

if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

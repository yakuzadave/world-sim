"""Orchestrator helper. Planning bundle, subagent prompts, next actions."""
import argparse, json
from pathlib import Path
from queue_manager import summary
from report_generator import report

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = {"audit":"Corpus audit slice","content":"Content drafting slice",
"python":"Python tool slice","rename":"Rename and reference slice",
"playtest":"Playtest simulation slice","research":"Research slice",
"bulk":"Bulk edit slice","review":"Review slice"}

def plan(bundle_size=3):
    q = summary(); r = report()
    return {"queue": q, "corpus": r["corpus"], "status": r["status"],
            "emptyFields": r["emptyFields"], "bundle": q["next"][:bundle_size],
            "delegation": "Python batch_runner queue_manager report_generator, subagents bounded slices, orchestrator integrate commit push"}

def prompt(kind, assignment):
    return (f"Read AGENTS.md, PLAN.md, SUBAGENT_PROMPTS.md. "
            f"Template: {TEMPLATES[kind]}. Assignment: {assignment}. "
            "Standing constraints inherited, drafts never self promote, "
            "naming ban list, no em dash, no double hyphens, hidden facts hidden, "
            "audit after corpus changes, numbers first, do not commit or push.")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", type=int, default=3)
    ap.add_argument("--prompt", choices=list(TEMPLATES))
    ap.add_argument("--assignment", default="")
    args = ap.parse_args()
    if args.prompt:
        print(prompt(args.prompt, args.assignment))
    else:
        print(json.dumps(plan(args.bundle), indent=2))

if __name__ == "__main__":
    main()

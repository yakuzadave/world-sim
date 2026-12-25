"""Oracle deck combined table draw."""
import argparse, json, random
from corpus_loader import by_type

def draw(seed=7, count=3):
    rng = random.Random(seed); tables = by_type("table"); picks = []
    for table in rng.sample(tables, min(count, len(tables))):
        rows = [line.split("|")[2].strip() for line in table.content.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        picks.append({"table": table.get("name"), "row": rng.choice(rows) if rows else None})
    return picks

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--count", type=int, default=3); args = ap.parse_args()
    print(json.dumps(draw(args.seed, args.count), indent=2))

if __name__ == "__main__":
    main()

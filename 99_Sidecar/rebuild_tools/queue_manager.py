"""Queue manager. Parse, next item, mark done, counts."""
import argparse, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "build-queue.md"
PATTERN = re.compile(r"^(\d+)\. \[( |x)\] (.+)$", re.M)

def items():
    return [{"number": int(n), "done": mark == "x", "title": title}
            for n, mark, title in PATTERN.findall(QUEUE.read_text())]

def summary():
    all_items = items()
    open_items = [i for i in all_items if not i["done"]]
    return {"total": len(all_items), "done": len(all_items) - len(open_items),
            "open": len(open_items), "next": open_items[:5]}

def mark_done(number, note):
    text = QUEUE.read_text()
    text = re.sub(rf"^{number}\. \[ \] (.+)$",
                  rf"{number}. [x] \1 Done {note}", text, flags=re.M)
    QUEUE.write_text(text)
    return summary()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--done", type=int)
    ap.add_argument("--note", default="2026-12-25")
    args = ap.parse_args()
    print(json.dumps(mark_done(args.done, args.note) if args.done else summary(), indent=2))

if __name__ == "__main__":
    main()

"""Queue sync payloads for the Vantarum Build Queue space.

Parses build-queue.md into set_queue_item action payloads so items past
the original seed of 1 to 18 can be backfilled and verified by read back.
The queue file is the record. This module only shapes payloads, it never
writes the queue or the space.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "build-queue.md"
PATTERN = re.compile(r"^(\d+)\. \[( |x)\] (.+)$", re.M)
TITLE_LIMIT = 200
TEXT_LIMIT = 2000


def _split_title(body):
    """Title is the first sentence, the rest is detail."""
    head, sep, rest = body.partition(". ")
    if not sep:
        return body.strip()[:TITLE_LIMIT], ""
    return head.strip()[:TITLE_LIMIT], rest.strip()


def parse_queue(text):
    """Return one row per item number, sorted. Duplicate numbers keep
    the longest body, which is the fuller record (item 32 appears twice).
    """
    rows = {}
    for number, mark, body in PATTERN.findall(text):
        number = int(number)
        body = body.strip()
        if number in rows and len(rows[number]["body"]) >= len(body):
            continue
        title, detail = _split_title(body)
        if mark == "x":
            status = "done"
        elif "blocked" in body.lower():
            status = "blocked"
        else:
            status = "open"
        rows[number] = {
            "item_number": number,
            "title": title,
            "status": status,
            "detail": detail[:TEXT_LIMIT],
            "note": (detail or title)[:TEXT_LIMIT],
            "body": body,
        }
    return [rows[n] for n in sorted(rows)]


def payloads(text, start=19, overrides=None):
    """set_queue_item payloads for items at or past start.

    overrides maps item number to a status string, for the run that
    finishes an item before the queue file marks it done.
    """
    overrides = overrides or {}
    out = []
    for row in parse_queue(text):
        if row["item_number"] < start:
            continue
        payload = {k: row[k] for k in
                   ("item_number", "title", "status", "detail", "note")}
        if row["item_number"] in overrides:
            payload["status"] = overrides[row["item_number"]]
        out.append(payload)
    return out


def missing_numbers(text, space_numbers):
    """Queue item numbers absent from the space, for read back checks."""
    have = set(space_numbers)
    return [row["item_number"] for row in parse_queue(text)
            if row["item_number"] not in have]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--start", type=int, default=19,
                    help="first item number to emit, default 19")
    ap.add_argument("--done", type=int, action="append", default=[],
                    help="item number to emit as done, repeatable")
    args = ap.parse_args()
    overrides = {n: "done" for n in args.done}
    print(json.dumps(payloads(QUEUE.read_text(), args.start, overrides),
                     indent=2))


if __name__ == "__main__":
    main()

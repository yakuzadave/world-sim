"""Audit the Vantarum corpus with python-frontmatter.

Checks duplicate ids, duplicate type and name pairs, status against export
flags, and every stable ID reference found in frontmatter or script fields.
References to sections not yet received are reported as gaps, not errors.
"""

import re
from collections import Counter, defaultdict
from pathlib import Path

import frontmatter

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"

ID_TOKEN = re.compile(r"\b(ability|attribute|resource|skill|trigger|faction|location|region|item|trait|npc|quest|realm|route|table|event|debt|rumor)\.[a-z0-9_]+\b")
BAN_WORDS = ["null", "echo", "neon", "void", "velvet", "circuit", "nexus", "ascendant", "sentinel", "whisper", "quantum", "synth", "cyber", "nova", "zenith", "obsidian", "crimson"]
BOILERPLATE_MIN = 4
SCRIPT_FN = re.compile(r"([a-z_]+)\(")


def main():
    posts = {}
    errors, warnings, gaps = [], [], []
    for path in sorted(CORPUS.rglob("*.md")):
        if "08_Templates" in path.parts:
            continue
        post = frontmatter.load(path)
        oid = post.get("id")
        if oid in posts:
            errors.append(f"duplicate id {oid}: {path} and {posts[oid][0]}")
        posts[oid] = (path, post)

    pairs = Counter((p.get("type"), p.get("name")) for _, p in posts.values())
    for pair, n in pairs.items():
        if n > 1:
            errors.append(f"duplicate type and name pair {pair} x{n}")

    names = Counter(p.get("name") for _, p in posts.values())
    for name, n in names.items():
        if n > 1 and name != "wounds":
            warnings.append(f"duplicate display name {name!r} x{n}")
        elif n > 1:
            print("Known exception: wounds is deliberately both attribute and resource")

    for oid, (path, post) in sorted(posts.items()):
        status = post.get("status")
        export = post.get("export") or {}
        if status == "draft" and export.get("voyage"):
            errors.append(f"{oid}: draft but voyage export true")
        if status == "ready" and not export.get("voyage"):
            warnings.append(f"{oid}: ready but voyage export false")

    aliases = {}
    for oid, (path, post) in posts.items():
        for alias in post.get("aliases") or []:
            if alias in posts:
                errors.append(f"alias {alias} on {oid} collides with live id")
            if alias in aliases:
                errors.append(f"alias {alias} claimed by {oid} and {aliases[alias]}")
            aliases[alias] = oid

    refs = defaultdict(set)
    script_fns = Counter()
    for oid, (path, post) in posts.items():
        blob = repr(dict(post.metadata))
        for match in ID_TOKEN.finditer(blob):
            token = match.group(0)
            if token != oid:
                refs[token].add(oid)
        script = post.get("script")
        if script:
            script_fns.update(SCRIPT_FN.findall(script))

    for token, sources in sorted(refs.items()):
        if token not in posts and token not in aliases:
            gaps.append(f"{token} referenced by {sorted(sources)}")


    # Ban list names, alias map governs exceptions
    for oid, (path, post) in sorted(posts.items()):
        name = str(post.get("name") or "").lower()
        for word in BAN_WORDS:
            if re.search(rf"\b{word}\b", name):
                warnings.append(f"{oid}: ban list word {word!r} in name")

    # Parallel array length checks
    for oid, (path, post) in sorted(posts.items()):
        for links_key, ids_key in [("factions", "factionIds"), ("conflicts", "conflictIds")]:
            links, ids = post.get(links_key), post.get(ids_key)
            if isinstance(links, list) and isinstance(ids, list) and len(links) != len(ids):
                errors.append(f"{oid}: {links_key} length {len(links)} != {ids_key} length {len(ids)}")

    # Quest recipe gate
    for oid, (path, post) in sorted(posts.items()):
        if post.get("type") == "quest":
            for field in ["clientId", "pressure", "locationId", "obstacle", "noncombatRoute", "consequence"]:
                if not post.get(field):
                    errors.append(f"{oid}: quest missing recipe field {field}")
            if len(post.get("factionIds") or []) < 2 and not post.get("overrideReason"):
                errors.append(f"{oid}: quest needs two conflicting factionIds or overrideReason")

    # Table rows
    for oid, (path, post) in sorted(posts.items()):
        if post.get("type") == "table":
            rows = [ln for ln in post.content.splitlines() if re.match(r"^\|\s*\d+\s*\|", ln.strip())]
            if len(rows) != 6:
                warnings.append(f"{oid}: table has {len(rows)} numeric rows, expected 6 for 1d6")

    # Boilerplate detection, repeated body lines across objects
    line_owners = defaultdict(set)
    for oid, (path, post) in posts.items():
        for line in post.content.splitlines():
            line = line.strip().lstrip("- ").strip()
            if len(line) >= 60:
                line_owners[line].add(oid)
    boilerplate = {line: owners for line, owners in line_owners.items() if len(owners) >= BOILERPLATE_MIN}

    # One-way faction conflicts, reported not fixed
    one_way = []
    for oid, (path, post) in sorted(posts.items()):
        if post.get("type") != "faction":
            continue
        for target in post.get("conflictIds") or []:
            target = aliases.get(target, target)
            other = posts.get(target, (None, {}))[1]
            back = [aliases.get(x, x) for x in (other.get("conflictIds") or [])]
            if oid not in back:
                one_way.append(f"{oid} -> {target}")

    # Empty schema fields census
    empty_fields = Counter()
    for oid, (path, post) in posts.items():
        for key, value in post.metadata.items():
            if value in ("", [], {}):
                empty_fields[key] += 1

    by_type = Counter(p.get("type") for _, p in posts.values())
    by_status = Counter(p.get("status") for _, p in posts.values())
    print(f"Corpus: {len(posts)} objects, types {dict(by_type)}, status {dict(by_status)}")
    print(f"Script functions: {dict(script_fns)}")
    print(f"\nErrors ({len(errors)}):")
    for line in errors:
        print(f"  {line}")
    print(f"\nWarnings ({len(warnings)}):")
    for line in warnings:
        print(f"  {line}")
    print(f"\nReferenced gaps, sections not yet received ({len(gaps)}):")
    for line in gaps:
        print(f"  {line}")
    resolved = sum(1 for t in refs if t in posts or t in aliases)
    print(f"\nBoilerplate lines ({len(boilerplate)}):")
    for line, owners in sorted(boilerplate.items(), key=lambda kv: -len(kv[1])):
        print(f"  x{len(owners)} {sorted(owners)[:4]}: {line[:100]}")
    print(f"\nOne-way faction conflicts ({len(one_way)}):")
    for line in one_way:
        print(f"  {line}")
    print(f"\nEmpty fields census: {dict(empty_fields.most_common(8))}")
    print(f"\nReferences: {resolved} resolved, {len(gaps)} gap targets, {len(aliases)} aliases")


if __name__ == "__main__":
    main()

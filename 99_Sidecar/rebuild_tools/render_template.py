"""Headless Templater subset renderer. No Obsidian required.

Supports tp.file.title chains used in Vantarum templates and tp.date.now.
Unknown expressions raise, never silently pass through.
"""
import argparse, re
from datetime import date
from pathlib import Path

def render(text, title, today=None):
    today = today or date.today()
    def slug_expr(m):
        s = title
        chain = m.group(1)
        if "toLowerCase" in chain:
            s = s.lower()
        for old, new in re.findall(r'replaceAll\("([^"]*)",\s*"([^"]*)"\)', chain):
            s = s.replace(old, new)
        return s
    text = re.sub(r"<%\s*tp\.file\.title((?:\.[a-zA-Z]+\([^)]*\))*)\s*%>", slug_expr, text)
    def date_expr(m):
        fmt = m.group(1).replace("YYYY", "%Y").replace("MM", "%m").replace("DD", "%d")
        return today.strftime(fmt)
    text = re.sub(r'<%\s*tp\.date\.now\("([^"]+)"\)\s*%>', date_expr, text)
    leftover = re.findall(r"<%.*?%>", text)
    if leftover:
        raise ValueError(f"unsupported Templater expressions: {leftover}")
    return text

def main():
    ap = argparse.ArgumentParser(description="Render Vantarum Templater template headlessly")
    ap.add_argument("template"); ap.add_argument("--title", required=True)
    ap.add_argument("--out")
    args = ap.parse_args()
    rendered = render(Path(args.template).read_text(), args.title)
    # Unquote rendered id and date fields that were quoted for YAML safety
    rendered = re.sub(r"^(id|created|updated|date): '([^']+)'$", r"\1: \2", rendered, flags=re.M)
    if args.out:
        Path(args.out).write_text(rendered); print(args.out)
    else:
        print(rendered)

if __name__ == "__main__":
    main()

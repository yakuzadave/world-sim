"""Headless Templater subset renderer. No Obsidian required.

Delegates to templater_py so includes, suggester choices, cursor
markers, and trim tags render through one path. Unknown expressions
raise, never silently pass through.
"""
import argparse, re
from datetime import date
from pathlib import Path
from templater_py import TemplaterPy

def render(text, title, today=None, template_path=None, variables=None):
    engine = TemplaterPy(title, variables or {}, today=today or date.today(),
                         template_path=template_path)
    return engine.render(text)

def main():
    ap = argparse.ArgumentParser(description="Render Vantarum Templater template headlessly")
    ap.add_argument("template"); ap.add_argument("--title", required=True)
    ap.add_argument("--var", action="append", default=[], help="key=value placeholder")
    ap.add_argument("--out")
    args = ap.parse_args()
    variables = dict(v.split("=", 1) for v in args.var)
    rendered = render(Path(args.template).read_text(), args.title,
                      template_path=args.template, variables=variables)
    rendered = re.sub(r"^(id|created|updated|date): '([^']+)'$", r"\1: \2", rendered, flags=re.M)
    if args.out:
        Path(args.out).write_text(rendered); print(args.out)
    else:
        print(rendered)

if __name__ == "__main__":
    main()

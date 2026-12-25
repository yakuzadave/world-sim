"""Python equivalent of Templater core modules used by Vantarum.

Researched from Templater plugin architecture: tp.date, tp.file,
tp.frontmatter, tp.system, tp.config, tp.user modules, expression tags
<% %> and execution tags <%* %>. This implements safe subset in Python,
no Obsidian, no arbitrary JavaScript execution.
"""
import argparse, re
from datetime import date, timedelta
from pathlib import Path

def fmt_date(d, fmt="YYYY-MM-DD"):
    return d.strftime(fmt.replace("YYYY", "%Y").replace("MM", "%m").replace("DD", "%d")
                      .replace("dddd", "%A").replace("ddd", "%a"))

class TemplaterPy:
    def __init__(self, title, variables=None, today=None, template_path=None):
        self.title = title
        self.variables = variables or {}
        self.today = today or date.today()
        self.template_path = Path(template_path) if template_path else None

    def render(self, text):
        # Execution blocks: support tR += "literal" and tR += tp... simple forms
        def exec_block(m):
            code = m.group(1).strip()
            out = []
            for stmt in code.split(";"):
                stmt = stmt.strip()
                if not stmt:
                    continue
                mm = re.match(r'tR\s*\+=\s*(.+)', stmt, re.S)
                if not mm:
                    raise ValueError(f"unsupported execution statement: {stmt}")
                out.append(str(self.eval_expr(mm.group(1).strip())))
            return "".join(out)
        text = re.sub(r"<%\*\s*(.*?)\s*%>", exec_block, text, flags=re.S)
        text = re.sub(r"<%\s*(.*?)\s*%>", lambda m: str(self.eval_expr(m.group(1).strip())), text, flags=re.S)
        return text

    def eval_expr(self, expr):
        expr = expr.strip()
        if " + " in expr:
            return "".join(str(self.eval_expr(part)) for part in expr.split(" + "))
        # String literal
        if (expr.startswith('"') and expr.endswith('"')) or (expr.startswith("'") and expr.endswith("'")):
            return expr[1:-1]
        # tp.file.title with JS string chain
        m = re.match(r"tp\.file\.title((?:\.[a-zA-Z]+\([^)]*\))*)", expr)
        if m:
            s = self.title
            chain = m.group(1)
            if "toLowerCase" in chain:
                s = s.lower()
            if "toUpperCase" in chain:
                s = s.upper()
            for old, new in re.findall(r'replaceAll\("([^"]*)",\s*"([^"]*)"\)', chain):
                s = s.replace(old, new)
            return s
        if expr == "tp.file.folder":
            return str(self.template_path.parent) if self.template_path else ""
        if expr == "tp.file.path":
            return str(self.template_path) if self.template_path else self.title
        # tp.date.*
        m = re.match(r'tp\.date\.(now|tomorrow|yesterday)\((?:"([^"]*)")?(?:\s*,\s*(-?\d+))?\)', expr)
        if m:
            kind, fmt, offset = m.group(1), m.group(2) or "YYYY-MM-DD", int(m.group(3) or 0)
            delta = {"now": offset, "tomorrow": 1, "yesterday": -1}[kind]
            return fmt_date(self.today + timedelta(days=delta), fmt)
        m = re.match(r'tp\.date\.weekday\("([^"]*)"\s*,\s*(\d+)\)', expr)
        if m:
            fmt, weekday = m.group(1), int(m.group(2))
            delta = (weekday - self.today.isoweekday()) % 7
            return fmt_date(self.today + timedelta(days=delta), fmt)
        # tp.frontmatter.key and tp.system.prompt("key", "default")
        m = re.match(r"tp\.frontmatter\.([A-Za-z_][A-Za-z0-9_]*)", expr)
        if m:
            return self.variables.get(m.group(1), "")
        m = re.match(r'tp\.system\.prompt\("([^"]*)"(?:\s*,\s*"([^"]*)")?\)', expr)
        if m:
            return self.variables.get(m.group(1), m.group(2) or "")
        m = re.match(r"tp\.user\.([A-Za-z_][A-Za-z0-9_]*)\((.*)\)", expr)
        if m and m.group(1) in USER_FUNCTIONS:
            arg = self.eval_expr(m.group(2)) if m.group(2).strip() else ""
            return USER_FUNCTIONS[m.group(1)](arg)
        raise ValueError(f"unsupported Templater expression: {expr}")

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "_", str(s).lower()).strip("_")

USER_FUNCTIONS = {"slugify": slugify, "shout": lambda s: str(s).upper()}

def main():
    ap = argparse.ArgumentParser(description="Render Templater template in Python, no Obsidian")
    ap.add_argument("template"); ap.add_argument("--title", required=True)
    ap.add_argument("--var", action="append", default=[], help="key=value for prompt and frontmatter")
    ap.add_argument("--out")
    args = ap.parse_args()
    variables = dict(v.split("=", 1) for v in args.var)
    engine = TemplaterPy(args.title, variables, template_path=args.template)
    rendered = engine.render(Path(args.template).read_text())
    rendered = re.sub(r"^(id|created|updated|date): '([^']+)'$", r"\1: \2", rendered, flags=re.M)
    if args.out:
        Path(args.out).write_text(rendered); print(args.out)
    else:
        print(rendered)

if __name__ == "__main__":
    main()

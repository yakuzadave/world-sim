"""Python equivalent of Templater core modules used by Vantarum.

Researched from Templater plugin architecture: tp.date, tp.file,
tp.frontmatter, tp.system, tp.config, tp.user modules, expression tags
<% %> and execution tags <%* %>. This implements safe subset in Python,
no Obsidian, no arbitrary JavaScript execution.
"""
import argparse, json, re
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
        self.cursor_position = None
        self._include_stack = []

    def render(self, text):
        # Tag scan handles expression tags, execution tags, and trim
        # markers: <%- trims whitespace before the tag, -%> trims
        # whitespace after it, <%* runs execution statements.
        out = []
        pos = 0
        trim_next = False
        for m in re.finditer(r"<%([-*]*)(.*?)(-?)%>", text, flags=re.S):
            literal = text[pos:m.start()]
            if trim_next:
                literal = literal.lstrip(" \t\r\n")
                trim_next = False
            flags, code, right_trim = m.group(1), m.group(2), m.group(3)
            if "-" in flags:
                literal = literal.rstrip(" \t\r\n")
            out.append(literal)
            if "*" in flags:
                out.append(self.exec_block(code.strip()))
            else:
                out.append(str(self.eval_expr(code.strip())))
            if right_trim:
                trim_next = True
            pos = m.end()
        tail = text[pos:]
        if trim_next:
            tail = tail.lstrip(" \t\r\n")
        out.append(tail)
        rendered = "".join(out)
        sentinel = "\x00cursor\x00"
        if sentinel in rendered:
            self.cursor_position = rendered.index(sentinel)
            rendered = rendered.replace(sentinel, "")
        return rendered

    def exec_block(self, code):
        out = []
        for stmt in code.split(";"):
            stmt = stmt.strip()
            if not stmt:
                continue
            mm = re.match(r"tR\s*\+=\s*(.+)", stmt, re.S)
            if mm:
                out.append(str(self.eval_expr(mm.group(1).strip())))
                continue
            mm = re.match(r"(?:const|let|var)\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)", stmt, re.S)
            if mm:
                self.variables[mm.group(1)] = self.eval_expr(mm.group(2).strip())
                continue
            raise ValueError(f"unsupported execution statement: {stmt}")
        return "".join(out)

    def include(self, name, params=None):
        # tp.file.include("[[snippets/name]]") resolves beside the
        # template first, then in its snippets folder. Params are a
        # scoped placeholder map, restored after the include renders.
        clean = name.strip().strip("[]")
        if not clean.endswith(".md"):
            clean += ".md"
        bases = []
        if self.template_path:
            bases.append(self.template_path.parent)
        bases.append(Path.cwd())
        bases.append(Path(__file__).resolve().parent.parent / "corpus" / "08_Templates")
        target = None
        for base in bases:
            for cand in (base / clean, base / "snippets" / Path(clean).name):
                if cand.exists():
                    target = cand.resolve()
                    break
            if target:
                break
        if target is None:
            raise ValueError(f"include not found: {name}")
        if target in self._include_stack:
            chain = " -> ".join(p.name for p in self._include_stack + [target])
            raise ValueError(f"include cycle: {chain}")
        saved = dict(self.variables)
        if params:
            self.variables.update(params)
        self._include_stack.append(target)
        try:
            rendered = self.render(target.read_text())
        finally:
            self._include_stack.pop()
            self.variables = saved
        return rendered.rstrip("\n")

    def eval_expr(self, expr):
        expr = expr.strip()
        m = re.match(r'tp\.file\.include\("([^"]+)"(?:\s*,\s*(\{.*\}))?\)$', expr, re.S)
        if m:
            params = {}
            if m.group(2):
                raw = re.sub(r"([{,]\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:", r'\1"\2":', m.group(2))
                params = json.loads(raw)
            return self.include(m.group(1), params)
        if re.match(r"tp\.file\.cursor\(\d*\)$", expr):
            return "\x00cursor\x00"
        m = re.match(r"tp\.system\.suggester\((.*)\)$", expr, re.S)
        if m:
            arrays = re.findall(r"\[([^\]]*)\]", m.group(1))
            if not arrays:
                raise ValueError(f"suggester needs a choice list: {expr}")
            lists = [re.findall(r'"([^"]*)"', a) for a in arrays]
            text_items = lists[0]
            items = lists[1] if len(lists) > 1 and lists[1] else text_items
            quoted = re.findall(r'"([^"]*)"', m.group(1).split("]")[-1])
            key = quoted[-1] if quoted else "suggester"
            choice = self.variables.get(key, items[0] if items else "")
            if choice in text_items and choice not in items:
                choice = items[text_items.index(choice)]
            if items and choice not in items:
                raise ValueError(f"suggester choice not in list for {key}: {choice}")
            return choice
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

"""Convert built pages (sessional/<key>-<kind>.html) to Markdown in sessional/md/.

Usage: python to_md.py [key ...]      (default: ml speech java daav)
Pages: predicted, full-revision, full-notes. Math comes back as $...$ (from KaTeX annotations),
code blocks as fenced java, figures as caption + label list, note boxes as labelled quotes.
"""
import re, sys
from html.parser import HTMLParser
from pathlib import Path

SESS = Path(__file__).resolve().parent.parent
OUT = SESS / "md"
KINDS = ["predicted", "full-revision", "full-notes"]
BOX = {"def": "Definition", "mn": "Mnemonic", "note": "Note", "recall": "Recall", "ex": "Example"}
VOID = {"br", "hr", "img", "meta", "link", "input", "path", "line", "circle", "rect", "polygon", "polyline", "ellipse"}
SKIP = {"style", "script", "button", "nav", "head", "title"}


class Conv(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []          # finished markdown chunks
        self.buf = []          # current inline text
        self.stack = []        # (tag, classes)
        self.skip = 0          # depth inside skipped subtree
        self.in_tex = False
        self.tex = []
        self.lists = []        # [kind, counter]
        self.pre = None        # (cls, [text])
        self.table = None      # list of rows
        self.row = None
        self.cell = None
        self.fig = None        # {"cap":[], "draw":[], "labels":[]}
        self.cap = False
        self.draw = False
        self.katex_depth = 0
        self.box = []          # stack of box labels
        self.mathd = 0

    # ---- helpers
    def text(self):
        t = "".join(self.buf)
        self.buf = []
        return re.sub(r"[ \t\r\n]+", " ", t).strip()

    def flush(self, prefix=""):
        t = self.text()
        if t:
            self.out.append(prefix + t)

    def add(self, s):
        if self.cell is not None:
            self.cell.append(s)
        else:
            self.buf.append(s)

    # ---- parser callbacks
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if self.skip or tag in SKIP or "katex-html" in cls or (tag == "svg" and self.fig is None):
            if tag not in VOID:
                self.skip += 1
                self.stack.append((tag, cls, True))
            return
        if tag == "math":
            self.mathd += 1
        if tag == "annotation" and a.get("encoding") == "application/x-tex":
            self.in_tex = True
            self.tex = []
        self.stack.append((tag, cls, False))
        if self.fig is not None and tag not in VOID:
            if tag == "figcaption":
                self.cap = True
            return
        if tag == "figure" and "fig" in cls:
            self.flush()
            self.fig = {"cap": [], "draw": [], "labels": []}
            return
        if tag == "p" and "draw" in cls:
            self.flush()
            self.draw = True
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6", "p", "div", "section", "summary", "figcaption", "header"):
            if tag == "div" and any(c in BOX for c in cls):
                self.flush()
                self.box.append(BOX[[c for c in cls if c in BOX][0]])
            elif tag != "div" or not cls or True:
                self.flush(self._box_prefix()) if tag in ("p", "div", "section") else self.flush()
        elif tag in ("ul", "ol"):
            self.flush(self._box_prefix())
            self.lists.append([tag, 0])
        elif tag == "li":
            self.flush()
            if self.lists:
                self.lists[-1][1] += 1
        elif tag == "pre":
            self.flush()
            self.pre = (cls, [])
        elif tag == "table":
            self.flush()
            self.table = []
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.cell = []
        elif tag in ("strong", "b"):
            self.add("**")
        elif tag in ("em", "i"):
            self.add("*")
        elif tag == "mark":
            self.add("**")
        elif tag == "code" and self.pre is None:
            self.add("`")
        elif tag == "br":
            self.add("  \n" if self.cell is None else " ")
        elif tag == "sup":
            self.add("^")
        elif tag == "sub":
            self.add("_")
        elif tag == "small":
            self.add(" - ")

    def _box_prefix(self):
        return "> " if self.box else ""

    def handle_endtag(self, tag):
        if not self.stack:
            return
        # pop to matching tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                break
        else:
            return
        popped = self.stack[i:]
        if tag == "math":
            self.mathd -= 1
        del self.stack[i:]
        _, cls, skipped = popped[0]
        if skipped:
            self.skip -= 1
            return
        if tag == "annotation" and self.in_tex:
            self.in_tex = False
            t = "".join(self.tex).strip()
            if self.fig is not None:
                self.fig["labels"].append(t)
            else:
                self.add(f" ${t}$ " if "\n" not in t else f" ${t}$ ")
            return
        if self.fig is not None:
            if tag == "figcaption":
                self.cap = False
            elif tag == "figure":
                f = self.fig
                self.fig = None
                cap = re.sub(r"\s+", " ", " ".join(f["cap"])).strip()
                self.out.append(f"**{cap}**")
                seen, lab = set(), []
                for x in f["labels"]:
                    x = re.sub(r"\s+", " ", x).strip()
                    if x and x not in seen and len(x) < 60:
                        seen.add(x)
                        lab.append(x)
                if lab:
                    self.out.append("Diagram labels: " + " | ".join(lab[:60]))
                d = re.sub(r"\s+", " ", " ".join(f["draw"])).strip()
                if d:
                    self.out.append(d)
            return
        if tag == "p" and "draw" in cls:
            t = self.text()
            self.draw = False
            if t:
                self.out.append("*" + t.replace("✍", "").strip() + "*")
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.flush("#" * int(tag[1]) + " ")
        elif tag == "summary":
            self.flush("**") if False else self.flush()
        elif tag in ("p", "figcaption"):
            self.flush(self._box_prefix())
        elif tag == "div":
            self.flush(self._box_prefix())
            if any(c in BOX for c in cls) and self.box:
                self.box.pop()
        elif tag in ("section", "header"):
            self.flush()
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag == "dt":
            t = self.text()
            self.buf = [f"- **{t}**: "]
        elif tag == "dd":
            self.flush()
        elif tag == "li":
            t = self.text()
            if t:
                depth = max(len(self.lists) - 1, 0)
                n = self.lists[-1][1] if self.lists else 1
                mark = f"{n}." if self.lists and self.lists[-1][0] == "ol" else "-"
                self.out.append(("  " * depth) + f"{mark} {t}" + "\x00")
        elif tag == "pre":
            cls_, parts = self.pre
            self.pre = None
            code = "".join(parts).rstrip("\n")
            lang = "" if "out" in cls_ else "java"
            label = "Output:\n" if "out" in cls_ else ""
            self.out.append(f"{label}```{lang}\n{code}\n```")
        elif tag in ("td", "th"):
            c = re.sub(r"[ \t\r\n]+", " ", "".join(self.cell)).strip().replace("|", "\\|")
            self.row.append(c)
            self.cell = None
        elif tag == "tr":
            if self.row:
                self.table.append(self.row)
            self.row = None
        elif tag == "table":
            rows = self.table or []
            self.table = None
            if rows:
                w = max(len(r) for r in rows)
                rows = [r + [""] * (w - len(r)) for r in rows]
                lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * w]
                lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
                self.out.append("\n".join(lines))
        elif tag in ("strong", "b", "mark"):
            self.add("**")
        elif tag in ("em", "i"):
            self.add("*")
        elif tag == "code" and self.pre is None:
            self.add("`")
        elif tag in ("small", "span"):
            self.add(" ")

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_tex:
            self.tex.append(data)
            return
        if self.mathd:
            return
        if self.pre is not None:
            self.pre[1].append(data)
            return
        if self.fig is not None:
            if self.cap:
                self.fig["cap"].append(data)
            elif self.draw or any(t == "p" and "draw" in c for t, c, _ in self.stack):
                self.fig["draw"].append(data.replace("✍", ""))
            else:
                if data.strip():
                    self.fig["labels"].append(data)
            return
        self.add(data)


def convert(html):
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    m = re.search(r"<body[^>]*>(.*)</body>", html, flags=re.S)
    c = Conv()
    c.feed(m.group(1) if m else html)
    c.flush()
    out = []
    for chunk in c.out:
        # glue list items together (marker \x00), keep blank line between other blocks
        out.append(chunk)
    md = "\n\n".join(out)
    md = re.sub(r"\x00\n\n(?=\s*(?:- |\d+\. ))", "\n", md)
    md = md.replace("\x00", "")
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r" +([,.;:!?)\]])", r"\1", md)
    md = re.sub(r"([(\[]) +\$", r"\1$", md)
    md = re.sub(r"\*\*[ ]+\*\*", " ", md)
    md = re.sub(r"^(?:> )?↑ top\n+", "", md, flags=re.M)
    return md.strip() + "\n"


def main():
    keys = [a for a in sys.argv[1:]] or ["ml", "speech", "java", "daav"]
    OUT.mkdir(exist_ok=True)
    for k in keys:
        for kind in KINDS:
            src = SESS / f"{k}-{kind}.html"
            if not src.exists():
                print("missing", src.name)
                continue
            md = convert(src.read_text(encoding="utf-8"))
            dst = OUT / f"{k}-{kind}.md"
            dst.write_text(md, encoding="utf-8", newline="\n")
            print(f"{dst.name}: {len(md):,} chars, {md.count(chr(10)):,} lines")
            if kind == "full-notes":  # Units III-IV cut, for revising the second half quickly
                i = md.find("\n## Unit III ")
                if i == -1:
                    print("  no '## Unit III' heading, u3u4 skipped")
                    continue
                part = md[i + 1:]
                (OUT / f"{k}-u3u4.md").write_text(part, encoding="utf-8", newline="\n")
                print(f"{k}-u3u4.md: {len(part):,} chars")


if __name__ == "__main__":
    main()

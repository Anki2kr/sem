"""Expand A.tpl.html into parts-pred/java/A.html.

{{FIG n.m}}      verbatim <figure class="fig"> copied from frag/java-u*.html (Fig number kept)
{{COPY X.java}}  fragment program copied with suffix A on every class and on data-file,
                 recompiled and rerun with the JDK; the REAL output is pasted
{{NEW X.java}}   new program from src/, compiled and rerun 3 times (must agree)
{{PKG}}          package example from pkg/ (pack.Addition), compiled and run
"""
import html
import re
import shutil
import subprocess
from pathlib import Path

CALC = Path(r"C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\parts-pred\java\A-calc")
FRAG = Path(r"C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\frag")
OUT = CALC.parent / "A.html"
BIN = Path(r"C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d"
           r"\bc58aadb-6b23-47d4-a9f3-65e2388c01fb\scratchpad\jdk\jdk-21.0.13+9\bin")
JAVAC, JAVA = str(BIN / "javac.exe"), str(BIN / "java.exe")
SUFFIX = "A"
FRAG_FILES = ["java-u1.html", "java-u2-full.html", "java-u3.html", "java-u4.html"]
TEXTS = {f: (FRAG / f).read_text(encoding="utf-8").replace("\r\n", "\n") for f in FRAG_FILES}
TAG = re.compile(r"<[^>]+>")
IDENT = re.compile(r"[A-Za-z_]\w*")


def plain_of(code_html):
    return html.unescape(TAG.sub("", code_html))


def fig(num):
    hits = []
    for text in TEXTS.values():
        for m in re.finditer(r'<figure class="fig">.*?</figure>', text, flags=re.S):
            if f"<b>Fig {num}</b>" in m.group(0):
                hits.append(m.group(0))
    assert len(hits) == 1, (num, len(hits))
    return hits[0]


def prog(fname):
    pat = re.compile(r'<pre class="code" data-file="%s"([^>]*)>(.*?)</pre>\s*<pre class="out">(.*?)</pre>'
                     % re.escape(fname), re.S)
    hits = [m for text in TEXTS.values() for m in pat.finditer(text)]
    assert len(hits) == 1, (fname, len(hits))
    return hits[0].group(1), hits[0].group(2), hits[0].group(3)


def rename_html(code, names):
    """Rename whole identifiers that are declared class names; skip tags, strings and // comments."""
    out, i, n = [], 0, len(code)
    while i < n:
        ch = code[i]
        if ch == "<":
            j = code.index(">", i)
            out.append(code[i:j + 1])
            i = j + 1
        elif ch == '"':
            j = i + 1
            while code[j] != '"':
                j += 2 if code[j] == "\\" else 1
            out.append(code[i:j + 1])
            i = j + 1
        elif code.startswith("//", i):
            j = code.find("\n", i)
            j = n if j < 0 else j
            out.append(code[i:j])
            i = j
        else:
            m = IDENT.match(code, i)
            if m:
                w = m.group(0)
                out.append(w + SUFFIX if w in names else w)
                i = m.end()
            else:
                out.append(ch)
                i += 1
    return "".join(out)


def compile_run(tag, sources, main_cls, stdin=""):
    d = CALC / "tmp" / tag
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    for name, text in sources.items():
        (d / name).write_text(text, encoding="utf-8")
    for name in sources:
        c = subprocess.run([JAVAC, "-encoding", "UTF-8", name], cwd=d, capture_output=True, text=True)
        if c.returncode:
            raise SystemExit(f"COMPILE FAIL {tag} {name}\n{c.stderr}")
    outs = []
    for _ in range(3):
        r = subprocess.run([JAVA, "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", main_cls], cwd=d,
                           input=stdin, capture_output=True, text=True, encoding="utf-8", timeout=20)
        outs.append((r.stdout + r.stderr).rstrip())
    if len(set(outs)) != 1:
        raise SystemExit(f"NOT DETERMINISTIC {tag}: {outs}")
    return outs[0]


def copy_prog(fname):
    attrs, code_html, frag_out = prog(fname)
    names = set(re.findall(r"\bclass\s+([A-Za-z_]\w*)", plain_of(code_html)))
    main = fname[:-5]
    assert main in names, (fname, names)
    new_main = main + SUFFIX
    code_new = rename_html(code_html, names)
    plain = plain_of(code_new)
    assert re.search(r"public\s+class\s+%s\b" % new_main, plain), fname
    stdin_m = re.search(r'data-stdin="([^"]*)"', attrs)
    stdin = html.unescape(stdin_m.group(1)).replace("|", "\n") + "\n" if stdin_m else ""
    got = compile_run(new_main, {new_main + ".java": plain}, new_main, stdin)
    exp = plain_of(frag_out).rstrip()
    print(f"COPY {fname} -> {new_main}.java | output same as fragment: {got == exp}")
    if got != exp:
        print("   fragment:", repr(exp))
        print("   new     :", repr(got))
    return (f'<pre class="code" data-file="{new_main}.java"{attrs}>{code_new}</pre>\n'
            f'<pre class="out">{html.escape(got, quote=False)}</pre>')


def new_prog(fname):
    text = (CALC / "src" / fname).read_text(encoding="utf-8")
    main = fname[:-5]
    got = compile_run("new-" + main, {fname: text}, main)
    print(f"NEW {fname}: {len(text.splitlines())} lines, output {len(got.splitlines())} lines")
    return (f'<pre class="code" data-file="{fname}"><code>{html.escape(text, quote=False)}</code></pre>\n'
            f'<pre class="out">{html.escape(got, quote=False)}</pre>')


def pkg_block():
    d = CALC / "pkg"
    shutil.rmtree(d / "pack", ignore_errors=True)
    for c in d.glob("*.class"):
        c.unlink()
    for cmd in ([JAVAC, "-d", ".", "Addition.java"], [JAVAC, "UseAddition.java"]):
        c = subprocess.run(cmd, cwd=d, capture_output=True, text=True)
        if c.returncode:
            raise SystemExit(f"PKG COMPILE FAIL {cmd}\n{c.stderr}")
    r = subprocess.run([JAVA, "UseAddition"], cwd=d, capture_output=True, text=True, encoding="utf-8")
    got = (r.stdout + r.stderr).rstrip()
    print(f"PKG output: {got!r}")
    a = html.escape((d / "Addition.java").read_text(encoding="utf-8"), quote=False)
    u = html.escape((d / "UseAddition.java").read_text(encoding="utf-8"), quote=False)
    return (f'<pre class="code"><code>{a}</code></pre>\n'
            f'<pre class="code"><code>{u}</code></pre>\n'
            f'<pre class="code"><code>javac -d . Addition.java\njavac UseAddition.java\njava UseAddition</code></pre>\n'
            f'<pre class="out">{html.escape(got, quote=False)}</pre>')


PH = re.compile(r"\{\{(FIG|COPY|NEW|PKG)(?: ([^}]+))?\}\}")


def expand(m):
    kind, arg = m.group(1), m.group(2)
    if kind == "FIG":
        return fig(arg)
    if kind == "COPY":
        return copy_prog(arg)
    if kind == "NEW":
        return new_prog(arg)
    return pkg_block()


def main():
    tpl = (CALC / "A.tpl.html").read_text(encoding="utf-8")
    body = PH.sub(expand, tpl)
    assert "{{" not in body
    OUT.write_text(body, encoding="utf-8", newline="\n")
    print(f"wrote {OUT} ({len(body)} chars); figures={body.count('<figure class=')}, "
          f"programs={body.count('data-file=')}")


if __name__ == "__main__":
    main()

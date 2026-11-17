"""Builds parts-pred/java/B.html: copies figures + fragment programs verbatim (programs renamed with B,
recompiled and rerun with the scratchpad JDK), new programs from new/, prose from content_B.py."""
import re, html, shutil, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CALC = Path(__file__).parent
BUILD = CALC.parents[2]
FRAG = BUILD / "frag"
OUT = BUILD / "parts-pred" / "java" / "B.html"
JDK = Path(r"C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d\bc58aadb-6b23-47d4-a9f3-65e2388c01fb"
           r"\scratchpad\jdk\jdk-21.0.13+9\bin")
if not (JDK / "javac.exe").exists():
    sys.exit("JDK missing: " + str(JDK))
SRC = "\n".join((FRAG / f).read_text(encoding="utf-8").replace("\r\n", "\n")
                for f in ("java-u1.html", "java-u2-full.html", "java-u3.html", "java-u4.html"))
FIG_RE = re.compile(r'<figure class="fig">.*?</figure>', re.S)
PROG_RE = re.compile(r'<pre class="code" data-file="([^"]+)"([^>]*)>(.*?)</pre>\s*<pre class="out">.*?</pre>', re.S)
STRIP = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))
JAVA_KW = {"static", "final", "public", "private", "abstract", "extends", "implements", "void", "new",
           "return", "this", "super"}
STDIN = {"ShapeAreaB": "2|3|4", "ArgsTableB": None}          # data-stdin for new programs (| = newline)
TOK = re.compile(r'(<[^>]+>)|(//[^\n]*)|(&quot;.*?&quot;|"(?:[^"\\\n]|\\.)*")|(&#39;.*?&#39;|\'(?:[^\'\\\n]|\\.)*\')|(\b[A-Za-z_]\w*\b)')


def figure(num):
    for m in FIG_RE.finditer(SRC):
        if f"<b>Fig {num}</b>" in m.group(0):
            return m.group(0)
    raise SystemExit(f"no figure Fig {num}")


def run_java(base, src, stdin):
    d = CALC / "run" / base
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    (d / f"{base}.java").write_text(src, encoding="utf-8")
    c = subprocess.run([str(JDK / "javac.exe"), "-encoding", "UTF-8", f"{base}.java"], cwd=d,
                       capture_output=True, text=True)
    if c.returncode:
        raise SystemExit(f"COMPILE FAIL {base}\n{c.stderr}")
    r = subprocess.run([str(JDK / "java.exe"), "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", base],
                       cwd=d, input=stdin, capture_output=True, text=True, encoding="utf-8", timeout=20)
    return (r.stdout + r.stderr).rstrip()


def block(base, code_inner, src_text, stdin_attr, stdin_text):
    out = run_java(base, src_text, stdin_text)
    print(f"  {base}.java -> {out.splitlines()[0] if out else '(no output)'} ...")
    return (f'<pre class="code" data-file="{base}.java"{stdin_attr}>{code_inner}</pre>\n'
            f'<pre class="out">{html.escape(out, quote=False)}</pre>')


def prog(name):
    """Copy a fragment program: rename every class X -> XB (not inside string literals), rerun, paste output."""
    m = next((m for m in PROG_RE.finditer(SRC) if m.group(1) == f"{name}.java"), None)
    if not m:
        raise SystemExit(f"no program {name}.java")
    attrs, code = m.group(2), m.group(3)
    found = re.findall(r"\b(?:class|interface)\s+([A-Za-z_]\w*)", STRIP(code))
    classes = {c for c in found if c not in JAVA_KW and c[0].isupper()}
    print(f"  {name}: classes {sorted(classes)}")
    renamed = TOK.sub(lambda t: t.group(5) + "B" if t.group(5) in classes else t.group(0), code)
    stdin_m = re.search(r'data-stdin="([^"]*)"', attrs)
    stdin_text = html.unescape(stdin_m.group(1)).replace("|", "\n") + "\n" if stdin_m else ""
    base = name + "B"
    src = STRIP(renamed)
    if f"public class {base}" not in src:
        raise SystemExit(f"{name}: public class not renamed")
    return block(base, renamed, src, f' data-stdin="{stdin_m.group(1)}"' if stdin_m else "", stdin_text)


def new(name):
    src = (CALC / "new" / f"{name}.java").read_text(encoding="utf-8")
    spec = STDIN.get(name)
    stdin_attr = f' data-stdin="{spec}"' if spec else ""
    stdin_text = spec.replace("|", "\n") + "\n" if spec else ""
    return block(name, "<code>" + html.escape(src, quote=False) + "</code>", src, stdin_attr, stdin_text)


def expand(text):
    def rep(m):
        kind, arg = m.group(1), m.group(2).strip()
        return {"FIG": lambda: figure(arg), "PROG": lambda: prog(arg), "NEW": lambda: new(arg)}[kind]()
    return re.sub(r"\[\[(FIG|PROG|NEW) ([^\]]+)\]\]", rep, text)


if __name__ == "__main__":
    import content_B
    parts = [expand(p) for p in content_B.SECTIONS]
    OUT.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print("wrote", OUT, OUT.stat().st_size, "bytes")

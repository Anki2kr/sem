"""Compile + run each Java program 3 times (output must be identical), then fill {{JAVA Name}}
placeholders in calc/tpl/NN-slug.tpl.html and write B/NN-slug.html.

Usage: python calc/mk.py            (all templates)
       python calc/mk.py run NAME   (compile + run one program, print output)
"""
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

CALC = Path(__file__).resolve().parent
B = CALC.parent
PROGS = CALC / "progs"
RUN = CALC / "run"
TPL = CALC / "tpl"
JDK = Path(r"C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d\bc58aadb-6b23-47d4-a9f3-65e2388c01fb"
           r"\scratchpad\jdk\jdk-21.0.13+9\bin")
JAVAC = str(JDK / "javac.exe")
JAVA = str(JDK / "java.exe")
RUNS = 3
KW = ("abstract boolean break case catch char class continue default do double else extends final finally "
      "float for if implements import instanceof int interface long new package private protected public "
      "return short static super switch synchronized this throw throws try void while").split()
TOKEN = re.compile(r'("(?:\\.|[^"\\])*")|(//[^\n]*)|\b(' + "|".join(KW) + r")\b")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def highlight(code):
    out, pos = [], 0
    for m in TOKEN.finditer(code):
        out.append(esc(code[pos:m.start()]))
        if m.group(1):
            out.append(esc(m.group(1)))
        elif m.group(2):
            out.append('<span class="c">' + esc(m.group(2)) + "</span>")
        else:
            out.append('<span class="k">' + m.group(3) + "</span>")
        pos = m.end()
    out.append(esc(code[pos:]))
    return "".join(out)


def run_once(name, folder):
    subprocess.run([JAVAC, "-encoding", "UTF-8", f"{name}.java"], cwd=folder, check=True,
                   capture_output=True, text=True)
    r = subprocess.run([JAVA, "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", name], cwd=folder,
                       capture_output=True, text=True, encoding="utf-8", timeout=30)
    return (r.stdout + r.stderr).replace("\r", "").rstrip("\n"), r.returncode


def run_program(name):
    folder = RUN / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    shutil.copy(PROGS / f"{name}.java", folder / f"{name}.java")
    outs = []
    for _ in range(RUNS):
        out, rc = run_once(name, folder)
        outs.append(out)
        if rc:
            raise SystemExit(f"{name}: exit code {rc}\n{out}")
    if any(o != outs[0] for o in outs):
        raise SystemExit(f"{name}: output differs between runs\n" + "\n---\n".join(outs))
    return outs[0]


def block(name):
    src = (PROGS / f"{name}.java").read_text(encoding="utf-8").replace("\r", "").rstrip("\n")
    lines = src.count("\n") + 1
    out = run_program(name)
    print(f"  {name}: {lines} lines, {len(out.splitlines())} output lines, deterministic over {RUNS} runs")
    return (f'<pre class="code" data-file="{name}.java"><code>{highlight(src)}</code></pre>\n'
            f'<pre class="out">{esc(out)}</pre>')


def build(tpl):
    text = tpl.read_text(encoding="utf-8")
    text = re.sub(r"\{\{JAVA (\w+)\}\}", lambda m: block(m.group(1)), text)
    dest = B / tpl.name.replace(".tpl", "")
    dest.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", dest)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "run":
        print(run_program(sys.argv[2]))
    else:
        for t in sorted(TPL.glob("*.tpl.html")):
            build(t)

"""Compile and run every <pre class="code" data-file> in the given topic files; print the REAL output.
Mirrors check_java.py (fresh folder per program, stdout then stderr, data-stdin fed as input)."""
import html, re, subprocess, sys, shutil
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
JDK = Path(r"C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d\bc58aadb-6b23-47d4-a9f3-65e2388c01fb"
           r"\scratchpad\jdk\jdk-21.0.13+9\bin")
CALC = Path(__file__).parent / "run"
for frag in map(Path, sys.argv[1:]):
    s = frag.read_text(encoding="utf-8")
    for i, m in enumerate(re.finditer(r'<pre class="code" data-file="([^"]+)"([^>]*)>(.*?)</pre>', s, flags=re.S)):
        name, attrs, code = m.group(1), m.group(2), m.group(3)
        sm = re.search(r'data-stdin="([^"]*)"', attrs)
        stdin = html.unescape(sm.group(1)).replace("|", "\n") + "\n" if sm else ""
        src = html.unescape(re.sub(r"<[^>]+>", "", code))
        d = CALC / f"{frag.stem}-{i}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        (d / name).write_text(src, encoding="utf-8")
        c = subprocess.run([str(JDK / "javac.exe"), "-encoding", "UTF-8", name], cwd=d, capture_output=True, text=True)
        print(f"===== {frag.stem} #{i} {name} compile={'OK' if c.returncode == 0 else 'FAIL'}")
        if c.returncode:
            print(c.stderr); continue
        r = subprocess.run([str(JDK / "java.exe"), "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", name[:-5]],
                           cwd=d, input=stdin, capture_output=True, text=True, encoding="utf-8", timeout=20)
        print("--- output (stdout+stderr, rstripped) ---")
        print((r.stdout + r.stderr).rstrip())
        print(f"--- exit {r.returncode}")

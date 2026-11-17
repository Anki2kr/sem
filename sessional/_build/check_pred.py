"""Self-check for one predicted-questions part file: parts-pred/<key>/<G>.html.
Usage: python check_pred.py <key> <A|B>   -> HARD lines + exit 1 on any problem."""
import os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from build import Balance, text_of  # noqa: E402
from assemble_endsem import EMOJI, JDK_BIN, META  # noqa: E402

key, g = sys.argv[1], sys.argv[2]
f = HERE / "parts-pred" / key / f"{g}.html"
raw = f.read_bytes()
s = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
hard = []
if raw.startswith(b"\xef\xbb\xbf"):
    hard.append("BOM")
if re.search(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]", raw) or re.search(r"\t(heta|imes|ext|au|ilde|frac)|\r", s):
    hard.append("control character / eaten LaTeX backslash")
p = Balance(); p.feed(s); p.close()
hard += [f"tags: {e}" for e in p.errors[:10]] + ([f"tags: unclosed {[t for t, _ in p.stack[:6]]}"] if p.stack else [])
hard += [f"duplicate id {i}" for i in sorted({i for i in p.ids if p.ids.count(i) > 1})]
hard += [f"id {i!r} must start with iq or pred-" for i in p.ids if not re.match(r"(iq|pred-)", i)]
hard += [f"link #{a}: only #top allowed" for a in set(re.findall(r'href="#([^"]+)"', s)) if a != "top"]
for tag in ("<style", "<script", " style=", "<img"):
    if tag in s:
        hard.append(f"forbidden {tag.strip()}")
if (m := EMOJI.search(s)):
    hard.append(f"emoji {m.group()!r}")
if (m := META.search(text_of(s))) or (m := re.search(r"\bfragment\b|group [AB]\b", text_of(s))):
    hard.append(f"process text in student notes: {m.group()!r}")
if s.count('<figure class="fig"') != s.count("<figcaption"):
    hard.append("figure without figcaption")
if key == "java":
    if "$" in re.sub(r"<(pre|code)\b.*?</\1>", " ", s, flags=re.S):
        hard.append("a $ outside code (Java notes use no LaTeX)")
    names = re.findall(r'data-file="([^"]+)"', s)
    hard += [f"duplicate data-file {n}" for n in sorted({n for n in names if names.count(n) > 1})]
    r = subprocess.run([sys.executable, str(HERE / "check_java.py"), str(f)], capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, JDK_BIN=os.environ.get("JDK_BIN") or JDK_BIN))
    hard += [f"java: {l.strip()}" for l in r.stdout.splitlines()
             if any(w in l for w in ("COMPILE FAIL", "MISMATCH", "TIMEOUT", "NO OUTPUT"))]
else:
    tmp_in, tmp_out = f.with_suffix(".check.html"), f.with_suffix(".check-out.html")
    tmp_in.write_text(s, encoding="utf-8")
    r = subprocess.run(["node", str(HERE / "render_math.mjs"), str(tmp_in), str(tmp_out)], capture_output=True,
                       text=True, encoding="utf-8")
    if r.returncode:
        hard.append("math: " + " | ".join(l for l in r.stderr.splitlines()
                                          if "KaTeX" in l or "source:" in l or "unpaired" in l)[:500])
    tmp_in.unlink(missing_ok=True); tmp_out.unlink(missing_ok=True)
iqs = re.findall(r'<section class="topic" id="(iq\d+)">', s)
print(f"== {key} {g}: iq sections {iqs} | figures={s.count('<figure class=')} "
      f"programs={s.count('data-file=')} short={s.count('<dt>')} words={len(text_of(s).split())}")
for h in hard:
    print("  HARD:", h)
sys.exit(1 if hard else 0)

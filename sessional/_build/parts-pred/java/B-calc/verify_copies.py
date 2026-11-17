"""Check verbatim copies: each B program/figure equals the fragment text once the B suffix is removed."""
import re, sys
sys.path.insert(0, ".")
import make_B as m
B = (m.CALC.parents[0] / "B.html").read_text(encoding="utf-8")
bad = 0
for pm in re.finditer(r'<pre class="code" data-file="([^"]+)\.java"[^>]*>(.*?)</pre>', B, re.S):
    base = pm.group(1)
    if not base.endswith("B"):
        continue  # new program, not copied
    orig = base[:-1]
    fm = next((x for x in m.PROG_RE.finditer(m.SRC) if x.group(1) == orig + ".java"), None)
    if fm is None:
        print("no fragment for", base); bad += 1; continue
    back = re.sub(r"\b(\w+)B\b", lambda t: t.group(1) if t.group(1)[0].isupper() and (t.group(1) + "B") else t.group(0), pm.group(2))
    back = re.sub(r"\b([A-Z]\w*)B\b", r"\1", pm.group(2))
    same = back.strip() == fm.group(3).strip()
    print(("OK   " if same else "DIFF ") + base)
    bad += (not same)
for fig in m.FIG_RE.findall(B):
    if fig not in m.SRC:
        print("figure not verbatim:", fig[:80]); bad += 1
print("figures checked:", len(m.FIG_RE.findall(B)), "| problems:", bad)

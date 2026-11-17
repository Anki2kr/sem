import pathlib, re
D = pathlib.Path(r"C:/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/speech-u3/A")
BS = chr(92); BEL = chr(7); FF = chr(12)
p = D / "01-lpcquant.html"
t = p.read_text(encoding="utf-8")
t = t.replace(BEL + BS + "arcsin", BS + "arcsin")
p.write_text(t, encoding="utf-8", newline="")
p = D / "03-rclar.html"
t = p.read_text(encoding="utf-8")
t = t.replace(FF + "rac{", BS + "frac{")
p.write_text(t, encoding="utf-8", newline="")
for f in ["01-lpcquant.html", "03-rclar.html"]:
    s = (D / f).read_text(encoding="utf-8")
    print(f, "ctrl:", len(re.findall(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", s)), "arcsin:", s.count(BS + "arcsin"), "frac:", s.count(BS + "frac"))

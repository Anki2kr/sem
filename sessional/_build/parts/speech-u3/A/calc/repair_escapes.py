import pathlib
D = pathlib.Path(r"C:/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/speech-u3/A")
BS = chr(92)
fixes = {
    "01-lpcquant.html": [("rcsin k_m$, bounded", BS + "arcsin k_m$, bounded")],
    "03-rclar.html": [("10}rac{1+k}", "10}" + BS + "frac{1+k}"), ("Inverse $rac{10^{g}", "Inverse $" + BS + "frac{10^{g}")],
}
for f, pairs in fixes.items():
    p = D / f
    t = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert t.count(a) == 1, (f, a, t.count(a))
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="")
    print("fixed", f)

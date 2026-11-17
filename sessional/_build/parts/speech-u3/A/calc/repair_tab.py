import pathlib
p = pathlib.Path(r"C:/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/speech-u3/A/05-lsf.html")
t = p.read_text(encoding="utf-8")
BS = chr(92); TAB = chr(9)
assert t.count(TAB + "o 1$") == 1
t = t.replace(TAB + "o 1$", BS + "to 1$")
p.write_text(t, encoding="utf-8", newline="")
print("tab left:", t.count(TAB))

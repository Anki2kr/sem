import sys, pymupdf, pathlib
out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
for p in sys.argv[2:]:
    doc = pymupdf.open(p)
    text = "\n".join(pg.get_text() for pg in doc)
    name = pathlib.Path(p).stem.replace(" ", "_")
    (out / f"{name}.txt").write_text(text, encoding="utf-8")
    print(name, len(doc), "pages", len(text), "chars")

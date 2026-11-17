import sys, pymupdf, pathlib
dpi = 130
for p in sys.argv[1:]:
    doc = pymupdf.open(p)
    stem = pathlib.Path(p).stem.replace(" ", "_")
    for i, pg in enumerate(doc, 1):
        pg.get_pixmap(dpi=dpi).save(f"{stem}_p{i}.png")
        print(f"{stem}_p{i}.png")

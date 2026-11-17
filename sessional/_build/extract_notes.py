"""Extract the class-notes PDFs for the writer agents: text per page + a PNG of every page that is scanned or
has figures. Output: classnotes/<key>/<pdf-slug>/text.txt + pNN.png (ignored by git; PDFs are not in the repo).
Usage: python extract_notes.py          (needs pymupdf; the Read tool cannot open PDFs on this machine)"""
import re, sys
from pathlib import Path
import pymupdf

SEM5 = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent / "classnotes"
JOBS = {
    "ml-u3": ["ML/ML UNIT 3.pdf", "ML/U3_K-means.pdf", "ML/U3_Dimensionality Reduction.pdf", "ML/U3_PCA.pdf",
              "ML/U3_MATRIX FACTORIZATION AND MATRIX COMPLETION.pdf", "ML/U3_Matrix Factorization and Completion.pdf",
              "ML/U3_Ensemble Mothods.pdf"],
    "ml-u4": ["ML/U4_Scalable Machine Learning.pdf", "ML/U4_Bayesian Inference.pdf"],
    "speech-u3": ["Speech Audio/3 unit.pdf", "Speech Audio/quantization unit 2 and 3.pdf"],
    "java-u4": ["java/U4_JAVA INPUT-OUTPUTpdf.pdf"],
    "daav-u3": ["DAAV/U3_NOTES.pdf"],
    "daav-u4": ["DAAV/U4_(R17A0528 ) Big Data Analytics Digital notes.pdf", "DAAV/U4_BDA_map reduce.pdf"],
    "pyq": ["java/PYQ java 2024.pdf", "java/PYQ may 2023.pdf", "java/bca_g_25.pdf", "DAAV/BTECHmay25.pdf"],
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for key, files in JOBS.items():
        for f in files:
            src = SEM5 / f
            if not src.exists():
                print("missing", src); continue
            d = pymupdf.open(src)
            slug = re.sub(r"[^a-z0-9]+", "-", Path(f).stem.lower()).strip("-")
            dd = OUT / key / slug
            dd.mkdir(parents=True, exist_ok=True)
            txt = []
            for i, pg in enumerate(d, 1):
                t = pg.get_text()
                txt.append(f"\n===== PAGE {i} =====\n{t}")
                if len(t.strip()) < 1500 or pg.get_images():   # scanned or figure-bearing page -> PNG
                    pg.get_pixmap(dpi=130 if key in ("pyq", "daav-u3") else 110).save(str(dd / f"p{i:02d}.png"))
            (dd / "text.txt").write_text("".join(txt), encoding="utf-8")
            print(key, slug, d.page_count, "pngs:", len(list(dd.glob("*.png"))))

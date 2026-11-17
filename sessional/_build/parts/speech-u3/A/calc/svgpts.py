"""Coordinates for the SVG figures in group A (computed, not typed by hand)."""
import math
import numpy as np


def spectrum(coefs, w, gain=1.0):
    z = np.exp(1j * w)
    A = 1.0 + 0j
    for k, ak in enumerate(coefs, start=1):
        A = A - ak * z ** (-k)
    return gain ** 2 / np.abs(A) ** 2


# Fig 3.x envelope plot: x = omega 0..pi over [70, 690], y = dB -8..+8 over [220, 40]
def xmap(w):
    return 70 + (w / math.pi) * 620


def ymap(db, lo=-8.0, hi=8.0):
    return 220 - (db - lo) / (hi - lo) * 180


ws = np.linspace(0, math.pi, 41)
orig = [10 * math.log10(spectrum([0.7321, -0.25], w)) for w in ws]
quant = [10 * math.log10(spectrum([0.7, -0.25], w)) for w in ws]
print("ENVELOPE ORIG:", " ".join(f"{xmap(w):.1f},{ymap(d):.1f}" for w, d in zip(ws, orig)))
print("ENVELOPE QUANT:", " ".join(f"{xmap(w):.1f},{ymap(d):.1f}" for w, d in zip(ws, quant)))
for k in range(5):
    w = k * math.pi / 4
    print("sample", round(w, 4), round(xmap(w), 1), round(ymap(10 * math.log10(spectrum([0.7321, -0.25], w))), 1),
          round(ymap(10 * math.log10(spectrum([0.7, -0.25], w))), 1))
print("zero dB y:", round(ymap(0), 1))

# Fig LAR vs k: x = k -1..1 over [80, 660], y = LAR -2..2 over [200, 40]
def kx(k):
    return 80 + (k + 1) / 2 * 580


def ly(g):
    return 120 - g / 2.0 * 80


ks = np.linspace(-0.95, 0.95, 39)
pts = [(kx(k), ly(math.log10((1 + k) / (1 - k)))) for k in ks]
print("LAR CURVE:", " ".join(f"{x:.1f},{y:.1f}" for x, y in pts))
for k in [0.0, 0.5, 0.9, 0.99]:
    print("LAR pt k", k, round(kx(k), 1), round(ly(math.log10((1 + k) / (1 - k))), 1))

# Unit circle: centre (200, 120), radius 100, for LSF figure
cx, cy, r = 200, 120, 100
roots = [("Q", 0.0, "Q root z=+1"), ("P", 0.722734, "P root"), ("Q", math.pi / 2, "Q root"), ("P", math.pi, "P root z=-1")]
for tag, w, _ in roots:
    print("ROOT", tag, round(w, 4), round(cx + r * math.cos(w), 1), round(cy - r * math.sin(w), 1))

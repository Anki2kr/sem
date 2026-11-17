"""Speech u3 group A numericals. Every number used in the notes comes from this script."""
import math
import numpy as np

np.set_printoptions(precision=6, suppress=True)


def section(title):
    print("\n==== " + title + " ====")


# ---------- 3.1 bit rates (fact sheet numbers) ----------
section("3.1 bit rates")
print("GSM LAR bits per frame:", sum([6, 6, 5, 5, 4, 4, 3, 3]))
print("GSM LAR rate kbps:", sum([6, 6, 5, 5, 4, 4, 3, 3]) / 0.020 / 1000)
print("LPC-10 rate kbps:", 54 / 0.0225 / 1000)
print("LPC-10 frame samples at 8 kHz:", 0.0225 * 8000)
print("G.729 LSP bits:", 1 + 7 + 5 + 5, " rate kbps (10 ms):", 18 / 0.010 / 1000)

# ---------- 3.1 scalar quantization example from handwritten notes ----------
section("3.1 scalar quantization (notes example 0.7321, step 0.1)")
step = 0.1
a = 0.7321
idx = round(a / step)
print("index", idx, "quantized", round(idx * step, 4), "error", round(a - idx * step, 4))

# ---------- 3.2 spectral distortion ----------
section("3.2 spectral distortion (A from a1=0.7321,a2=-0.25 vs quantized a1=0.7)")
omegas = np.array([0, math.pi / 4, math.pi / 2, 3 * math.pi / 4, math.pi])


def spectrum(coefs, w, gain=1.0):
    # A(z) = 1 - sum a_k z^-k ; S(w) = G^2 / |A(e^{jw})|^2
    z = np.exp(1j * w)
    A = 1.0 + 0j
    for k, ak in enumerate(coefs, start=1):
        A = A - ak * z ** (-k)
    return gain ** 2 / np.abs(A) ** 2


orig = [0.7321, -0.25]
quant = [0.7, -0.25]
S = np.array([spectrum(orig, w) for w in omegas])
Sh = np.array([spectrum(quant, w) for w in omegas])
dB_S = 10 * np.log10(S)
dB_Sh = 10 * np.log10(Sh)
for w, s, sh, d1, d2 in zip(omegas, S, Sh, dB_S, dB_Sh):
    print(f"w={w:.4f} S={s:.5f} Sh={sh:.5f} dBS={d1:.4f} dBSh={d2:.4f} diff={d1-d2:.4f}")
SD = math.sqrt(np.mean((dB_S - dB_Sh) ** 2))
print("SD dB (N=5 bins):", round(SD, 4))
print("sum of squared diffs:", round(float(np.sum((dB_S - dB_Sh) ** 2)), 5))

# envelope curves for figure (25 points)
ws = np.linspace(0, math.pi, 25)
curve_o = [10 * math.log10(spectrum(orig, w)) for w in ws]
curve_q = [10 * math.log10(spectrum(quant, w)) for w in ws]
print("curve dB range orig:", round(min(curve_o), 2), round(max(curve_o), 2))
print("curve dB range quant:", round(min(curve_q), 2), round(max(curve_q), 2))

# ---------- 3.3 reflection coefficients and LAR ----------
section("3.3 LAR table")


def lar(k):
    return math.log10((1 + k) / (1 - k))


def dlar(k):
    return 2 / (math.log(10) * (1 - k * k))


def inv_lar(g):
    return (10 ** g - 1) / (10 ** g + 1)


for k in [0.0, 0.5, 0.9, 0.99, -0.5]:
    g = lar(k)
    print(f"k={k:+.2f} LAR={g:.5f} dLAR/dk={dlar(k):.5f} inv={inv_lar(g):.6f}")

section("3.3 Unit II example RCs k1=0.6, k2=-0.25")
for k in [0.6, -0.25]:
    g = lar(k)
    print(f"k={k} LAR={g:.6f} inv={inv_lar(g):.6f}")

# curve for figure: LAR vs k
ks = np.linspace(-0.95, 0.95, 21)
print("LAR curve pts:", [(round(float(k), 3), round(lar(float(k)), 4)) for k in ks[::2]])

# ---------- 3.4 bit allocation ----------
section("3.4 optimal bit allocation, b_i = bbar + 0.5 log2(s_i^2 / geo-mean)")
var = np.array([9.0, 3.0, 1.0, 0.5])
M = len(var)
bbar = 3.0
geo = float(np.prod(var) ** (1.0 / M))
print("geometric mean of variances:", round(geo, 6))
b_real = [bbar + 0.5 * math.log2(v / geo) for v in var]
for v, b in zip(var, b_real):
    print(f"var={v} b_real={b:.6f}")
print("sum real bits:", round(sum(b_real), 6), "target", M * bbar)
# largest remainder rounding keeping total
target = int(M * bbar)
floors = [math.floor(b) for b in b_real]
rem = [b - f for b, f in zip(b_real, floors)]
short = target - sum(floors)
order = sorted(range(M), key=lambda i: -rem[i])
b_int = floors[:]
for i in order[:short]:
    b_int[i] += 1
print("floors", floors, "remainders", [round(r, 4) for r in rem], "extra to", order[:short])
print("integer bits:", b_int, "sum", sum(b_int))
print("LPC-10 check 54/22.5 ms ->", 54 / 0.0225)

# ---------- 3.5 / 3.6 LSF from A(z) = 1 - 0.75 z^-1 + 0.25 z^-2 ----------
section("3.6 LPC to LSF, order 2, a1=0.75, a2=-0.25")
A = np.array([1.0, -0.75, 0.25])          # coefficients in powers of z^-1
Ar = A[::-1]
# P(z) = A(z) + z^-(p+1) A(z^-1), Q = A - z^-(p+1) A(z^-1), p = 2
Ppoly = np.zeros(4)
Qpoly = np.zeros(4)
Ppoly[:3] += A
Ppoly[1:] += A[::-1]
Qpoly[:3] += A
Qpoly[1:] -= A[::-1]
print("P coeffs (z^0..z^-3):", Ppoly)
print("Q coeffs (z^0..z^-3):", Qpoly)
print("P(z=-1)=", np.polyval(Ppoly[::-1], -1), " Q(z=+1)=", np.polyval(Qpoly[::-1], 1))
# reduced polynomials: divide by (1 + z^-1) for P and (1 - z^-1) for Q
Pr, rP = np.polydiv(Ppoly, np.array([1.0, 1.0]))
Qr, rQ = np.polydiv(Qpoly, np.array([1.0, -1.0]))
print("P' coeffs:", Pr, "remainder", rP)
print("Q' coeffs:", Qr, "remainder", rQ)
# roots in z (powers of z, so reverse arrays for np.roots)
rootsP = np.roots(Pr)  # Pr is in ascending powers of z^-1 -> use as z-polynomial with leading 1
rootsQ = np.roots(Qr)
print("roots P':", rootsP, "|r|:", np.abs(rootsP))
print("roots Q':", rootsQ, "|r|:", np.abs(rootsQ))
w_P = sorted(np.abs(np.angle(rootsP)))
w_Q = sorted(np.abs(np.angle(rootsQ)))
print("omega from P'", [round(float(w), 6) for w in w_P])
print("omega from Q'", [round(float(w), 6) for w in w_Q])
print("Hz at 8 kHz from P'", [round(float(w) * 8000 / (2 * math.pi), 2) for w in w_P])
print("Hz at 8 kHz from Q'", [round(float(w) * 8000 / (2 * math.pi), 2) for w in w_Q])
print("arccos(0.75) =", math.acos(0.75), " Hz", math.acos(0.75) * 8000 / (2 * math.pi))
print("pi/2 Hz", (math.pi / 2) * 8000 / (2 * math.pi))
# back conversion: A = (P + Q)/2 with P = (1+z^-1)P', Q = (1-z^-1)Q'
Pfull = np.polymul(np.array([1.0, 1.0]), Pr)
Qfull = np.polymul(np.array([1.0, -1.0]), Qr)
print("back-converted A:", (Pfull + Qfull) / 2)

# unit-circle angles of all 4 roots (for figure): include trivial roots
print("trivial root P: z=-1 -> omega = pi ; trivial root Q: z=+1 -> omega = 0")

# ---------- 3.7 LSF quantization ----------
section("3.7 G.729 LSP bits")
print("LSP bits sum:", 1 + 7 + 5 + 5)

# ---------- 3.2 curve for SVG ----------
section("SVG points, envelope (x in 0..640 for omega 0..pi, y in dB)")

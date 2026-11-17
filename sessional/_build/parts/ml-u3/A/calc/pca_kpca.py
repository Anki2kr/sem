"""PCA, kernel k-means and kernel PCA numericals for ml-u3-A (03, 05, 06)."""
import numpy as np

np.set_printoptions(precision=6, suppress=True)

print("=== 05 PCA: class-notes numerical (X1 = 4,8,13,7 ; X2 = 11,4,5,14) ===")
X1 = np.array([4, 8, 13, 7], dtype=float)
X2 = np.array([11, 4, 5, 14], dtype=float)
N = len(X1)
m1, m2 = X1.mean(), X2.mean()
print("means", m1, m2)
d1, d2 = X1 - m1, X2 - m2
print("deviations X1", d1, " X2", d2)
c11 = np.sum(d1 * d1) / (N - 1)
c12 = np.sum(d1 * d2) / (N - 1)
c22 = np.sum(d2 * d2) / (N - 1)
S = np.array([[c11, c12], [c12, c22]])
print("S =\n", S)
tr, det = np.trace(S), np.linalg.det(S)
print(f"characteristic eq: lambda^2 - {tr:g} lambda + {det:g} = 0")
disc = np.sqrt(tr * tr - 4 * det)
lam1 = (tr + disc) / 2
lam2 = (tr - disc) / 2
print(f"lambda1 = {lam1:.4f}, lambda2 = {lam2:.4f}, sqrt(565) = {np.sqrt(565):.4f}")
print("explained variance:", lam1 / tr * 100, lam2 / tr * 100)
# eigenvector for lambda1 from (S - lam1 I) u = 0 with u1 = c12 * t ... use the notes' form u = (11, 14 - lam1)
u = np.array([-c12, c11 - lam1])
u = np.array([11.0, 14.0 - lam1])  # notes' choice (first row: (14 - lam) u1 - 11 u2 = 0 -> u2/u1 = (14-lam)/11)
norm = np.linalg.norm(u)
e1 = u / norm
print("norm of U1 =", round(norm, 4), " e1 =", np.round(e1, 4))
e2 = np.array([-e1[1], e1[0]])
print("e2 =", np.round(e2, 4))
print("check S e1 - lam1 e1 =", np.round(S @ e1 - lam1 * e1, 10))
print("check orthogonal e1.e2 =", round(float(e1 @ e2), 12))

scores = np.array([e1 @ np.array([a, b]) for a, b in zip(d1, d2)])
print("PC1 scores e1^T (x - mean):", np.round(scores, 6))
print("  notes Table 4.3 shows -4.3052 3.7361 5.6928 -5.1238 ; Table 4.4 shows -4.305187 3.736129 5.692828 -5.123769")
print("  point 1 by hand: 0.5574*(4-8) - 0.8303*(11-8.5) =", round(0.5574 * -4 - 0.8303 * 2.5, 5))
print("PC2 scores:", np.round([e2 @ np.array([a, b]) for a, b in zip(d1, d2)], 6))
print("variance of PC1 scores (N-1):", round(np.sum(scores ** 2) / (N - 1), 4), " = lambda1?", round(lam1, 4))
print("variance of PC2 scores (N-1):", round(np.sum((np.array([e2 @ np.array([a, b]) for a, b in zip(d1, d2)]))**2) / (N - 1), 4))
print("reconstruction error with PC1 only (sum sq):",
      round(float(np.sum((np.outer(scores, e1) + np.array([m1, m2]) - np.column_stack([X1, X2])) ** 2)), 4))
print("total variance var1+var2 =", c11 + c22, " ; lambda1+lambda2 =", lam1 + lam2)

print("\n=== 05 PCA: slide numbers (text only, not recomputed) ===")
v1, v2 = 6.67, 6.24
print("slide variances V1+V2 =", v1 + v2, " ; PC1+PC2 variances =", 9.88 + 3.03)
print("PC1 share of total variance:", round(9.88 / 12.91 * 100, 2), "%")
print("70 % threshold: PC1 alone gives", round(9.88 / 12.91 * 100, 1), "% ; keep PC1 and PC2 = 100 %")

print("\n=== 03 Kernel k-means: RBF kernel, 1-D points, gamma = 0.5 ===")
g = 0.5
def K(a, b):
    return np.exp(-g * (a - b) ** 2)
A = [0.0, 1.0]
B = [4.0, 5.0]
x = 2.0
print("K(x,x) =", K(x, x))
for name, C in (("A", A), ("B", B)):
    s_x = sum(K(x, c) for c in C)
    intra = sum(K(a, b) for a in C for b in C) / len(C) ** 2
    term2 = 2 * s_x / len(C)
    d2 = K(x, x) - term2 + intra
    print(f"cluster {name} {C}: sum K(x,xi) = {s_x:.4f}; (2/|C|) sum = {term2:.4f}; "
          f"(1/|C|^2) sum sum K(xi,xl) = {intra:.4f}; squared feature distance = {d2:.4f}")
    print(f"   individual K(x,xi): {[round(K(x,c),4) for c in C]}  pair K: {[[round(K(a,b),4) for b in C] for a in C]}")
print("nearest cluster: A (smaller squared feature distance)")

print("\nRing points for SVG (radius 1 and 3, 8 points each, rounded coordinates):")
ang = np.arange(8) * 2 * np.pi / 8
inner = [(round(np.cos(a) * 1.0, 3), round(np.sin(a) * 1.0, 3)) for a in ang]
outer = [(round(np.cos(a) * 3.0, 3), round(np.sin(a) * 3.0, 3)) for a in ang]
print("inner", inner)
print("outer", outer)

print("\n=== 06 Kernel PCA: 3 points x = 0, 1, 2, RBF gamma = 0.5 ===")
xs = np.array([0.0, 1.0, 2.0])
Km = np.exp(-0.5 * (xs[:, None] - xs[None, :]) ** 2)
print("K =\n", Km)
n = len(xs)
one = np.ones((n, n)) / n
Kc = Km - one @ Km - Km @ one + one @ Km @ one
print("centred K~ =\n", Kc)
vals, vecs = np.linalg.eigh(Kc)
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
print("eigenvalues (descending):", np.round(vals, 6))
for k in range(2):
    u = vecs[:, k]
    # sign: make the largest-magnitude entry positive for readability
    if u[np.argmax(np.abs(u))] < 0:
        u = -u
    print(f"unit eigenvector {k+1}:", np.round(u, 6))
    alpha = u / np.sqrt(vals[k])
    print(f"  alpha_{k+1} = u/sqrt(lambda) =", np.round(alpha, 6), " check lambda*alpha.alpha =", round(vals[k] * alpha @ alpha, 6))
    score = Kc @ alpha
    print(f"  training scores (K~ alpha) =", np.round(score, 6))
print("centred K~ has rank <= n-1, so the smallest eigenvalue is ~0:", round(vals[-1], 10))
print("sum of eigenvalues = trace(K~) =", round(np.trace(Kc), 6), " ; sum =", round(vals.sum(), 6))
print("explained (positive eigenvalues only):", np.round(vals[:2] / vals[:2].sum() * 100, 2))

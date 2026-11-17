"""Extra PCA facts for 05: full-precision eigenvector, scores and one-point reconstruction."""
import numpy as np
np.set_printoptions(precision=6, suppress=True)
X = np.array([[4, 11], [8, 4], [13, 5], [7, 14]], dtype=float)
mean = X.mean(axis=0)
S = np.cov(X.T, ddof=1)
w, V = np.linalg.eigh(S)
o = np.argsort(w)[::-1]
w, V = w[o], V[:, o]
e1 = V[:, 0] if V[0, 0] > 0 else -V[:, 0]
e2 = V[:, 1]
print("S", S.tolist()); print("eig", w); print("e1", e1, "e2", e2)
z = (X - mean) @ e1
print("PC1 scores", z)
print("one-point reconstruction of point 1 from PC1 only:", mean + z[0] * e1)
print("explained", w / w.sum() * 100)
print("sqrt(lambda1)", np.sqrt(w[0]))

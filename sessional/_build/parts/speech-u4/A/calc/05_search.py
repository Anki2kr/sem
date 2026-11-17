# Topic 4.5: toy codebook search. h = [1, 0.5, 0.25]; H lower-triangular Toeplitz; 3 codevectors of length 3
import numpy as np
h = np.array([1.0, 0.5, 0.25])
H = np.array([[h[i-j] if i >= j else 0.0 for j in range(3)] for i in range(3)])
print("H =\n", H)
x = np.array([1.0, 1.0, 0.5])            # target (weighted speech minus ZIR, toy)
C = {"c1": np.array([1.0, 0.0, 0.0]),
     "c2": np.array([0.0, 1.0, 0.0]),
     "c3": np.array([1.0, -1.0, 1.0])}
xx = x @ x
print("x =", x, " x.x =", xx)
best = None
for name, c in C.items():
    y = H @ c
    xy = x @ y
    yy = y @ y
    crit = xy**2 / yy
    g = xy / yy
    E = xx - crit
    print(f"{name}: c={c}, y=Hc={y}, x.y={xy:.4f}, y.y={yy:.4f}, (x.y)^2/(y.y)={crit:.4f}, g={g:.4f}, E_min={E:.4f}")
    if best is None or crit > best[1]:
        best = (name, crit, g, E)
print("best =", best[0], " crit =", round(best[1], 4), " gain =", round(best[2], 4), " error =", round(best[3], 4))
# verify E(g) = |x - g y|^2 at the best candidate equals the closed form
c = C[best[0]]; y = H @ c; g = best[2]
print("direct |x - g y|^2 =", round(float(np.sum((x - g*y)**2)), 4))

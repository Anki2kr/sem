"""Topics 4.8 and 4.9: adaptive (pitch) codebook vectors and the closed-loop lag search.

Toy numbers only (exam illustration). Every value used in the HTML is printed here.
Run: "C:\\Users\\ankit\\OneDrive\\Desktop\\Coding\\DSA-Tracker\\venv\\Scripts\\python.exe" adaptive_search.py
"""
import numpy as np

np.set_printoptions(precision=4, suppress=True)

# ---- 4.8: past excitation buffer u[-8..-1] (8 samples), subframe length N = 4 ----
BUF = np.array([0.5, -0.2, 0.8, 0.1, -0.6, 0.3, 0.9, -0.4])   # BUF[0] = u[-8], BUF[-1] = u[-1]
N = 4


def acb_vector(buf, lag, n_sub):
    """Codevector for integer lag T: v[n] = u[n - T].

    Samples with n - T < 0 come from the buffer. Samples that fall inside the
    current subframe (n - T >= 0) reuse the vector already built, i.e. the
    periodic extension used when T < subframe length.
    """
    length = len(buf)
    v = []
    for n in range(n_sub):
        idx = n - lag
        val = buf[length + idx] if idx < 0 else v[idx]
        v.append(val)
    return np.array(v)


print("== 4.8 adaptive codevectors (N = 4) ==")
for lag in (5, 3):
    v = acb_vector(BUF, lag, N)
    print(f"T = {lag}: v = {v}")
# hand check: T = 5 -> u[-5], u[-4], u[-3], u[-2] = 0.1, -0.6, 0.3, 0.9
assert np.allclose(acb_vector(BUF, 5, N), [0.1, -0.6, 0.3, 0.9])
# T = 3 < N -> 0.3, 0.9, -0.4, then periodic repeat 0.3
assert np.allclose(acb_vector(BUF, 3, N), [0.3, 0.9, -0.4, 0.3])

# ---- 4.9: closed-loop search over candidate lags ----
H_TAPS = np.array([1.0, 0.5, 0.25])      # impulse response of weighted synthesis filter (truncated)
X = np.array([0.8, 0.5, -0.2, 0.4])      # target (weighted speech for this subframe)


def h_matrix(h, n_sub):
    """Lower-triangular Toeplitz matrix H so that y = H v = first n_sub samples of h * v."""
    hh = np.zeros(n_sub)
    hh[:min(len(h), n_sub)] = h[:n_sub]
    m = np.zeros((n_sub, n_sub))
    for i in range(n_sub):
        for j in range(i + 1):
            m[i, j] = hh[i - j]
    return m


HM = h_matrix(H_TAPS, N)
print("\nH matrix:\n", HM)

rows = []
for lag in (3, 4, 5):
    v = acb_vector(BUF, lag, N)
    y = HM @ v
    xy = float(X @ y)
    yy = float(y @ y)
    crit = xy * xy / yy
    beta = xy / yy
    rows.append((lag, v, y, xy, yy, crit, beta))
    print(f"\nT={lag}: v={v}  y=Hv={y}  x.y={xy:.4f}  y.y={yy:.4f}  "
          f"crit={crit:.4f}  beta={beta:.4f}")

best = max(rows, key=lambda r: r[5])
lag_b, v_b, y_b, xy_b, yy_b, crit_b, beta_b = best
x2 = X - beta_b * y_b
print(f"\nBest lag T = {lag_b}, crit = {crit_b:.4f}, beta = {beta_b:.4f}")
print(f"Second-stage target x2 = x - beta*y = {x2}")
print(f"Check: x2 . y = {float(x2 @ y_b):.2e} (should be ~0, residual orthogonal to y)")

assert lag_b in (3, 4, 5)
assert abs(float(x2 @ y_b)) < 1e-12

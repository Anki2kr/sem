# Topic 4.7: ZIR / ZSR superposition for y[n] = 0.5 y[n-1] + x[n], memory y[-1] = 2, input c = [1, 0, -1]
import numpy as np
a, ym1 = 0.5, 2.0
c = np.array([1.0, 0.0, -1.0])
def run(inp, state):
    y, prev = [], state
    for v in inp:
        prev = v + a * prev
        y.append(prev)
    return np.array(y)
full = run(c, ym1)
zir = run(np.zeros(3), ym1)          # input zero, memory only
zsr = run(c, 0.0)                    # memory zero, input only
print("full  =", full)
print("ZIR   =", zir)
print("ZSR   =", zsr)
print("ZIR+ZSR =", zir + zsr, " equal to full:", np.allclose(zir + zsr, full))
# CELP view: target x (toy), x' = x - ZIR; compare the criterion with full-output error
x = np.array([1.5, 0.8, -0.2])
xp = x - zir
print("target x' = x - ZIR =", np.round(xp, 4))
H = np.array([[1, 0, 0], [0.5, 1, 0], [0.25, 0.5, 1.0]])   # impulse response of 1/(1-0.5z^-1): 1, 0.5, 0.25
print("H c = ZSR? ", np.allclose(H @ c, zsr))
for name, cc in {"c1": c, "c2": np.array([0.0, 1.0, 0.0])}.items():
    yk = H @ cc
    g = (xp @ yk) / (yk @ yk)
    E_red = float(np.sum((xp - g * yk) ** 2))
    # full-output error at the same gain must be identical
    E_full = float(np.sum((x - (zir + g * yk)) ** 2))
    print(f"{name}: y=Hc={yk}, x'.y={xp@yk:.4f}, y.y={yk@yk:.4f}, g={g:.4f}, E(reduced)={E_red:.4f}, E(full)={E_full:.4f}")

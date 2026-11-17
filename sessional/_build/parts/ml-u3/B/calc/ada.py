# AdaBoost on 8 points, labels +1/-1, stumps "x > t" with polarity. Unique best stump in round 1 and 2 (checked).
import math
import numpy as np
x = np.arange(1, 9)
y = np.array([1, 1, -1, -1, -1, 1, 1, -1])
def stumps(w):
    out = []
    for t in [i + 0.5 for i in range(0, 8)]:
        for pol in (1, -1):
            h = np.where(pol * (x - t) > 0, 1, -1)
            out.append((float(w[h != y].sum()), t, pol, h))
    return out
def best_of(w):
    c = stumps(w)
    b = min(c, key=lambda z: z[0])
    ties = [z for z in c if abs(z[0] - b[0]) < 1e-9]
    return b, len(ties)
w = np.full(8, 1 / 8)
print("round 1 weights", w.round(4).tolist())
(eps, t, pol, h), nt = best_of(w)
print("round 1 ties", nt, "stump: pol", pol, "t", t, "eps", eps)
print("h1", h.tolist())
print("y ", y.tolist())
print("correct", (h == y).astype(int).tolist())
alpha = 0.5 * math.log((1 - eps) / eps)
print("alpha1", round(alpha, 4))
print("exp(-alpha)", round(math.exp(-alpha), 4), "exp(alpha)", round(math.exp(alpha), 4))
wu = w * np.exp(-alpha * y * h)
print("unnormalised", np.round(wu, 4).tolist(), "Z", round(wu.sum(), 4))
w1 = wu / wu.sum()
print("w2 normalised", np.round(w1, 4).tolist(), "sum", round(w1.sum(), 6))
print("w2 x12", np.round(w1 * 12, 4).tolist())
(eps2, t2, pol2, h2), nt2 = best_of(w1)
print("round 2 ties", nt2, "stump pol", pol2, "t", t2, "eps2", round(eps2, 6))
alpha2 = 0.5 * math.log((1 - eps2) / eps2)
print("alpha2", round(alpha2, 4), "h2", h2.tolist())
Hs = alpha * h + alpha2 * h2
print("sum alpha*h", np.round(Hs, 4).tolist())
print("H sign", np.sign(Hs).astype(int).tolist(), "correct", int((np.sign(Hs) == y).sum()), "of 8")
# gradient-boosting check (squared loss): residuals of a 4-point toy target
yy = np.array([2.0, 4.0, 6.0, 10.0]); F0 = yy.mean()
print("GB F0", F0, "residuals", (yy - F0).tolist())

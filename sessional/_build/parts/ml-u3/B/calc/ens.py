# Topics 09-12: voting, bagging, AdaBoost, gradient boosting residuals, random forest arithmetic
import math
import numpy as np
from itertools import product

print("== 09 soft voting, notes' two-class example")
P = {"clf1": (0.2, 0.8), "clf2": (0.1, 0.9), "clf3": (0.8, 0.2)}
for w in (0.33, 1/3):
    c0 = sum(w * p[0] for p in P.values()); c1 = sum(w * p[1] for p in P.values())
    print(f"  equal weight {w:.4f}: class0 {c0:.4f}  class1 {c1:.4f}  sum {c0 + c1:.4f}")
print("  notes [0.6,0.4] with clf1 and a second classifier [0.6,0.4] (not listed in notes):",
      round(0.6 * 0.2 + 0.4 * 0.6, 4), round(0.6 * 0.8 + 0.4 * 0.4, 4))
print("  stated classifiers, weights 0.6 (first) and 0.4 (second), all ordered pairs:")
names = list(P)
for a, b in product(names, names):
    if a != b:
        c0 = 0.6 * P[a][0] + 0.4 * P[b][0]; c1 = 0.6 * P[a][1] + 0.4 * P[b][1]
        print(f"    {a}*0.6 + {b}*0.4 -> [{c0:.2f}, {c1:.2f}]")
print("  correct soft vote, weights 0.6 on clf1 and 0.4 on clf2 (illustration):",
      round(0.6 * 0.2 + 0.4 * 0.1, 2), round(0.6 * 0.8 + 0.4 * 0.9, 2))

print("== 09 five-classifier figure on class slides (rows sum to 100%?)")
F5 = np.array([[90, 8, 2], [10, 80, 10], [1, 85, 14], [25, 65, 10], [5, 90, 5]], dtype=float)
print("  row sums", F5.sum(axis=1).tolist())
avg = F5.mean(axis=0); print("  averages (class1,2,3) =", avg.round(2).tolist(), "sum", avg.sum().round(2), "argmax class", int(avg.argmax()) + 1)

print("== 09 hard voting, weighted majority (my illustration)")
votes = [1, 1, 0]; wts = [0.2, 0.2, 0.6]
score = {c: sum(w for v, w in zip(votes, wts) if v == c) for c in (0, 1)}
print("  equal weights mode of [1,1,0] = 1; weighted scores", score, "-> class", max(score, key=score.get))

print("== 10 bagging: out-of-bag fraction")
for n in (5, 10, 100, 1000):
    print(f"  n={n}: P(row never drawn)=(1-1/n)^n = {(1 - 1/n)**n:.4f}, distinct {1-(1-1/n)**n:.4f}")
print("  limit e^-1 =", round(math.exp(-1), 4))

print("== 10 bagging worked example: 10 rows, seeded bootstrap, 5 trees vote on one test point")
rng = np.random.default_rng(3)
idx = rng.integers(0, 10, size=10)          # draw 10 indices WITH replacement
uniq = sorted(set(idx.tolist()))
print("  bootstrap indices drawn:", idx.tolist())
print("  distinct rows used:", len(uniq), "rows left out (OOB):", sorted(set(range(10)) - set(uniq)))
tree_votes = [1, 0, 1, 1, 0]               # illustrative predictions of 5 trees for one test point
cnt = {c: tree_votes.count(c) for c in (0, 1)}
print("  tree votes", tree_votes, "counts", cnt, "majority ->", max(cnt, key=cnt.get))
print("  average of tree probabilities (regression style, same example): ", np.mean([0.9, 0.2, 0.7, 0.6, 0.3]).round(3))

print("== 11 AdaBoost round 1 and 2 on 8 one-dimensional points")
x = np.arange(1, 9)
y = np.array([1, 1, -1, 1, -1, -1, 1, -1])
def stumps(x, y, w):
    res = []
    thr = [0.5] + [i + 0.5 for i in range(1, 8)] + [8.5]
    for t in thr:
        for pol in (1, -1):
            h = np.where(pol * (x - t) > 0, 1, -1)
            err = w[h != y].sum()
            res.append((err, t, pol, h))
    return res
w = np.full(8, 1 / 8)
cands = stumps(x, y, w)
best = min(cands, key=lambda c: c[0])
ties = [c for c in cands if abs(c[0] - best[0]) < 1e-12]
print("  best stump err", round(best[0], 4), "threshold", best[1], "polarity", best[2], "ties", len(ties))
eps = best[0]; h = best[3]
alpha = 0.5 * math.log((1 - eps) / eps)
print("  eps", eps, " alpha", round(alpha, 4), " exp(-alpha)", round(math.exp(-alpha), 5), " exp(alpha)", round(math.exp(alpha), 5))
wu = w * np.exp(-alpha * y * h)
Z = wu.sum()
w1 = wu / Z
print("  Z", round(Z, 4), " 2sqrt(eps(1-eps))", round(2 * math.sqrt(eps * (1 - eps)), 4))
print("  h1 =", h.tolist())
print("  correct?", (h == y).astype(int).tolist())
print("  unnormalised", np.round(wu, 4).tolist())
print("  normalised w2", np.round(w1, 4).tolist(), "sum", round(w1.sum(), 6))
print("  as fractions:", [str(v) for v in np.round(w1 * 12, 6).tolist()], "(x 1/12)")
c2 = stumps(x, y, w1)
best2 = min(c2, key=lambda c: c[0])
ties2 = [c for c in c2 if abs(c[0] - best2[0]) < 1e-12]
eps2 = best2[0]; alpha2 = 0.5 * math.log((1 - eps2) / eps2)
print("  round 2 best err", round(eps2, 4), "threshold", best2[1], "polarity", best2[2], "ties", len(ties2), "alpha2", round(alpha2, 4))
H_sign = np.sign(alpha * h + alpha2 * best2[3])
print("  H after 2 rounds sign:", H_sign.astype(int).tolist(), " correct:", int((H_sign == y).sum()), "of 8")
print("  alpha1 h1 + alpha2 h2 values:", np.round(alpha * h + alpha2 * best2[3], 4).tolist())

print("== 11 gradient boosting, squared loss, residuals")
yy = np.array([2.0, 4.0, 6.0, 10.0])
F0 = yy.mean(); res = yy - F0
print("  F0 =", F0, " residuals", res.tolist(), " sum", res.sum())

print("== 12 random forest: features tried per split")
for d, task in [(13, "classification"), (13, "regression"), (4, "classification (iris)")]:
    m_sqrt = math.sqrt(d)
    print(f"  d={d} {task}: sqrt(d)={m_sqrt:.3f} -> {int(m_sqrt)};  d/3={d/3:.3f} -> {int(d/3)}")
print("  iris bagging max_features=3 of 4 =", 3/4, "; RF default sqrt(4) =", int(math.sqrt(4)))
print("  iris test size 0.3*150 =", 0.3 * 150, "; 43/45 =", round(43/45, 10))

# find an 8-point 1-D dataset whose best round-1 stump is UNIQUE with eps = 0.25 (no ties)
import numpy as np, itertools
x = np.arange(1, 9)
def stumps(y, w):
    res = []
    for t in [i + 0.5 for i in range(0, 8)]:
        for pol in (1, -1):
            h = np.where(pol * (x - t) > 0, 1, -1)
            res.append((round(w[h != y].sum(), 6), t, pol, h))
    return res
w = np.full(8, 1 / 8)
found = []
for ys in itertools.product([1, -1], repeat=8):
    y = np.array(ys)
    if len(set(ys)) < 2 or ys[0] != 1:   # keep first label +1 to halve the search
        continue
    c = stumps(y, w)
    best = min(c, key=lambda z: z[0])
    ties = [z for z in c if abs(z[0] - best[0]) < 1e-9]
    if abs(best[0] - 0.25) < 1e-9 and len(ties) == 1 and 3 <= np.sum(y == 1) <= 5:
        found.append(ys)
print(len(found))
for ys in found[:15]:
    print(ys)

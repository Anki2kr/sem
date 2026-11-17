"""K-means numericals for ml-u3-A (02-kmeans). Every number in the notes' example is recomputed here."""
import itertools
import numpy as np

np.set_printoptions(precision=4, suppress=True)

X = np.array([[1, 1], [2, 1], [2, 3], [3, 2], [4, 3], [5, 5]], dtype=float)  # class-notes data (x1, x2)
NAMES = ["x1", "x2", "x3", "x4", "x5", "x6"]


def pts(a):
    return ", ".join(f"({int(p[0])},{int(p[1])})" for p in a)


def table(centres, label):
    print(f"\n-- distances from {label}: " + "; ".join(f"v{j+1}=({c[0]:.2f},{c[1]:.2f})" for j, c in enumerate(centres)))
    d = np.array([[np.linalg.norm(x - c) for c in centres] for x in X])
    assign = d.argmin(axis=1)
    for i in range(len(X)):
        row = "  ".join(f"{v:.3f}" for v in d[i])
        print(f"{NAMES[i]} {tuple(int(t) for t in X[i])}: {row} -> v{assign[i]+1}")
    return assign


def update(assign, k):
    cs = []
    for j in range(k):
        members = X[assign == j]
        cs.append(members.mean(axis=0))
        print(f"  cluster {j+1}: members {pts(members)} count {len(members)} mean "
              f"= ({members[:,0].sum()}/{len(members)}, {members[:,1].sum()}/{len(members)}) = "
              f"({members[:,0].mean():.4f}, {members[:,1].mean():.4f})")
    return np.array(cs)


def wcss(assign, centres):
    return float(sum(np.sum((X[assign == j] - centres[j]) ** 2) for j in range(len(centres))))


def lloyd(init):
    c = np.array(init, dtype=float)
    while True:
        d = np.array([[np.linalg.norm(x - cc) for cc in c] for x in X])
        a = d.argmin(axis=1)
        newc = np.array([X[a == j].mean(axis=0) for j in range(len(c))])
        if np.allclose(newc, c):
            return a, c
        c = newc


print("=== Worked example: class notes, k=2, initial centres (2,1) and (2,3) ===")
c0 = np.array([[2.0, 1.0], [2.0, 3.0]])
a1 = table(c0, "initial centres")
print("assignment pass 1 (x4 is a tie 1.414 vs 1.414; notes put it in v1):")
c1 = update(a1, 2)
print("new centres after pass 1:", c1)

a2 = table(c1, "pass-1 centres")
c2 = update(a2, 2)
print("new centres after pass 2:", c2)

a3 = table(c2, "pass-2 centres")
c3 = update(a3, 2)
print("pass 3 same clusters as pass 2:", np.array_equal(a2, a3), " centres stable:", np.allclose(c2, c3))

print("\nFinal WCSS (k=2):")
cl1 = X[a3 == 0]
cl2 = X[a3 == 1]
for name, cl, cc in (("C1", cl1, c2[0]), ("C2", cl2, c2[1])):
    s = np.sum((cl - cc) ** 2)
    print(f"  {name}: sum of squared distances = {s:.4f}  per point: {np.sum((cl-cc)**2, axis=1)}")
print("  total WCSS =", round(wcss(a3, c2), 4))

print("\n=== Elbow: best WCSS over every choice of k data points as initial centres (k=1..4) ===")
for k in range(1, 5):
    best = None
    for combo in itertools.combinations(range(len(X)), k):
        a, c = lloyd(X[list(combo)])
        w = wcss(a, c)
        if best is None or w < best[0] - 1e-12:
            best = (w, a, c, combo)
    w, a, c, combo = best
    print(f"k={k}: WCSS={w:.4f}  centres=" + " ".join(f"({p[0]:.3f},{p[1]:.3f})" for p in c)
          + f"  sizes={[int((a==j).sum()) for j in range(k)]}")

print("\n=== Class important question 9 (ml-unit-3 notes p.23): 1-D data, m1=2, m2=4 ===")
x = np.array([2, 4, 10, 12, 3, 20, 30, 11, 25], dtype=float)
m = np.array([2.0, 4.0])
for it in range(1, 10):
    d = np.abs(x[:, None] - m[None, :])
    a = d.argmin(axis=1)
    print(f"iter {it}: centres ({m[0]:.4f}, {m[1]:.4f})")
    for xi, di, ai in zip(x, d, a):
        print(f"   x={xi:g}: d1={di[0]:.4f} d2={di[1]:.4f} -> C{ai+1}")
    newm = np.array([x[a == j].mean() for j in range(2)])
    print(f"  C1={x[a==0].tolist()} C2={x[a==1].tolist()}  new means ({newm[0]:.4f}, {newm[1]:.4f})")
    if np.allclose(newm, m):
        print("  converged")
        break
    m = newm
print("WCSS final:", round(sum(np.sum((x[a == j] - m[j]) ** 2) for j in range(2)), 4))

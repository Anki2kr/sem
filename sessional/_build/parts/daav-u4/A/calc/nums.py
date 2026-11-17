import math
from itertools import combinations
import numpy as np

print("=== 03 regression: x=1..5, y=2,4,5,4,5 ===")
x = np.array([1,2,3,4,5.]); y = np.array([2,4,5,4,5.])
xb, yb = x.mean(), y.mean()
b1 = ((x-xb)*(y-yb)).sum()/((x-xb)**2).sum()
b0 = yb - b1*xb
yh = b0 + b1*x
res = y - yh
sse = (res**2).sum(); sst = ((y-yb)**2).sum(); r2 = 1 - sse/sst
rmse = math.sqrt(((y-yh)**2).mean())
n, p = len(x), 1
adj = 1 - (1-r2)*(n-1)/(n-p-1)
print("xbar", xb, "ybar", yb, "Sxy", ((x-xb)*(y-yb)).sum(), "Sxx", ((x-xb)**2).sum())
print("b1", b1, "b0", b0)
print("yhat", yh.round(4), "res", res.round(4))
print("SSE", sse, "SST", sst, "R2", r2, "RMSE", rmse, "adjR2", adj)
print("pred x=6:", b0+b1*6)

print("\n=== 02 decision tree entropy / IG (shampoo, raining, go) ===")
def H(pos, tot):
    if pos in (0, tot): return 0.0
    p = pos/tot; q = 1-p
    return -(p*math.log2(p)+q*math.log2(q))
rows = [  # shampoo, raining, go
 ("Yes","Yes","No"),("Yes","No","Yes"),("No","Yes","No"),("No","No","No"),
 ("Yes","No","Yes"),("Yes","Yes","No"),("No","No","No"),("Yes","No","Yes")]
def stats(sub):
    return len(sub), sum(1 for r in sub if r[2]=="Yes")
N, P = stats(rows)
H0 = H(P, N)
print("S: n", N, "go yes", P, "H(S)", round(H0,4))
for k, name in ((0,"Shampoo"),(1,"Raining")):
    ig = H0
    for v in ("Yes","No"):
        sub = [r for r in rows if r[k]==v]
        n_, p_ = stats(sub)
        hv = H(p_, n_)
        print(f"  {name}={v}: n={n_} go={p_} H={round(hv,4)}")
        ig -= n_/N*hv
    print(f"  IG({name}) = {round(ig,4)}")

print("\n=== 02 confusion matrix (illustrative counts, 100 test records) ===")
TP, FN, FP, TN = 40, 10, 5, 45
tot = TP+FN+FP+TN
acc = (TP+TN)/tot; prec = TP/(TP+FP); rec = TP/(TP+FN); f1 = 2*prec*rec/(prec+rec)
print("total", tot, "acc", acc, "prec", round(prec,4), "recall", rec, "F1", round(f1,4), "error", 1-acc)

print("\n=== 04 k-means past paper (R1..R7), centres (1,1),(5,7), 2 iterations ===")
pts = {"R1":(1,1),"R2":(1.5,2),"R3":(3,4),"R4":(5,7),"R5":(3.5,5),"R6":(4.5,5),"R7":(3.5,4.5)}
names = list(pts); X = np.array([pts[k] for k in names], float)
C = np.array([[1.0,1.0],[5.0,7.0]])
for it in range(1, 6):
    D = np.sqrt(((X[:,None,:]-C[None,:,:])**2).sum(-1))
    lab = D.argmin(1)
    print(f"iter {it}: centres {C.tolist()}")
    for i,k in enumerate(names):
        print(f"   {k} {X[i].tolist()} d1={D[i,0]:.4f} d2={D[i,1]:.4f} -> c{lab[i]+1}")
    newC = np.array([X[lab==j].mean(0) for j in range(2)])
    print("   members c1:", [names[i] for i in range(7) if lab[i]==0], " c2:", [names[i] for i in range(7) if lab[i]==1])
    print("   new centres:", newC.round(4).tolist())
    if np.allclose(newC, C):
        print("   converged"); break
    C = newC
wcss = sum(((X[lab==j]-C[j])**2).sum() for j in range(2))
print("WCSS at final:", round(wcss,4))

print("\n=== 05 apriori Q4(a): min sup 50% (2 of 4), min conf 50% ===")
T = {"T100":set("ACD"),"T200":set("BCE"),"T300":set("ABCE"),"T400":set("BE")}
items = sorted(set().union(*T.values()))
def cnt(s): return sum(1 for t in T.values() if set(s) <= t)
freq = {}
for k in range(1,5):
    for c in combinations(items,k):
        c_ = cnt(c)
        if c_ >= 2: freq[''.join(c)] = c_
        print(f"  {''.join(c)}: count {c_} support {c_/4:.2f}" + ("  FREQ" if c_>=2 else ""))
print("frequent:", freq)
rules = []
for f, cf in freq.items():
    if len(f) < 2: continue
    fs = set(f)
    for k in range(1, len(f)):
        for a in combinations(sorted(fs), k):
            a = set(a); b = fs - a
            conf = cf / cnt(a)
            if conf >= 0.5:
                rules.append((''.join(sorted(a)), ''.join(sorted(b)), cf/4, conf, cf/4/(cnt(b)/4)))
for r in rules:
    print(f"  {r[0]} -> {r[1]}  sup {r[2]:.2f} conf {r[3]:.4f} lift {r[4]:.4f}")
print("rules count", len(rules))

print("\n=== 05 notes market basket (5 transactions) ===")
M = {1:{"Bread","Milk"},2:{"Bread","Diapers","Beer","Eggs"},3:{"Milk","Diapers","Beer","Cola"},4:{"Bread","Milk","Diapers","Beer"},5:{"Bread","Milk","Diapers","Cola"}}
N5 = len(M)
def c5(s): return sum(1 for t in M.values() if set(s) <= t)
for a,b in (("Bread","Milk"),("Milk","Bread"),("Milk","Diapers"),("Diapers","Milk"),("Diapers","Beer")):
    sup_ab = c5({a,b})/N5; sa = c5({a})/N5; sb = c5({b})/N5
    print(f"{a}->{b}: sup(AB)={c5({a,b})}/5={sup_ab:.2f} sup(A)={sa:.2f} sup(B)={sb:.2f} conf={sup_ab/sa:.4f} lift={sup_ab/(sa*sb):.4f}")
print("count Bread", c5({"Bread"}), "Milk", c5({"Milk"}), "Diapers", c5({"Diapers"}), "Beer", c5({"Beer"}))

print("\n=== 06 PageRank 3-node, d=0.85, simple form, Jacobi, init 1 ===")
# A->B, A->C, B->C, C->A
out = {"A":["B","C"],"B":["C"],"C":["A"]}
inn = {"A":["C"],"B":["A"],"C":["A","B"]}
d = 0.85
PR = {k:1.0 for k in out}
for it in range(1,3):
    new = {}
    for v in out:
        new[v] = (1-d) + d*sum(PR[u]/len(out[u]) for u in inn[v])
        terms = [(u, PR[u], len(out[u])) for u in inn[v]]
        print(f"iter {it} {v}: 0.15 + 0.85 * (" + " + ".join(f"{PR_:.4f}/{c}" for u,PR_,c in terms) + f") = {new[v]:.5f}")
    PR = new
    print(f"after iter {it}:", {k:round(v,5) for k,v in PR.items()}, "sum", round(sum(PR.values()),5))

import math
from collections import Counter
# 9-day decision-tree / naive Bayes table (matches the notes' tree)
rows = [("Yes","Yes","No"),("Yes","No","Yes"),("No","Yes","No"),("No","No","No"),("Yes","No","Yes"),
        ("Yes","Yes","No"),("No","No","No"),("Yes","No","Yes"),("No","No","No")]
def H(pos, tot):
    if pos in (0, tot): return 0.0
    p = pos/tot; q = 1-p
    return -(p*math.log2(p)+q*math.log2(q))
N = len(rows); P = sum(r[2]=="Yes" for r in rows)
H0 = H(P,N)
print("N",N,"Go yes",P,"no",N-P,"H(S)",round(H0,4), "exact", H0)
for k,name in ((0,"Shampoo"),(1,"Raining")):
    tot = 0
    for v in ("Yes","No"):
        sub=[r for r in rows if r[k]==v]; n=len(sub); p=sum(r[2]=="Yes" for r in sub)
        hv=H(p,n); tot += n/N*hv
        print(f"  {name}={v}: n={n} yes={p} no={n-p} H={hv:.4f} weighted={n/N*hv:.4f}")
    print(f"  IG({name}) = {H0:.4f} - {tot:.4f} = {H0-tot:.4f}")
# naive Bayes for new day: Shampoo=Yes, Raining=No
cls = Counter(r[2] for r in rows)
q = ("Yes","No")
for c in ("Yes","No"):
    sub=[r for r in rows if r[2]==c]
    pc = cls[c]/N
    p1 = sum(r[0]==q[0] for r in sub)/len(sub)
    p2 = sum(r[1]==q[1] for r in sub)/len(sub)
    print(f"class {c}: P(c)={cls[c]}/{N}={pc:.4f}  P(Shampoo=Yes|c)={sum(r[0]==q[0] for r in sub)}/{len(sub)}={p1:.4f}  P(Raining=No|c)={sum(r[1]==q[1] for r in sub)}/{len(sub)}={p2:.4f}  score={pc*p1*p2:.6f}")
    globals()["s_"+c] = pc*p1*p2
tot = s_Yes + s_No
print("P(Yes|x)=", round(s_Yes/tot,4), "P(No|x)=", round(s_No/tot,4), "sum scores", round(tot,6))
# regression scatter coordinates
x=[1,2,3,4,5]; y=[2,4,5,4,5]
def X(v): return 60 + v*70
def Y(v): return 260 - v*(220/6)
print("points", [(round(X(a),1), round(Y(b),1)) for a,b in zip(x,y)])
print("fit ends", (round(X(0),1), round(Y(2.2),1)), (round(X(6),1), round(Y(5.8),1)))
# k-means scatter coords (x 0..6 -> 60..480, y 0..8 -> 300..40)
def KX(v): return 60 + v*70
def KY(v): return 300 - v*(260/8)
pts = {"R1":(1,1),"R2":(1.5,2),"R3":(3,4),"R4":(5,7),"R5":(3.5,5),"R6":(4.5,5),"R7":(3.5,4.5)}
for k,(a,b) in pts.items(): print(k, round(KX(a),2), round(KY(b),2))
for k,(a,b) in {"C1":(1.25,1.5),"C2":(3.9,5.1),"init1":(1,1),"init2":(5,7)}.items(): print(k, round(KX(a),2), round(KY(b),2))

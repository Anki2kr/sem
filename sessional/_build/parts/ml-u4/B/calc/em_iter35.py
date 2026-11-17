import math
x=[1,2,3,8,9,10]; s=2.0; mu=[4.0,6.0]
def E(xi,mu):
    w=[math.exp(-((xi-m)**2)/(2*s*s)) for m in mu]; t=sum(w); return w[0]/t, w[1]/t
for it in range(1,6):
    rows=[E(xi,mu) for xi in x]
    S1=sum(r[0] for r in rows); S2=sum(r[1] for r in rows)
    Sx1=sum(r[0]*xi for r,xi in zip(rows,x)); Sx2=sum(r[1]*xi for r,xi in zip(rows,x))
    mu=[Sx1/S1, Sx2/S2]
    print(f"iter {it}: mu1={mu[0]:.4f} mu2={mu[1]:.4f}  (sumE1={S1:.4f} sumE2={S2:.4f})")
# cancer unrounded
print("0.00784/0.0376 =", round(0.00784/0.0376,4), " 0.0078/0.0376 =", round(0.0078/0.0376,4), " 0.98*0.008=", round(0.98*0.008,6), " 0.03*0.992=", round(0.03*0.992,6), " sum=", round(0.98*0.008+0.03*0.992,6))

import math
x=[1,2,3,8,9,10]; s=2.0; mu=[4.0,6.0]
print("2*sigma^2 =", 2*s*s, " 2*sigma =", 2*s)
for xi in [1]:
    a=math.exp(-((xi-mu[0])**2)/(2*s*s)); b=math.exp(-((xi-mu[1])**2)/(2*s*s))
    print("x=1: (x-mu1)^2=",(xi-mu[0])**2," e^-(9/8)=%.4f" % a, " (x-mu2)^2=",(xi-mu[1])**2," e^-(25/8)=%.4f" % b, " E1=%.4f" % (a/(a+b)))
def E(xi,mu):
    w=[math.exp(-((xi-m)**2)/(2*s*s)) for m in mu]
    t=sum(w); return w[0]/t, w[1]/t
mu_c=mu[:]
for it in (1,2):
    rows=[E(xi,mu_c) for xi in x]
    S1=sum(r[0] for r in rows); S2=sum(r[1] for r in rows)
    Sx1=sum(r[0]*xi for r,xi in zip(rows,x)); Sx2=sum(r[1]*xi for r,xi in zip(rows,x))
    print(f"-- iter {it}: mu_in=({mu_c[0]:.4f},{mu_c[1]:.4f})")
    for xi,r in zip(x,rows): print(f"   x={xi}: E1={r[0]:.4f} E2={r[1]:.4f}")
    print(f"   sum E1={S1:.4f} sum E2={S2:.4f}  sum E1*x={Sx1:.4f} sum E2*x={Sx2:.4f}")
    mu_c=[Sx1/S1, Sx2/S2]
    print(f"   mu1 = {Sx1:.4f}/{S1:.4f} = {mu_c[0]:.4f} ; mu2 = {Sx2:.4f}/{S2:.4f} = {mu_c[1]:.4f}")
# iter 3 for convergence remark
rows=[E(xi,mu_c) for xi in x]
S1=sum(r[0] for r in rows); S2=sum(r[1] for r in rows)
print("iter3 mu:", round(sum(r[0]*xi for r,xi in zip(rows,x))/S1,4), round(sum(r[1]*xi for r,xi in zip(rows,x))/S2,4))
# log-likelihood not needed; check that means stay between clusters
print("mean of all x =", sum(x)/len(x))

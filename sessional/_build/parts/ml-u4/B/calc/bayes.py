from fractions import Fraction as F
import numpy as np

print("== PlayTennis (Mitchell 14 rows) ==")
rows = """D1 Sunny Hot High Weak No
D2 Sunny Hot High Strong No
D3 Overcast Hot High Weak Yes
D4 Rain Mild High Weak Yes
D5 Rain Cool Normal Weak Yes
D6 Rain Cool Normal Strong No
D7 Overcast Cool Normal Strong Yes
D8 Sunny Mild High Weak No
D9 Sunny Cool Normal Weak Yes
D10 Rain Mild Normal Weak Yes
D11 Sunny Mild Normal Strong Yes
D12 Overcast Mild High Strong Yes
D13 Overcast Hot Normal Weak Yes
D14 Rain Mild High Strong No"""
data = [r.split()[1:] for r in rows.splitlines()]
attrs = ["Outlook","Temp","Humidity","Wind"]
query = {"Outlook":"Sunny","Temp":"Cool","Humidity":"High","Wind":"Strong"}
n = len(data)
cls = {"Yes":[r for r in data if r[4]=="Yes"], "No":[r for r in data if r[4]=="No"]}
print("n =", n, "counts yes/no =", len(cls["Yes"]), len(cls["No"]))
for c in ["Yes","No"]:
    print("P(PlayTennis=%s) = %d/%d = %s" % (c, len(cls[c]), n, F(len(cls[c]),n)), "=%.4f" % (len(cls[c])/n))
scores = {}
for c in ["Yes","No"]:
    prior = F(len(cls[c]), n)
    p = prior
    terms = []
    for i,a in enumerate(attrs):
        cnt = sum(1 for r in cls[c] if r[i]==query[a])
        terms.append((a, query[a], cnt, len(cls[c]), F(cnt,len(cls[c]))))
        p *= F(cnt, len(cls[c]))
    scores[c] = p
    print("class", c, "prior", prior)
    for t in terms: print("   P(%s=%s|%s) = %d/%d = %s = %.4f" % (t[0],t[1],c,t[2],t[3],t[4],float(t[4])))
    print("   product (exact) =", p, " = %.6f" % float(p))
tot = scores["Yes"]+scores["No"]
for c in ["Yes","No"]:
    print("normalised P(%s|x) = %.4f" % (c, float(scores[c]/tot)))
print("per-class float: Yes %.4f No %.4f" % (float(scores['Yes']), float(scores['No'])))
# notes' 4-dp products
print("notes-style: yes = %.4f  no = %.4f" % (9/14*2/9*3/9*3/9*3/9, 5/14*3/5*1/5*4/5*3/5))
print("norm no = %.4f" % ((5/14*3/5*1/5*4/5*3/5)/((5/14*3/5*1/5*4/5*3/5)+(9/14*2/9*3/9*3/9*3/9))))

print("\n== m-estimate ==")
nc, n_, m, p_ = 0, 5, 2, F(1,2)
print("unsmoothed nc/n = 0/5 = 0 ; m-estimate (nc+m p)/(n+m) = (0+2*1/2)/(5+2) =", (nc+m*float(p_))/(n_+m), "=", F(nc,1)+m*p_, "/", n_+m)
nc2 = 3
print("example nc=3: plain 3/5 = %.4f ; m-est (3+1)/(5+2) = %.4f" % (3/5, (3+1)/7))

print("\n== Mitchell cancer ==")
pc, pp_c, pp_nc = 0.008, 0.98, 0.03
a = pp_c*pc; b = pp_nc*(1-pc)
print("P(+|cancer)P(cancer) = %.4f ; P(+|notcancer)P(notcancer) = %.4f" % (a, b))
print("P(+) = %.4f ; P(cancer|+) = %.4f ; P(notcancer|+) = %.4f" % (a+b, a/(a+b), b/(a+b)))

print("\n== Mitchell Bayes optimal ==")
post = {"h1":0.4,"h2":0.3,"h3":0.3}; votes={"h1":"+","h2":"-","h3":"-"}
tot={"+":0,"-":0}
for h in post: tot[votes[h]] += post[h]
print("sum for +:", tot["+"], " sum for -:", round(tot["-"],4), " -> class", max(tot,key=tot.get))

print("\n== Joint from BBN (assumed priors) ==")
pS, pB = 0.2, 0.5
pC = {(True,True):0.4,(True,False):0.1,(False,True):0.8,(False,False):0.2}
j = pS*pB*pC[(True,True)]
print("P(S=T,B=T,C=T) = %.2f*%.2f*%.2f = %.4f" % (pS,pB,pC[(True,True)],j))
pCT = sum(( (pS if s else 1-pS)*(pB if b else 1-pB)*pC[(s,b)]) for s in [True,False] for b in [True,False])
print("P(C=T) marginal = %.4f" % pCT)
print("P(C=F | S=T, B=T) = %.1f" % (1-pC[(True,True)]))

print("\n== Coin Beta ==")
a0,b0=2,2; h,t=7,3
a1,b1=a0+h,b0+t
print("posterior Beta(%d,%d)" % (a1,b1))
print("posterior mean = %d/%d = %.4f" % (a1,a1+b1,a1/(a1+b1)))
print("MAP mode = (a-1)/(a+b-2) = %d/%d = %.4f" % (a1-1,a1+b1-2,(a1-1)/(a1+b1-2)))
print("MLE = 7/10 = %.4f" % (h/10))
print("prior mean = %.4f" % (a0/(a0+b0)))
print("\n== Disease Bayes ==")
print("%.4f" % (0.9*0.1/0.18))

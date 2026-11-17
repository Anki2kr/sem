import math
def B(a,b): return math.gamma(a)*math.gamma(b)/math.gamma(a+b)
def pdf(x,a,b): return x**(a-1)*(1-x)**(b-1)/B(a,b)
print("Beta(2,2) max", max(pdf(i/200,2,2) for i in range(1,200)))
print("Beta(9,5) max", max(pdf(i/200,9,5) for i in range(1,200)))
print("Beta(9,5) at 0.6667 =", round(pdf(2/3,9,5),4))
print("Beta(2,2) at 0.5 =", round(pdf(0.5,2,2),4))
for x in [0.0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0]:
    print(x, round(pdf(x,2,2),4) if 0<x<1 else 0, round(pdf(x,9,5),4) if 0<x<1 else 0)

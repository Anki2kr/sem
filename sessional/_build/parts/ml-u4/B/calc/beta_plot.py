import math
def B(a,b): return math.gamma(a)*math.gamma(b)/math.gamma(a+b)
def pdf(x,a,b): return x**(a-1)*(1-x)**(b-1)/B(a,b)
# plot frame: x in [0,1] -> px = 40 + 400*x ; y = 230 - 60*pdf  (pdf max ~3.1 -> y ~ 44)
def pts(a,b):
    out=[]
    for i in range(0,101,5):
        x=i/100
        y = 0.0 if x in (0,1) else pdf(x,a,b)
        out.append(f"{40+400*x:.1f},{230-60*y:.1f}")
    return " ".join(out)
print("PRIOR:", pts(2,2))
print("POST:", pts(9,5))
print("post mode x:", 8/12, " post mean:", 9/14, " mle:", 0.7)
print("pdf at mode:", round(pdf(8/12,9,5),4), " prior pdf at 0.5:", round(pdf(0.5,2,2),4))

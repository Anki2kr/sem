# m-estimate case for PlayTennis: query Outlook=Overcast, Temp=Cool, Humidity=High, Wind=Strong
rows = """Sunny Hot High Weak No
Sunny Hot High Strong No
Overcast Hot High Weak Yes
Rain Mild High Weak Yes
Rain Cool Normal Weak Yes
Rain Cool Normal Strong No
Overcast Cool Normal Strong Yes
Sunny Mild High Weak No
Sunny Cool Normal Weak Yes
Rain Mild Normal Weak Yes
Sunny Mild Normal Strong Yes
Overcast Mild High Strong Yes
Overcast Hot Normal Weak Yes
Rain Mild High Strong No"""
data = [r.split() for r in rows.splitlines()]
names = ["Outlook","Temp","Humidity","Wind"]
values = {0:["Sunny","Overcast","Rain"],1:["Hot","Mild","Cool"],2:["High","Normal"],3:["Weak","Strong"]}
query = ["Overcast","Cool","High","Strong"]
m = 2.0
cls = {c:[r for r in data if r[4]==c] for c in ["Yes","No"]}
n = len(data)
print("class sizes", {c:len(v) for c,v in cls.items()})
for c in ["Yes","No"]:
    print("== class", c, "prior", len(cls[c]), "/", n, "=", round(len(cls[c])/n,4))
    plain = len(cls[c])/n
    smooth = len(cls[c])/n
    for i,a in enumerate(names):
        cnt = sum(1 for r in cls[c] if r[i]==query[i])
        k = len(values[i]); p = 1.0/k
        mest = (cnt + m*p)/(len(cls[c]) + m)
        plain *= cnt/len(cls[c])
        smooth *= mest
        print("  %s=%s: count %d/%d = %.4f ; m-est (%d + 2*(1/%d))/(%d+2) = %.4f" % (a, query[i], cnt, len(cls[c]), cnt/len(cls[c]), cnt, k, len(cls[c]), mest))
    print("  plain product = %.6f ; m-estimate product = %.6f" % (plain, smooth))
    if c=="Yes": ys = smooth; yp=plain
    else: ns = smooth; np_=plain
print("m-est normalised Yes = %.4f  No = %.4f" % (ys/(ys+ns), ns/(ys+ns)))
print("plain No score 0 -> decision uses m-est")

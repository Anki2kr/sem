from itertools import combinations
M = {1:{"Bread","Milk"},2:{"Bread","Diapers","Beer","Eggs"},3:{"Milk","Diapers","Beer","Cola"},4:{"Bread","Milk","Diapers","Beer"},5:{"Bread","Milk","Diapers","Cola"}}
items = sorted(set().union(*M.values()))
def c(s): return sum(1 for t in M.values() if set(s)<=t)
for k in (1,2,3):
    for s in combinations(items,k):
        if c(s)>=3: print(k, s, c(s))
print("Diapers Beer", c({"Diapers","Beer"}), "Bread Diapers", c({"Bread","Diapers"}))
T = {"T100":set("ACD"),"T200":set("BCE"),"T300":set("ABCE"),"T400":set("BE")}
def d(s): return sum(1 for t in T.values() if set(s)<=t)
for X,Y in [("A","C"),("C","A"),("B","C"),("C","B"),("B","E"),("E","B"),("C","E"),("E","C"),("BC","E"),("BE","C"),("CE","B"),("B","CE"),("C","BE"),("E","BC")]:
    print(X,"->",Y, "sup", d(X+Y)/4, "conf", round(d(X+Y)/d(X),4))

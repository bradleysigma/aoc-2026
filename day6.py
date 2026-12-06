from numpy.linalg import solve
from collections import defaultdict

c = defaultdict(set)
for i,*j in map(lambda t: map(int, t.replace("-",",").split(",")), open("input6.txt")):
    c[i] |= set(j)
    for k in j: c[k].add(i)

v = set(filter(lambda t: len(c[t]) == 2, c))
x, y = v, set(c) - v
while len(y) > 1:
    y -= (x:=set.union(*[c[j] for j in x]))

d = {(t:=min(v)): 0+0j, min(c[t]): 1+0j, max(c[t]): 0+1j}
q = set(c) - {t} - (p:=set(c[t]))
while q:
    for i in (r:=set.union(*[c[j] for j in p]) & q):
        if len(n:=c[i] & p) == 1:
            d[i] = d[min(n)] + d[min(n)]/abs(d[min(n)])
        else:
            d[i] = (d[min(n)] + d[max(n)] + 1+1j)/2
    q -= (p:=r)
a = solve([[d[i].real, d[i].imag, 1] for i in [1,2,3]], [[47,30],[29,59],[56,35]])

print(min(y), ",".join(str(round(t)) for t in [d[2026].real, d[2026].imag, 1] @ a))

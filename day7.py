from aoc import strlist
from sympy.solvers import solve
from sympy import Symbol as s
for i in map(str.split, strlist(7) + (e:=[])):
    if i[2] == "at":
        e.append(s(i[0]) - complex(*map(int, i[-1].split(","))))
    elif i[2] == "between":
        e.append(s(i[0]) - (s(i[-3]) + s(i[-1]))/2)
    else:
        e.append(s(i[0]) - s(i[-1]) - complex(*map(int, i[2].split(","))))
print(*[",".join(map(str, map(round, n.as_real_imag()))) for n in (lambda t: [t[s("SHOVEL")], t[s("X")]])(solve(e))])

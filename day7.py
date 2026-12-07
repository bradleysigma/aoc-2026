from aoc import strlist
from sympy.solvers import solve
from sympy import Symbol
e = []
for i in map(str.split, strlist(7)):
    if i[2] == "at":
        e.append(Symbol(i[0]) - complex(*map(int, i[-1].split(","))))
    elif i[2] == "between":
        e.append(Symbol(i[0]) - (Symbol(i[-3]) + Symbol(i[-1]))/2)
    else:
        e.append(Symbol(i[0]) - Symbol(i[-1]) - complex(*map(int, i[2].split(","))))
print(*[",".join(map(str, map(round, n.as_real_imag()))) for n in (lambda t: [t[Symbol(w)] for w in ["SHOVEL", "X"]])(solve(e))])

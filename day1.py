from aoc import intlist
from math import prod
data = (lambda x: sorted(set(x), key=x.count))(intlist(1))
print(prod(data[-3:]), prod(data[:3]))

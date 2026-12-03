from aoc import coordset

n, m, p = 0, 0, coordset(3)
q = sorted(p, key=lambda x: (x.imag, x.real))

for u, i in enumerate(q):
    for v, j in enumerate(q[:u]):
        m += j + (i - j) * 1j in p and i + (i - j) * 1j in p
        if i.imag == j.imag:
            n += sum(all([i.real == k.real, (i.real - j.real) == (i.imag - k.imag), j.real + k.imag * 1j in p]) for k in q[:v])
print(n, m//2)

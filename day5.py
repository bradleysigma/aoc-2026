z, p, q, f = {0}, {0}, set(), []
for r in map(lambda t: t.strip("[]"), open("input5.txt").read().split()):
    if r[0] == "*": f.append(lambda x, r=r: x * int(r[1:]))
    elif r[0] == "/": f.append(lambda x, r=r: x // int(r[1:]))
    elif "->" in r: f.append(lambda x, r=r: int(str(x).replace(*r.split("->"))))
    elif r == "oct": f.append(lambda x, r=r: int(f"{x:o}"))
    elif r == "bksp": f.append(lambda x, r=r: x // 10)
    else: f.append(lambda x, r=r: 10 * x + int(r))
for k in range(3): z = {i(j) for i in f for j in z}
while p: q |= (p:={i(j) for i in f for j in p if i(j) <= 9999} - q)
print(sum(z), sum(q))

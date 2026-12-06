print(*map(lambda t: sum(min(j for j in range(1, len(i)+1) if all(len(set(i[k::j]) - {"?"}) <= 1 for k in range(j))) for i in t), [x:=open("input4.txt").read().split(), ["".join(x)]]))

print(*[(sum((("roygbv".find(i) - "roygbv".find(j)) % 6) or 6 for i,j in zip(k, ["r"]+k))) for k in (lambda x: [list(x), sorted(x, key="rvbgyo".find)])(open("input2.txt").read().strip())])

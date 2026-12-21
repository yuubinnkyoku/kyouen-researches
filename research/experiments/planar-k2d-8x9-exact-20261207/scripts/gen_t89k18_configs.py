from itertools import combinations
a = 8
cols = list(range(a))
cfgs = []
counts = {}

def add(mode, tag, env):
    cfgs.append((mode, tag, env))

# 6P
n = 0
for c in combinations(cols, 6):
    if sum(c) <= 3*(a-1):
        add("6P", "_".join(map(str, c)), "SEXTS=" + ",".join(map(str, c))); n += 1
counts["6P"] = n

# 4P1S
n = 0
for q in combinations(cols, 4):
    for s in cols:
        if s in q: continue
        if sum(q) + s <= (5*(a-1))//2:
            add("4P1S", "_".join(map(str, q)) + "_" + str(s), "QUAD1S=" + ",".join(map(str, q)) + "," + str(s)); n += 1
counts["4P1S"] = n

# 2P2S
n = 0
for p in combinations(cols, 2):
    for s in combinations(cols, 2):
        if set(p) & set(s): continue
        if sum(p) + sum(s) <= 2*(a-1):
            env = "PAIR2S2=" + ",".join(map(str, p)) + "," + ",".join(map(str, s))
            add("2P2S", "_".join(map(str, p)) + "_" + "_".join(map(str, s)), env); n += 1
counts["2P2S"] = n

# 3S
n = 0
for s in combinations(cols, 3):
    if sum(s) <= (3*(a-1))//2:
        add("3S", "_".join(map(str, s)), "S3C=" + ",".join(map(str, s))); n += 1
counts["3S"] = n

# 3P1E
n = 0
for p in combinations(cols, 3):
    for e in cols:
        if e in p: continue
        if sum(p) + e <= 2*(a-1):
            add("3P1E", "_".join(map(str, p)) + "_" + str(e), "TRIP1E=" + ",".join(map(str, p)) + "," + str(e)); n += 1
counts["3P1E"] = n

# P1S1E: p,s,e all distinct, 3 role assignments per 3-subset
n = 0
for t in combinations(cols, 3):
    for (p, s, e) in [(t[0], t[1], t[2]), (t[0], t[2], t[1]), (t[1], t[0], t[2]), (t[1], t[2], t[0]), (t[2], t[0], t[1]), (t[2], t[1], t[0])]:
        if p + s + e <= (3*(a-1))//2:
            add("P1S1E", str(p) + "_" + str(s) + "_" + str(e), "PS1E=%d,%d,%d" % (p, s, e)); n += 1
counts["P1S1E"] = n

# 2E
n = 0
for e in combinations(cols, 2):
    if sum(e) <= a-1:
        add("2E", "_".join(map(str, e)), "E2C=" + ",".join(map(str, e))); n += 1
counts["2E"] = n

print(counts, "total", len(cfgs))
with open("t89k18_configs.txt", "w") as f:
    for mode, tag, env in cfgs:
        f.write("run8 %s_%s %s\n" % (mode, tag, env))
print("written t89k18_configs.txt")

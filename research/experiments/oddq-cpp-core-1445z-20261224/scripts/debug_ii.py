import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

q = 5
r = extract(q)
ncls = r['ncls']; d = r['d']; h = r['h']
pairs = r['pair_reps']; Zt = r['Zt']
pair_of = r['pair_of']; eps = r['eps']
print("d=", d, "h=", h, "pairs=", pairs, "ncls=", ncls)
print("eps:", eps)
for c in range(ncls):
    for Q in pairs:
        u = (Q - c) % (q + 1); u2 = (d - c - Q) % (q + 1)
        z = Zt[f"{c}|{Q}"]
        chiz = chi(q, z) if z not in (None, 0) else None
        if u == 0 or u2 == 0:
            print(f"c={c} Q={Q} u={u} u2={u2}: TANGENT Zt={z}")
            continue
        rhs = (pow(-1, c, q) * eps[str(u)] * eps[str(u2)]) % q
        print(f"c={c} Q={Q} u={u} u2={u2}: Zt={z} chi={chiz} formula={rhs} {'OK' if chiz == rhs else 'MISMATCH'}")

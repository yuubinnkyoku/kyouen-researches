"""Sweep: m=4 row, v=4..8 m(v)-column saturation structure, a=6..130 (625 columns).

For each (v, a): build NumL_a via constructor build_NumL_a (K8303 G6 lineage,
identical to K8353/K8354 kits), evaluate csv = [pval(TP[k], v)], compute the
finite-difference column dNum(4,v,k) for k=0..DEG, and record:
  z   = length of zero prefix minus 1 (front; K8331 universal formula cross-check:
        z_v(a) = max(-1, floor((a-1)/(v+1)) - 4))
  m   = max k with dNum > 0
  tail_w = DEG - m
  proper3 = three-phase properness (0* +* -* contiguous, no interior zeros)

Output: results.json (625 entries) + stdout summary.
Standard library only. Deterministic.
"""
import json, time

def vadd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r

def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def vscale(a, c):
    return [c * x for x in a]

def build_NumL_a(a):
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    def NL(j):
        return lin(1, 1, j)
    def TV(i):
        return lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r
    def tscale(p, c):
        return [vscale(x, c) for x in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

MAXK = 133
PASCAL = [[1]]
for n in range(1, MAXK + 1):
    PASCAL.append([1] + [PASCAL[n-1][j] + PASCAL[n-1][j+1] for j in range(n-1)] + [1])

def rows_for_a(a):
    TP = build_NumL_a(a)
    DEG = len(TP) - 1
    out = {}
    for v in [4, 5, 6, 7, 8]:
        csv = [pval(TP[k], v) for k in range(DEG + 1)]
        def Num(t):
            r = 0
            for k in range(DEG, -1, -1):
                r = r * t + csv[k]
            return r
        vals = [Num(4 + j) for j in range(DEG + 2)]
        def dNum(k):
            s = 0
            for j in range(k + 1):
                term = PASCAL[k][j] * vals[j]
                s += term if (k - j) % 2 == 0 else -term
            return s
        out[v] = [dNum(k) for k in range(DEG + 1)]
    return out, DEG

t0 = time.time()
table = {}
for a in range(6, 131):
    rows, DEG = rows_for_a(a)
    for v in [4, 5, 6, 7, 8]:
        row = rows[v]
        signs = [1 if x > 0 else (-1 if x < 0 else 0) for x in row]
        z = -1
        while z + 1 <= DEG and signs[z+1] == 0:
            z += 1
        pos = [k for k in range(DEG+1) if signs[k] > 0]
        m = max(pos) if pos else -1
        tail_w = DEG - m if m >= 0 else -1
        proper = (m > z) and all(signs[k] == 0 for k in range(z+1)) and \
                 all(signs[k] > 0 for k in range(z+1, m+1)) and \
                 all(signs[k] < 0 for k in range(m+1, DEG+1)) and \
                 all(row[k] != 0 for k in range(z+1, DEG+1))
        zf = max(-1, (a-1)//(v+1) - 4)
        table[f"{v},{a}"] = {"z": z, "m": m, "DEG": DEG, "tail_w": tail_w,
                             "proper3": proper, "z_ok": z == zf}
    if a % 25 == 0:
        print(f"a={a} done ({time.time()-t0:.1f}s)", flush=True)

with open("output/results.json", "w") as f:
    json.dump(table, f)

print("\n=== per-v summary ===")
for v in [4, 5, 6, 7, 8]:
    zok = sum(1 for a in range(6,131) if table[f"{v},{a}"]["z_ok"])
    proper = sum(1 for a in range(6,131) if table[f"{v},{a}"]["proper3"])
    sat = [a for a in range(6,131) if table[f"{v},{a}"]["tail_w"] == 0]
    a_star = min(sat) if sat else None
    sat_persist = bool(sat) and sat == list(range(a_star, 131))
    rng = range(6, a_star) if a_star else range(6, 131)
    tails = {a: table[f"{v},{a}"]["tail_w"] for a in rng}
    mvals = {a: table[f"{v},{a}"]["m"] for a in rng}
    print(f"v={v}: z_ok={zok}/125 proper3={proper}/125 a*={a_star} sat_persist={sat_persist}")
    print(f"   pre-death m(v)(a): {mvals}")
    print(f"   pre-death tail widths: {tails}")
print(f"\ntime={time.time()-t0:.1f}s")

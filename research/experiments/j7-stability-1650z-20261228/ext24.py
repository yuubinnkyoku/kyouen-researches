#!/usr/bin/env python3
"""Extend stability + fixed-point + family classification to s<=24. Fail-closed summary."""
from engine import H

def base(X): return sum(x + 1 for x in X)
ZV = 30

def line_of(C, k, Z=ZV):
    X = tuple(sorted(C + (1,)*k, reverse=True))
    b = base(X)
    return [H(b + z - 7, X, z) if b + z - 7 >= 0 else None for z in range(0, Z + 1)]

def locus(vals):
    return [z for z, v in enumerate(vals) if v == 2]

def form_ok(vals, p, sigma):
    for z, v in enumerate(vals):
        if v is None: continue
        if p is None:
            if v != sigma: return False
        else:
            if z < p and v != (1 ^ sigma): return False
            if z == p and v != 2: return False
            if z > p and v != sigma: return False
    return True

def cores(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for x in range(min(mx, rem), 1, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

def a_children(C):
    out = []
    for t in sorted(set(C)):
        if t >= 3:
            L = list(C); L.remove(t); L.append(t - 1)
            out.append(tuple(sorted(L, reverse=True)))
        else:
            L = list(C); L.remove(2)
            out.append(tuple(sorted(L, reverse=True)))
    return out

ALL = []
for s in range(2, 25):
    ALL += cores(s)
print(f"cores s<=24: {len(ALL)}", flush=True)

zt = {(): 4}
v1bad = 0
for C in ALL:
    l13 = locus(line_of(C, 13)); l14 = locus(line_of(C, 14))
    if l13 != l14 or len(l13) > 1:
        v1bad += 1; zt[C] = "BAD"; print("V1FAIL", C, l13, l14, flush=True); continue
    z = l13[0] if l13 else None
    zt[C] = z
    for k in (13, 14):
        if not form_ok(line_of(C, k), z, (sum(C) + k) % 2):
            v1bad += 1; print("V1FORM-FAIL", C, k, flush=True)
print(f"V1 stability: bad={v1bad}", flush=True)

def predict_line(C, p, sigma, Z=ZV):
    ch = a_children(C)
    line = []
    for z in range(0, Z + 1):
        S = set()
        for D in ch:
            d = zt.get(D)
            if d is None: S.add(1 ^ sigma)
            elif d == "BAD": return None
            elif z < d: S.add(sigma)
            elif z == d: S.add(2)
            else: S.add(1 ^ sigma)
        if p is None: S.add(1 ^ sigma)
        else:
            if z + 1 < p: S.add(sigma)
            elif z + 1 == p: S.add(2)
            else: S.add(1 ^ sigma)
        opts = set(S)
        if z >= 1: opts.add(1 ^ line[z - 1])
        g = 0
        while g in opts: g += 1
        line.append(g)
    return line

def check_form(line, p, sigma, Z=ZV):
    if line is None: return False
    if p is None:
        return all(line[z] == sigma for z in range(0, Z + 1))
    if len(line) <= p: return False
    for z in range(0, Z + 1):
        if z < p and line[z] != (1 ^ sigma): return False
        if z == p and line[z] != 2: return False
        if z > p and line[z] != sigma: return False
    return True

v2bad = 0; nuniq = 0; ntwo = 0; twof = []
for C in ALL:
    ez = zt[C]
    if ez == "BAD": v2bad += 1; continue
    cons = []
    for p in [None] + list(range(0, 12)):
        if all(check_form(predict_line(C, p, sg), p, sg) for sg in (0, 1)):
            cons.append(p)
    if ez not in cons: v2bad += 1; print("V2FAIL-notcons", C, ez, cons, flush=True)
    cs = [zt.get(D) for D in a_children(C)]
    cns = [c for c in cs if c is not None]
    allowed = {None}
    if cns: allowed |= {min(cns) - 1, min(cns) + 1}
    if not set(cons) <= allowed: v2bad += 1; print("V2FAIL-law", C, ez, cons, cs, flush=True)
    if len(cons) == 1: nuniq += 1
    elif len(cons) == 2: ntwo += 1; twof.append((C, ez, cons))
    else: v2bad += 1; print("V2FAIL-len", C, cons, flush=True)
print(f"V2 fixed point: bad={v2bad} unique={nuniq} twofold={ntwo}", flush=True)

v3a = v3b = 0
for C in ALL:
    if zt[C] == "BAD": continue
    cs = [zt.get(D) for D in a_children(C)]
    all_s0 = all((c is None) or (c == 0) for c in cs)
    if all_s0 and zt[C] is not None: v3a += 1
    if (not all_s0) and zt[C] is None: v3b += 1
print(f"V3 sterile criterion: dirA={v3a} dirB={v3b}", flush=True)

def allab2(C, k, z):
    X = tuple(sorted(C + (1,)*k, reverse=True))
    R = base(X) + z - 7
    if R < 1: return False
    seen = set()
    for i, x in enumerate(X):
        if x < 2 or x in seen: continue
        seen.add(x)
        Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
        if H(R - 1, Y, z) != 2: return False
    if k < 1: return False
    Y = tuple(sorted(C + (1,)*(k-1), reverse=True))
    if H(R - 1, Y, z + 1) != 2: return False
    return True

fams = set()
for C in ALL:
    ez = zt[C]
    if ez is None or ez == "BAD": continue
    cs = [zt.get(D) for D in a_children(C)]
    if any(c is None or c == "BAD" for c in cs): continue
    if len(set(cs)) == 1 and ez == cs[0] + 1:
        fams.add((C, cs[0]))
census = set()
for C in ALL:
    for z in range(0, 11):
        if allab2(C, 13, z) and allab2(C, 14, z):
            census.add((C, z))
v4 = len(fams ^ census)
print(f"V4 families={len(fams)} census={len(census)} symdiff={v4}", flush=True)
newfams = sorted([f for f in fams if sum(f[0]) > 20], key=lambda t: (sum(t[0]), t[0]))
print(f"new families s=21..24: {len(newfams)}")
for C, c in newfams: print(f"   {C} z={c}")
# patterns
print("\n(n,n) cores z*:", [(C, zt[C]) for C in ALL if len(C) == 2 and C[0] == C[1] and C[0] >= 5])
print("(n,n,n) cores z*:", [(C, zt[C]) for C in ALL if len(C) == 3 and C[0] == C[1] == C[2]])
print("family z histogram:", {z: sum(1 for _, c in fams if c == z) for z in sorted(set(c for _, c in fams))})
tot = v1bad + v2bad + v3a + v3b + v4
print(f"\nTOTAL BAD = {tot}")

# ---- diagonal family laws (observed, s<=24)
print("\ndiagonal family laws:")
for a in range(5, 13):
    f = [z for (C, z) in fams if C == (a, a)]
    print(f"  (a,a) a={a}: family z={f}")
for a in range(5, 9):
    f = [z for (C, z) in fams if C == (a, a, a)]
    print(f"  (a,a,a) a={a}: family z={f} (law a-2={a-2})")
for a in range(4, 7):
    f = [z for (C, z) in fams if C == (a,)*4]
    print(f"  (a^4) a={a}: family z={f} (law 4a-15={4*a-15})")
print("z* plateaus: (a,a):", [(a, zt.get((a,a))) for a in range(5,13)])
print("z* plateaus: (a+1,a):", [(a, zt.get((a+1,a))) for a in range(4,12)])
print("z* plateaus: (a,a,a):", [(a, zt.get((a,a,a))) for a in range(5,9)])
print("z* plateaus: (a^4):", [(a, zt.get((a,)*4)) for a in range(4,7)])

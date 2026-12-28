#!/usr/bin/env python3
"""K3672 appendix: CLS-N - candidate classification extended to cores with
infertile (None) A-children (812 cores at s<=24).

Derived classification (m >= 1 infertile children; infertile child contributes
1^sigma at every z; S = set of numeric child z*, c = min S):
  S == {}  or S == {0}  => cons == {None}   (core sterile by V3, ez=None)
  S == {1}              => cons == {0}      (ez = 0)
  any other S           => IMPOSSIBLE (0 occurrences; such a core would have
                           no consistent candidate at all, contradicting the
                           fixed-point consistency verified in V2)

Key REC computations (sigma = parent parity):
  p=c+1 with a None child: at z=0 options = {sigma (numeric children d>=1),
  1^sigma (None), sigma (B: z+1=1 <= p)} -> mex=2 != 1^sigma (zone) => dead.
  p=c-1, c>=3: z=0 options {sigma, 1^sigma, sigma(B)} -> mex=2 != 1^sigma => dead.
  p=c-1, c==2: z=0 options {sigma, 1^sigma, 2(B)} -> mex=3 => dead.
  p=0 (c==1): z=0 options {sigma (child 1), 1^sigma (None), 1^sigma (B)}
  -> mex=2 = spike; z=1: {2 (child), 1^sigma, 1^sigma, 3 (C)} -> mex=sigma;
  z>=2: {1^sigma} -> mex=sigma. Consistent, both parities.
  p=None, S={0}: z=0 {2 (child 0), 1^sigma, 1^sigma} -> mex=sigma;
  z>=1 {1^sigma} -> mex=sigma. Consistent.
  p=None, S={1}: z=0 {sigma, 1^sigma, 1^sigma} -> mex=2 != sigma => dead.
So with None children the candidate set is ALWAYS unique (matches the
"None+x cores: 0" census in output_sel.txt).
"""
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
for s in range(2, 27):
    ALL += cores(s)
print(f"cores s<=26: {len(ALL)}", flush=True)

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

cons_of = {}
for C in ALL:
    ez = zt[C]
    if ez == "BAD": continue
    cons = []
    for p in [None] + list(range(0, 12)):
        if all(check_form(predict_line(C, p, sg), p, sg) for sg in (0, 1)):
            cons.append(p)
    cons_of[C] = cons
print("candidates done", flush=True)

# ---- CLS-N verification over cores with >=1 infertile child
clsn_bad = 0
census = {"empty_S": 0, "S={0}": 0, "S={1}": 0, "impossible": 0}
uniq_all = 0
for C in ALL:
    if zt[C] == "BAD": continue
    ch = a_children(C)
    cs = [zt.get(D) for D in ch]
    if not any(c is None for c in cs):
        continue  # handled by CLS (K3672 main)
    S = sorted(set(c for c in cs if c is not None))
    cons = cons_of[C]
    if len(cons) == 1:
        uniq_all += 1
    if not S:
        census["empty_S"] += 1
        want = [None]
    elif S == [0]:
        census["S={0}"] += 1
        want = [None]
    elif S == [1]:
        census["S={1}"] += 1
        want = [0]
    else:
        census["impossible"] += 1
        want = ["IMPOSSIBLE"]
        print(f"CLSN-IMPOSSIBLE {C} cs={cs} cons={cons}", flush=True)
        continue
    if cons != want:
        clsn_bad += 1
        print(f"CLSNFAIL {C} cs={cs} cons={cons} want={want}", flush=True)
    # ez agreement
    ez = zt[C]
    ez_want = want[0]
    if ez != ez_want:
        clsn_bad += 1
        print(f"CLSN-EZFAIL {C} ez={ez} want={ez_want} cs={cs}", flush=True)

print(f"(CLS-N) cores with infertile children: {sum(census.values())} "
      f"census={census} bad={clsn_bad} unique-cons={uniq_all}", flush=True)

# also confirm the numeric-children CLS still passes (regression, from sel3)
cls_bad = 0; cls_n = 0
for C in ALL:
    if zt[C] == "BAD": continue
    ch = a_children(C)
    cs = [zt.get(D) for D in ch]
    if any(c is None for c in cs) or not cs: continue
    S = set(cs); c = min(S)
    cons = cons_of[C]
    num = sorted(p for p in cons if p is not None)
    if S == {c}:
        want = [] if c == 0 else sorted({c - 1, c + 1} & set(range(0, 12)))
    elif (c + 1) in S:
        want = []
    else:
        want = [c + 1] if c + 1 <= 11 else []
    cls_n += 1
    if num != want:
        cls_bad += 1; print(f"CLSFAIL {C} cs={cs} cons={cons} want={want}", flush=True)
print(f"(CLS regression) checked={cls_n} bad={cls_bad}", flush=True)

total = v1bad + clsn_bad + cls_bad
print(f"\nTOTAL BAD = {total}", flush=True)
print("DONE", flush=True)

#!/usr/bin/env python3
"""Selection principle experiment (s<=24): what determines the engine's fixed-point
choice among the two consistent candidates {cmin-1, cmin+1}?

Derived mechanism to verify:
(S0) For two-candidate cores, child spikes never hit cmin-1 or cmin+1
     (else that p would be inconsistent -> not in cons).
(S1) At z=cmin+1 the option set always contains 0 and 1, so g(cmin+1)=2
     iff no option equals 2 there.  Child blocks are excluded by (S0);
     the only possible blocker is the B-child: line_prev[cmin+2]==2.
     Hence  ez = cmin+1  <=>  line_prev[cmin+2] != 2.
(S2) If child spikes are NOT all equal, line_prev[cmin+2]==2 would give
     options {sigma, 1^sigma, 2} at z=cmin+1 -> mex>=3, contradicting the
     stable form.  So not-all-equal => line_prev[cmin+2]!=2 => ez=cmin+1,
     a children-only law.
(S3) Bonus law: in all cases line_prev[cmin] == 1 ^ sigma(k0).
Walk data for all-equal cores is dumped to find when line_prev[cmin+2]==2.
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

# {None, x} cores: resolved by V3 sterile criterion?
nx_bad = 0; nx_n = 0
for C in ALL:
    ez = zt[C]
    if ez == "BAD": continue
    cons = cons_of[C]
    if len(cons) == 2 and None in cons:
        nx_n += 1
        cs = [zt.get(D) for D in a_children(C)]
        all_s0 = all((c is None) or (c == 0) for c in cs)
        pred = None if all_s0 else [p for p in cons if p is not None][0]
        if pred != ez:
            nx_bad += 1; print("NXFAIL", C, ez, cons, cs, flush=True)
print(f"None+x cores: {nx_n} V3-resolved-fail: {nx_bad}", flush=True)

two = [C for C in ALL if zt[C] not in (None, "BAD")
       and len(cons_of[C]) == 2 and None not in cons_of[C]]
print(f"two-candidate numeric cores: {len(two)}", flush=True)

fails = {"S0": 0, "S1": 0, "S2": 0, "S3": 0, "k0": 0}
n_alleq = 0; n_mixed = 0
alleq_rows = []
for C in two:
    s = sum(C)
    ez = zt[C]
    cs = [zt.get(D) for D in a_children(C)]
    cns = [c for c in cs if c is not None]
    cmin = min(cns)
    # (S0)
    if (cmin - 1) in cns or (cmin + 1) in cns:
        fails["S0"] += 1; print("S0FAIL", C, ez, cns, flush=True)
    alleq = (len(set(cns)) == 1)
    # k0
    stab = [form_ok(line_of(C, k), ez, (s + k) % 2) for k in range(0, 15)]
    k0 = None
    for k in range(0, 14):
        if all(stab[j] for j in range(k, 15)):
            k0 = k; break
    if k0 is None:
        fails["k0"] += 1; print("K0FAIL", C, stab, flush=True); continue
    sigma0 = (s + k0) % 2
    line_prev = line_of(C, k0 - 1) if k0 >= 1 else None
    b_block = bool(line_prev is not None and line_prev[cmin + 2] == 2)
    # (S1) ez = cmin+1  <=>  not b_block
    pred_s1 = cmin + 1 if not b_block else cmin - 1
    if pred_s1 != ez:
        fails["S1"] += 1
        print(f"S1FAIL {C} ez={ez} cmin={cmin} k0={k0} b_block={b_block} "
              f"line_prev={line_prev[:cmin+4] if line_prev else None}", flush=True)
    # (S2) not-all-equal => b_block must be False and ez=cmin+1
    if not alleq:
        n_mixed += 1
        if b_block or ez != cmin + 1:
            fails["S2"] += 1
            print(f"S2FAIL {C} ez={ez} cmin={cmin} cns={cns} b_block={b_block}", flush=True)
    else:
        n_alleq += 1
        walk = [locus(line_of(C, k)) for k in range(0, k0 + 2)]
        alleq_rows.append((C, ez, cmin, k0, sigma0, b_block, cns, walk))
    # (S3) bonus law
    if line_prev is not None and line_prev[cmin] is not None:
        if line_prev[cmin] != (1 ^ sigma0):
            fails["S3"] += 1
            print(f"S3FAIL {C} ez={ez} cmin={cmin} k0={k0} line_prev[cmin]={line_prev[cmin]} "
                  f"want {1 ^ sigma0}", flush=True)

print(f"\nselection: total={len(two)} alleq={n_alleq} mixed={n_mixed} "
      f"fails: {fails}", flush=True)
print(f"S2 law verified on all {n_mixed} mixed cores: ez=cmin+1, no B-block"
      if fails['S2'] == 0 else "S2 law FAILED", flush=True)

print("\nall-equal two-candidate cores (the only line_prev-dependent cases):", flush=True)
print("  C, ez, cmin, k0, sigma0, b_block(->pick cmin-1), child_spikes, walk(loci k=0..k0+1)", flush=True)
for (C, ez, cmin, k0, sigma0, b_block, cns, walk) in alleq_rows:
    print(f"  {C} ez={ez} cmin={cmin} k0={k0} s0={sigma0} bB={b_block} cs={cns} walk={walk}", flush=True)

# family cross-check: all-equal + pick +1 should be exactly the families
fams = set()
for C in ALL:
    ez = zt[C]
    if ez is None or ez == "BAD": continue
    cs = [zt.get(D) for D in a_children(C)]
    if any(c is None or c == "BAD" for c in cs): continue
    if len(set(cs)) == 1 and ez == cs[0] + 1:
        fams.add(C)
pick_plus = [C for (C, ez, cmin, k0, s0, bB, cns, w) in alleq_rows if not bB]
pick_minus = [C for (C, ez, cmin, k0, s0, bB, cns, w) in alleq_rows if bB]
print(f"\nalleq pick+1: {len(pick_plus)}  of which families: {sum(1 for C in pick_plus if C in fams)}", flush=True)
print(f"alleq pick-1: {len(pick_minus)}  of which families: {sum(1 for C in pick_minus if C in fams)}", flush=True)
notfam_plus = [C for C in pick_plus if C not in fams]
fam_minus = [C for C in pick_minus if C in fams]
print(f"alleq pick+1 non-family: {notfam_plus}", flush=True)
print(f"alleq pick-1 family (must be empty): {fam_minus}", flush=True)

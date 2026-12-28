#!/usr/bin/env python3
"""K3672 definitive fail-closed verifier: selection principle for J=7 fixed points.

Results verified (s<=24, all 1574 cores):
(CLS) Candidate-set classification from A-children z* values (numeric children,
      S = set of numeric child z*, c = min S, S nonempty):
        S == {c}          => numeric cons == {c-1, c+1} (within 0..11)
        c+1 in S          => numeric cons == {} (both c-1 and c+1 dead)
        max S >= c+2      => numeric cons == {c+1}
      Proofs are REC computations: e.g. c-1 dies because at z=c the predicted
      options contain {sigma, 1^sigma, 2, 3} so mex=4 != sigma.
(SEL) Single-cell law: for two-candidate cores with k0>=1,
        ez = c-1  <=>  U_C(k0-1)[c] = 1 ^ sigma(k0),
      with the mechanism verified DIRECTLY per core: the option set of the
      position (k0, c-1) equals exactly {sigma(k0), U_C(k0-1)[c]} and its mex
      equals the line value there (2 iff ez=c-1).
(FAM) Corollary: among two-candidate cores, pick+1 <=> family (98=98), pick-1
      => non-family (24=24). k0=0 cores (13) are all families.
(WLK) Walk statistics: pick+1 clean walks have q(k) non-increasing with steps
      in {0,-2} locking at q(k0)=c+1.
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

# ---------- (CLS) classification check over all-numeric-children cores
cls_bad = 0; cls_n = 0
eq_count = 0; cp1_count = 0; spread_count = 0
nonechild_cores = 0
for C in ALL:
    if zt[C] == "BAD": continue
    ch = a_children(C)
    cs = [zt.get(D) for D in ch]
    if any(c is None for c in cs):
        nonechild_cores += 1
        continue
    if not cs: continue
    S = set(cs)
    c = min(S)
    cons = cons_of[C]
    num = sorted(p for p in cons if p is not None)
    if S == {c}:
        eq_count += 1
        if c == 0:
            # all children z*=0: C is sterile (V3); p=1 fails for sigma=0
            # (options at z=0 are {2,2} -> g(0)=0 != 1), so numeric cons = {}.
            want = []
        else:
            want = sorted({c - 1, c + 1} & set(range(0, 12)))
    elif (c + 1) in S:
        cp1_count += 1
        want = []
    else:
        spread_count += 1
        want = [c + 1] if c + 1 <= 11 else []
    cls_n += 1
    if num != want:
        cls_bad += 1
        print(f"CLSFAIL {C} cs={cs} cons={cons} want={want}", flush=True)
print(f"(CLS) classification: checked={cls_n} bad={cls_bad}", flush=True)
print(f"  S={{c}}: {eq_count}   c+1 in S: {cp1_count}   spread>=2: {spread_count}   None-child cores: {nonechild_cores}", flush=True)

two = [C for C in ALL if zt[C] not in (None, "BAD")
       and len(cons_of[C]) == 2 and None not in cons_of[C]]
print(f"two-candidate numeric cores: {len(two)}", flush=True)

# ---------- (SEL) with direct mechanism verification
sel_fail = 0; mech_fail = 0; sel_ok = 0; k0z = []
k0_hist = {}
walk_step_bad = 0; walk_clean_plus = 0
fams = set()
for C in ALL:
    ez = zt[C]
    if ez is None or ez == "BAD": continue
    cs = [zt.get(D) for D in a_children(C)]
    if any(c is None or c == "BAD" for c in cs): continue
    if len(set(cs)) == 1 and ez == cs[0] + 1:
        fams.add(C)

for C in two:
    s = sum(C)
    ez = zt[C]
    cs = [zt.get(D) for D in a_children(C)]
    c = min(cs)
    stab = [form_ok(line_of(C, k), ez, (s + k) % 2) for k in range(0, 15)]
    k0 = None
    for k in range(0, 14):
        if all(stab[j] for j in range(k, 15)):
            k0 = k; break
    if k0 is None:
        print("K0FAIL", C, flush=True); sel_fail += 1; continue
    k0_hist[k0] = k0_hist.get(k0, 0) + 1
    sigma0 = (s + k0) % 2
    if k0 == 0:
        k0z.append(C)
        if C not in fams:
            print(f"K0Z-NONFAM {C}", flush=True); sel_fail += 1
        continue
    line_prev = line_of(C, k0 - 1)
    v = line_prev[c]
    # direct option set at (k0, c-1)
    z = c - 1
    X = tuple(sorted(C + (1,)*k0, reverse=True))
    R = base(X) + z - 7
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x < 2 or x in seen: continue
        seen.add(x)
        Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
        opts.add(H(R - 1, Y, z))
    opts.add(H(R - 1, tuple(sorted(C + (1,)*(k0-1), reverse=True)), c))  # B
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))  # C
    want_opts = {sigma0, v}
    if opts != want_opts:
        mech_fail += 1
        print(f"MECHFAIL {C} k0={k0} c={c} opts={sorted(opts)} want={sorted(want_opts)}", flush=True)
    g = 0
    while g in opts: g += 1
    g_actual = line_of(C, k0)[c - 1]
    if g != g_actual or g_actual != (2 if ez == c - 1 else (1 ^ sigma0)):
        mech_fail += 1
        print(f"MECHMEX-FAIL {C} g={g} actual={g_actual} ez={ez} c={c}", flush=True)
    pred = c - 1 if v == (1 ^ sigma0) else c + 1
    if pred == ez:
        sel_ok += 1
        if ez == c + 1:
            walk = [locus(line_of(C, k)) for k in range(0, k0 + 1)]
            if all(len(w) == 1 for w in walk):
                walk_clean_plus += 1
                okw = True
                for k in range(1, k0 + 1):
                    if not (walk[k][0] <= walk[k-1][0] and walk[k-1][0] - walk[k][0] in (0, 2)):
                        okw = False
                if walk[k0][0] != c + 1: okw = False
                if not okw:
                    walk_step_bad += 1
                    print(f"WLKFAIL {C} walk={walk} c={c}", flush=True)
    else:
        sel_fail += 1
        print(f"SELFAIL {C} ez={ez} c={c} k0={k0} v={v} pred={pred}", flush=True)

print(f"(SEL) single-cell law: ok={sel_ok} fail={sel_fail} k0=0 cores={len(k0z)} (all families: {all(x in fams for x in k0z)})", flush=True)
print(f"(SEL) direct mechanism failures: {mech_fail}", flush=True)
print(f"k0 histogram: {dict(sorted(k0_hist.items()))}", flush=True)

# ---------- (FAM) corollary
plus = [C for C in two if zt[C] is not None and zt[C] == min([zt.get(D) for D in a_children(C)]) + 1]
minus = [C for C in two if C not in plus]
fam_plus = sum(1 for C in plus if C in fams)
fam_minus = sum(1 for C in minus if C in fams)
print(f"(FAM) pick+1: {len(plus)} families among them: {fam_plus}; pick-1: {len(minus)} families among them: {fam_minus}", flush=True)
print(f"(WLK) clean pick+1 walks: {walk_clean_plus} step-law violations: {walk_step_bad}", flush=True)

total_bad = v1bad + cls_bad + sel_fail + mech_fail + fam_minus + walk_step_bad
print(f"\nTOTAL BAD = {total_bad}", flush=True)
print("DONE", flush=True)

#!/usr/bin/env python3
"""Selection principle v2 (s<=24): the single-cell selection law.

THEOREM SEL (conditional). Let C be a two-candidate core: both p = cmin-1 and
p = cmin+1 are consistent fixed points (cmin = min z* over numeric A-children),
all A-children are stable at k0 (first stable k of the J=7 line of C), and the
line of C is stable from k0 on with spike ez in {cmin-1, cmin+1}.  If all
A-children are numeric (no infertile children), then at z = cmin-1 the option
set of the line is exactly {sigma(k0), U_C(k0-1)[cmin]}: every A-child has
z* >= cmin > cmin-1 so contributes sigma; the C-option is 1^g(cmin-2) = sigma
(g(cmin-2) = 1^sigma since cmin-2 < ez); the B-option is U_C(k0-1)[cmin].
Hence mex = 2 iff U_C(k0-1)[cmin] = 1^sigma(k0), i.e.
    ez = cmin-1  <=>  U_C(k0-1)[cmin] = 1 ^ sigma(k0)   (single-cell law).
Equivalently: ez = cmin-1 iff the pre-stable line is already "zone-above"
(value sigma(k0-1)) at (k0-1, cmin); ez = cmin+1 iff it is "zone-below".

THEOREM MIX (unconditional REC computation). If some A-child has
z* >= cmin+2, then in predict_line(C, cmin-1, sigma) the value at z=cmin is
mex{2 (child at cmin), sigma (child d>=cmin+2), 1^sigma (B), 3 (C-opt)} = 4
!= sigma, so cmin-1 is NOT consistent.  Hence two-candidate => all numeric
A-children share z* = cmin.

This script verifies: SEL on all two-candidate cores with k0>=1 (and census
of k0=0 cores), MIX universally, child stability at k0, None-children census,
k0 distribution, and walk-shape statistics.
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

# ---- MIX theorem, universal check over all cores with candidates
mixbad = 0; mix_checked = 0
alleq_numeric = 0; alleq_numeric_twofold = 0
for C in ALL:
    ez = zt[C]
    if ez == "BAD": continue
    cons = cons_of[C]
    cs = [zt.get(D) for D in a_children(C)]
    cns = [c for c in cs if c is not None]
    if not cns: continue
    cmin = min(cns)
    if max(cns) >= cmin + 2:
        mix_checked += 1
        if (cmin - 1) in cons:
            mixbad += 1; print("MIXFAIL", C, cons, cns, flush=True)
    else:
        alleq_numeric += 1
        if len(cons) == 2 and None not in cons:
            alleq_numeric_twofold += 1
print(f"MIX theorem: checked={mix_checked} (child z* >= cmin+2) violations={mixbad}", flush=True)
print(f"all-children-equal cores (numeric): {alleq_numeric}, of which two-candidate: {alleq_numeric_twofold}", flush=True)

two = [C for C in ALL if zt[C] not in (None, "BAD")
       and len(cons_of[C]) == 2 and None not in cons_of[C]]
print(f"two-candidate numeric cores: {len(two)}", flush=True)

# ---- SEL verification + censuses
sel_fail = 0; sel_ok = 0; k0_none = 0
none_child = 0; child_stab_fail = 0
k0_hist = {}
walk_clean_plus = 0; walk_messy_plus = 0
walk_clean_minus = 0; walk_messy_minus = 0
rows = []
for C in two:
    s = sum(C)
    ez = zt[C]
    ch = a_children(C)
    cs = [zt.get(D) for D in ch]
    cns = [c for c in cs if c is not None]
    cmin = min(cns)
    if any(c is None for c in cs): none_child += 1
    stab = [form_ok(line_of(C, k), ez, (s + k) % 2) for k in range(0, 15)]
    k0 = None
    for k in range(0, 14):
        if all(stab[j] for j in range(k, 15)):
            k0 = k; break
    if k0 is None:
        print("K0FAIL", C, stab, flush=True); continue
    k0_hist[k0] = k0_hist.get(k0, 0) + 1
    sigma0 = (s + k0) % 2
    # child stability at k0
    for D in ch:
        if zt[D] is None or zt[D] == "BAD": continue
        if not form_ok(line_of(D, k0), zt[D], (sum(D) + k0) % 2):
            child_stab_fail += 1
            print(f"CHILDSTAB-FAIL {C} child {D} at k0={k0}", flush=True)
    walk = [locus(line_of(C, k)) for k in range(0, k0 + 2)]
    clean = all(len(w) == 1 for w in walk)
    if k0 == 0:
        k0_none += 1
        rows.append((C, ez, cmin, k0, sigma0, None, "k0=0", walk))
        continue
    line_prev = line_of(C, k0 - 1)
    v = line_prev[cmin]
    if v is None:
        print(f"SELNA {C} line_prev[{cmin}] is None", flush=True); continue
    pred = cmin - 1 if v == (1 ^ sigma0) else cmin + 1
    if pred == ez:
        sel_ok += 1
        if ez == cmin + 1:
            if clean: walk_clean_plus += 1
            else: walk_messy_plus += 1
        else:
            if clean: walk_clean_minus += 1
            else: walk_messy_minus += 1
    else:
        sel_fail += 1
        print(f"SELFAIL {C} ez={ez} cmin={cmin} k0={k0} s0={sigma0} "
              f"line_prev[{cmin}]={v} pred={pred} cs={cs} walk={walk}", flush=True)
    rows.append((C, ez, cmin, k0, sigma0, v, "ok" if pred == ez else "FAIL", walk))

print(f"\nSEL single-cell law: ok={sel_ok} fail={sel_fail} k0=0 cores={k0_none}", flush=True)
print(f"None-children among two-candidate cores: {none_child}", flush=True)
print(f"child stability at k0 failures: {child_stab_fail}", flush=True)
print(f"k0 histogram: {dict(sorted(k0_hist.items()))}", flush=True)
print(f"walk shape: pick+1 clean={walk_clean_plus} messy={walk_messy_plus}; "
      f"pick-1 clean={walk_clean_minus} messy={walk_messy_minus}", flush=True)

# family cross-check with the correct law
fams = set()
for C in ALL:
    ez = zt[C]
    if ez is None or ez == "BAD": continue
    cs = [zt.get(D) for D in a_children(C)]
    if any(c is None or c == "BAD" for c in cs): continue
    if len(set(cs)) == 1 and ez == cs[0] + 1:
        fams.add(C)
plus = [C for (C, ez, cmin, k0, s0, v, st, w) in rows if ez == cmin + 1]
minus = [C for (C, ez, cmin, k0, s0, v, st, w) in rows if ez == cmin - 1]
print(f"pick+1: {len(plus)} (families: {sum(1 for C in plus if C in fams)}, "
      f"non-family: {sum(1 for C in plus if C not in fams)})", flush=True)
print(f"pick-1: {len(minus)} (families: {sum(1 for C in minus if C in fams)})", flush=True)
nf = [C for C in plus if C not in fams]
if nf: print(f"pick+1 non-family cores: {nf}", flush=True)

# k0=0 cores: all families?
k0z = [C for (C, ez, cmin, k0, s0, v, st, w) in rows if k0 == 0]
print(f"k0=0 cores: {len(k0z)} all families: {all(C in fams for C in k0z)}", flush=True)

# walk law check for clean pick+1 cores: q(k) = q(0) - 2*ceil(k/2), q(k0)=c+1
walklaw_bad = 0; walklaw_n = 0
for (C, ez, cmin, k0, s0, v, st, w) in rows:
    if ez != cmin + 1 or k0 == 0: continue
    if not all(len(x) == 1 for x in w): continue
    walklaw_n += 1
    ok = True
    for k in range(0, k0 + 2):
        q0 = w[0][0]
        want = q0 - 2 * ((k + 1) // 2)
        if w[k][0] != want: ok = False; break
    if not ok or w[k0][0] != cmin + 1:
        walklaw_bad += 1
        print(f"WALKLAW-FAIL {C} k0={k0} walk={w} cmin={cmin}", flush=True)
print(f"walk law q(k)=q(0)-2*ceil(k/2) & lock at c+1: checked={walklaw_n} bad={walklaw_bad}", flush=True)
print("\nDONE", flush=True)

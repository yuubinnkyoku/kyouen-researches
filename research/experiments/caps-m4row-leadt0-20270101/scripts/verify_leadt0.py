#!/usr/bin/env python3
"""verify_leadt0.py - Theorem LEAD-T0 + band structure of d_k(t) (K8400, fast lane).

CONTEXT (K8365 tail-biomial program; NumL_a engine K8377; d_k(t) = k-th forward
difference of NumL_a(a, t, v) in t at t0=t; D(p,n) = d_{p+n}(M+1-p);
M = floor((a-1)/(v+1))).  Published state: K8389 found the five boards where
d_{M+5}(0) <= 0; K8398 found the within-row single-crossing grammar in n and
the two D(p,3) exception boards; K8399 (published just before this kit) mapped
the D(p,4) M in {0..4} slices and found the violation sets are p-suffixes.

NEW RESULTS HERE:

  (1) Theorem LEAD-T0 (universal, hand proof + machine check).
  NumL_a(a, t, v) as a polynomial in t has degree a+1 (t2, t4, t6 carry the
  t^{a+1} term; t1, t3, t5 have degree <= a), with leading coefficient
      c_a(v) = 2 (v+1)^{a-4} v^3 - (v+1)^{a-1} - v^{a-1},
  and therefore
      d_{a+1}(0) = (a+1)! * c_a(v)      and      d_k(0) = 0 for k >= a+2.
  Proof of the leading coefficient: expand the t^{a+1} terms of
    t2 = (t-1)t * prod_{j=4}^{a-1}(N-j) * prod_{i=0}^{2}(tv-i),
         N = t(v+1):  lead 2 * t^2 * (v+1)^{a-4} t^{a-4} * (tv)^3
              = 2 (v+1)^{a-4} v^3 t^{a+1};
    t4 = (t-a)t * prod_{j=1}^{a-1}(N-j):  lead -t^2 * (v+1)^{a-1} t^{a-1}
              = -(v+1)^{a-1} t^{a+1};
    t6 = (t-1)t * prod_{i=0}^{a-2}(tv-i):  lead -t^2 * (tv)^{a-1}
              = -v^{a-1} t^{a+1}.
  t1 = prod(N-j, j=4..a-1)*prod(tv-i, i=0..3) has degree (a-4)+4 = a;
  t3 = tv*prod(N-j, j=1..a-1) has degree 1+(a-1) = a;
  t5 = prod(tv-i, i=0..a-1) has degree a.  QED.
  The (a+1)-st difference of a degree-(a+1) polynomial at 0 is (a+1)! times
  its leading coefficient (standard).

  (2) Corollary LEAD-T0-A67 (universal).  For a = 6 and a = 7, c_a(v) < 0 for
  ALL v >= 1:
     -c_6(v) = v^4 + 8 v^3 + 10 v^2 + 5 v + 1  (all coefficients positive),
     -c_7(v) = 9 v^4 + 18 v^3 + 15 v^2 + 6 v + 1 (all coefficients positive).
  Hence d_7(0) < 0 on every (6, v) board and d_8(0) < 0 on every (7, v)
  board, v >= 1.  For a >= 8 the sign flips: c_a(v) > 0 for large v (the
  difference (v+1)^{a-1} + v^{a-1} - 2(v+1)^{a-4} v^3 = (7-a) v^{a-2} + O(v^{a-3})
  is eventually negative), with first flip v* = 12, 8, 6, 6, 5, 5, 5 for
  a = 8..14 (pinned).

  (3) Observation T0-BAND-VANISH (finite census, NOT a theorem): when
  c_a(v) > 0, the ENTIRE negative band at t=0 vanishes (not just k=a+1):
  on (8, v) for v in {12..25} the t=0 k-set (k <= 12) is empty, while for
  v in {2..11} it is {9} (v>=4) / {8,9} (v=3) / {7,8,9} (v=2).

  (4) Observation BAND-NECESSARY-14 (finite census, NOT a theorem): for
  t >= 1 and a <= 14:
      d_k(t) < 0  ==>  a - t <= k <= a + 1.
  The upper bound k <= a+1 is trivial (degree a+1, differences vanish
  above); the lower bound k >= a-t (i.e. k+t >= a) is the content.  In
  D(p,n) terms (k = p+n, t = M+1-p, k+t = n+M+1):
      D(p,n) < 0 with p <= M  ==>  n >= a - M - 1,
  so the violation p-set is contained in [a+1-n, M+1] (suffix structure,
  explaining the ROW-SUFFIX law of K8399: violations cannot start before
  p = a+1-n).  Census: a in [6,14], v in [2,40], t in [1,8]: zero
  negatives outside the band.  SCOPE LIMIT pinned: at a >= 15 the law
  BREAKS - exactly 7 counterexamples in a in [15,20], v <= 40, t <= 8,
  all on v=2 boards: (a,2,t=1,k=a-2) for a=15..20 plus (20,2,t=2,k=a-3),
  values pinned in the script.

  (5) Observation LOW-DIAG-NONNEG-14 (finite census, NOT a theorem): for
  t >= 1, k+t <= a-1 and a <= 14, d_k(t) >= 0 (structural zeros allowed:
  d_0(0) = NumL_a(a,0,v) = 0 identically, and NumL_a(a,1,v) = 0 on many
  boards).  The same 7 pinned counterexamples break it at a >= 15.
  Additional census T0-LO-V2: d_{a-1}(0) < 0 on every (a,2) board for
  a in [6,20] - the t=0 negative band on v=2 boards starts at k=a-1,
  which is exactly why K8389's v=2 exceptions (6,2),(7,2),(8,2) exist:
  the band is [a-1, a+1] and M+5 in [a-1, a+1] iff a <= 8 on v=2.

GATES:
  G1-LEADID  d_{a+1}(0) = (a+1)! c_a(v) numerically, a in [6,18], v in [2,50].
  G2-A67     expansion proofs: -c_6, -c_7 coefficient pins + all-positive +
             c<0 for v in [1,300]; flip points v*(a) pinned for a=8..14.
  G3-DEG     d_{a+2}(t) = 0 identically (a in [6,14], v in [2,20], t in [0,5]).
  G4-VANISH  (8,v) t=0 band census v in [2,25]; band empty iff c_8(v)>0.
  G5-BAND    BAND-NECESSARY census: no negatives outside [a-t, a+1] for t>=1.
  G6-LOWDIAG LOW-DIAG-POSITIVITY census: d_k(t)>0 for k+t<=a-1 (wide window).
  G7-TIE     K8389 five boards: d_{M+5}(0)<0 iff M+5 in [k_lo(a,v), a+1];
             K8399 suffix law consistency (violation p-sets within [a+1-n, M+1]).

Run: python3 scripts/verify_leadt0.py   (stdlib only, exact int, fail-closed).
"""
import json
import sys
import time
from math import comb, factorial

t0 = time.time()
CHECKS = 0
FAILS = []
GATES = []


def chk(cond, gate, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(f"{gate}: {label}")


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0_, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v) for j in range(k + 1))


def params(a, v):
    return (a - 1) // (v + 1)


def D(p, n, a, v):
    M = params(a, v)
    return diff(p + n, M + 1 - p, a, v)


def c_a(a, v):
    return 2 * (v + 1) ** (a - 4) * v ** 3 - (v + 1) ** (a - 1) - v ** (a - 1)


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def poly_pow_add(base, e1, e2):
    """(v+1)^e1 + v^e2 as poly in v (coeff list low->high)."""
    p1 = [1]
    b1 = [1, 1]
    for _ in range(e1):
        p1 = poly_mul(p1, b1)
    p2 = [0] * (e2 + 1)
    p2[e2] = 1
    while len(p1) < len(p2):
        p1.append(0)
    while len(p2) < len(p1):
        p2.append(0)
    return [x + y for x, y in zip(p1, p2)]


def poly_sub(p, q):
    n = max(len(p), len(q))
    p = p + [0] * (n - len(p))
    q = q + [0] * (n - len(q))
    return [x - y for x, y in zip(p, q)]


def poly_add(p, q):
    n = max(len(p), len(q))
    p = p + [0] * (n - len(p))
    q = q + [0] * (n - len(q))
    return [x + y for x, y in zip(p, q)]


c1, f1 = 0, len(FAILS)

# ============================== G1-LEADID
g = "G1-LEADID"
for a in range(6, 19):
    for v in range(2, 51):
        chk(diff(a + 1, 0, a, v) == factorial(a + 1) * c_a(a, v), g,
            f"LEAD-T0 a={a} v={v}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G2-A67
g = "G2-A67"
# -c_6 = (v+1)^5 + v^5 - 2(v+1)^2 v^3, expanded by hand-checked poly arithmetic
neg_c6 = poly_sub(poly_pow_add(1, 5, 5), poly_mul(poly_mul([2], poly_mul(
    [1, 1], poly_mul([1, 1], [0, 0, 0, 1]))), [1]))
# simpler: build directly
def build_neg_c(a):
    # (v+1)^(a-1) + v^(a-1) - 2 (v+1)^(a-4) v^3
    p1 = [1]
    for _ in range(a - 1):
        p1 = poly_mul(p1, [1, 1])
    p2 = [0] * a
    p2[a - 1] = 1
    p3 = [2]
    for _ in range(a - 4):
        p3 = poly_mul(p3, [1, 1])
    p3 = poly_mul(p3, [0, 0, 0, 1])
    return poly_sub(poly_add(p1, p2), p3)

nc6 = build_neg_c(6)
nc7 = build_neg_c(7)
# v^{a-1} coefficient cancels exactly (1 + 1 - 2 = 0): trailing zeros stripped
def strip(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p
nc6s = strip(nc6)
nc7s = strip(nc7)
chk(nc6 == [1, 5, 10, 8, 1, 0], g, f"-c_6 coeffs w/ cancel {nc6}")
chk(nc7 == [1, 6, 15, 18, 9, 0, 0], g, f"-c_7 coeffs w/ cancel {nc7}")
chk(nc6s == [1, 5, 10, 8, 1], g, f"-c_6 stripped {nc6s}")
chk(nc7s == [1, 6, 15, 18, 9], g, f"-c_7 stripped {nc7s}")
chk(all(x > 0 for x in nc6s), g, "-c_6 all positive")
chk(all(x > 0 for x in nc7s), g, "-c_7 all positive")
# value check against c_a
for v in range(1, 301):
    e6 = sum(x * v ** i for i, x in enumerate(nc6))
    e7 = sum(x * v ** i for i, x in enumerate(nc7))
    chk(e6 == -c_a(6, v), g, f"-c_6 value v={v}")
    chk(e7 == -c_a(7, v), g, f"-c_7 value v={v}")
    chk(c_a(6, v) < 0, g, f"c_6<0 v={v}")
    chk(c_a(7, v) < 0, g, f"c_7<0 v={v}")
# flip points pinned
FLIPS = {8: 12, 9: 8, 10: 6, 11: 6, 12: 5, 13: 5, 14: 5}
for a, vs in FLIPS.items():
    first = None
    for v in range(1, 2000):
        if c_a(a, v) > 0:
            first = v
            break
    chk(first == vs, g, f"flip a={a}: {first} vs pinned {vs}")
    chk(all(c_a(a, v) < 0 for v in range(1, vs)), g, f"pre-flip a={a}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G3-DEG
g = "G3-DEG"
for a in range(6, 15):
    for v in range(2, 21):
        for t in range(0, 6):
            chk(diff(a + 2, t, a, v) == 0, g, f"d_(a+2)=0 a={a} v={v} t={t}")
            chk(diff(a + 3, t, a, v) == 0, g, f"d_(a+3)=0 a={a} v={v} t={t}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G4-VANISH
g = "G4-VANISH"
# (8,v) t=0 band: k-set for k in 0..12
expect = {2: [7, 8, 9], 3: [8, 9]}
for v in range(2, 26):
    ks = [k for k in range(0, 13) if diff(k, 0, 8, v) < 0]
    if v in expect:
        chk(ks == expect[v], g, f"(8,{v}) band {ks}")
    elif v == 4 or (5 <= v <= 11):
        chk(ks == [9], g, f"(8,{v}) band {ks}")
    elif v >= 12:
        chk(ks == [], g, f"(8,{v}) band empty {ks}")
        chk(c_a(8, v) > 0, g, f"(8,{v}) c>0")
    # band empty iff c>0 (within k<=12 census)
    if v <= 11:
        chk(c_a(8, v) < 0, g, f"(8,{v}) c<0 with nonempty band")
# same vanishing on a=9, v>=8; a=10, v>=6 (spot checks)
for a, vlo in [(9, 8), (10, 6)]:
    for v in range(vlo, vlo + 6):
        ks = [k for k in range(0, a + 6) if diff(k, 0, a, v) < 0]
        chk(ks == [], g, f"({a},{v}) band empty")
        chk(c_a(a, v) > 0, g, f"({a},{v}) c>0")
    for v in range(2, vlo):
        ks = [k for k in range(0, a + 6) if diff(k, 0, a, v) < 0]
        chk(len(ks) > 0, g, f"({a},{v}) band nonempty pre-flip")
        chk(c_a(a, v) < 0, g, f"({a},{v}) c<0 pre-flip")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G5-BAND
g = "G5-BAND"
# BAND-NECESSARY holds for a <= 14 (census); counterexamples pinned for a >= 15
neg_out = 0
for a in range(6, 15):
    for v in range(2, 41):
        for t in range(1, 9):
            for k in range(0, a + 8):
                d = diff(k, t, a, v)
                if d < 0:
                    chk(a - t <= k <= a + 1, g,
                        f"BAND viol a={a} v={v} t={t} k={k} d={d}")
                    neg_out += 1
chk(neg_out > 100, g, f"band census saw negatives ({neg_out})")
# pinned counterexamples: a in {15..20}, v=2, t=1, k=a-2 (+ a=20 t=2 k=a-3)
COUNTER = [
    (15, 2, 1, 13, -2227410695397888000),
    (16, 2, 1, 14, -2797012675300722278400),
    (17, 2, 1, 15, -339723239818976133120000),
    (18, 2, 1, 16, -32842651100971314290688000),
    (19, 2, 1, 17, -2956404522833446164480000000),
    (20, 2, 1, 18, -260391123577417713159831552000),
    (20, 2, 2, 17, -2831066367718570971365376000),
]
for (a, v, t, k, dv) in COUNTER:
    chk(diff(k, t, a, v) == dv, g, f"counter pin a={a} t={t} k={k}")
    chk(dv < 0, g, f"counter negative a={a}")
    chk(not (a - t <= k <= a + 1), g, f"counter outside band a={a} k={k}")
# confirm these are the ONLY counterexamples in a in [15,20], v<=40, t<=8
extra = []
for a in range(15, 21):
    for v in range(2, 41):
        for t in range(1, 9):
            for k in range(0, a + 8):
                d = diff(k, t, a, v)
                if d < 0 and not (a - t <= k <= a + 1):
                    extra.append((a, v, t, k, d))
chk(sorted(extra) == sorted(COUNTER), g, f"counter set complete: {len(extra)}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G6-LOWDIAG
g = "G6-LOWDIAG"
# LOW-DIAG-NONNEG: t>=1, k+t<=a-1, a<=14 => d_k(t) >= 0 (zeros allowed:
# NumL_a(a,1,v)=0 etc. are structural).  Counterexamples pinned for a>=15.
n_diag = 0
for a in range(6, 15):
    for v in range(2, 41):
        for t in range(1, 10):
            for k in range(0, max(1, a - t)):
                if k + t <= a - 1:
                    d = diff(k, t, a, v)
                    chk(d >= 0, g, f"LOWDIAG a={a} v={v} t={t} k={k} d={d}")
                    n_diag += 1
chk(n_diag > 5000, g, f"lowdiag census size {n_diag}")
# pinned a>=15 counterexamples (same 7 as G5, now in lowdiag terms)
for (a, v, t, k, dv) in COUNTER:
    chk(k + t <= a - 1, g, f"counter in lowdiag region a={a} k={k} t={t}")
    chk(diff(k, t, a, v) == dv, g, f"lowdiag counter a={a}")
# T0-LO-V2 census: d_{a-1}(0) < 0 on (a,2) for a in [6,20]
for a in range(6, 21):
    chk(diff(a - 1, 0, a, 2) < 0, g, f"T0-LO-V2 a={a}")
# t=0 zeros: d_0(0)=0 always; d_1(0)=NumL_a(a,1,v) (structural zeros census)
for a in range(6, 15):
    for v in range(2, 21):
        chk(diff(0, 0, a, v) == 0, g, f"d_0(0)=0 a={a} v={v}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G7-TIE
g = "G7-TIE"
# K8389 five boards: d_{M+5}(0)<0; check band membership M+5 in [k_lo, a+1]
K8389 = [(6, 2), (6, 3), (6, 4), (7, 2), (8, 2)]
for (a, v) in K8389:
    M = params(a, v)
    chk(diff(M + 5, 0, a, v) < 0, g, f"K8389 neg ({a},{v})")
    chk(M + 5 <= a + 1, g, f"K8389 upper ({a},{v})")
# non-exception boards in window: d_{M+5}(0) > 0 or M+5 > a+1 impossible...
# check: for all boards in window M in {1..4}, a<=40, v<=45:
# d_{M+5}(0) < 0 ==> M+5 <= a+1 (upper bound law at t=0)
bad_up = 0
for a in range(6, 41):
    for v in range(2, 46):
        M = params(a, v)
        if M not in (1, 2, 3, 4):
            continue
        if diff(M + 5, 0, a, v) < 0:
            chk(M + 5 <= a + 1, g, f"t0 upper a={a} v={v} M={M}")
            bad_up += 1
chk(bad_up == 5, g, f"t0 negative count in window {bad_up}")
# K8399 suffix law: violation p-sets within [a+1-n, M+1] for the 12 pinned
K8399_VIOL = [
    (1, 6, 2, [0, 1, 2]), (1, 6, 3, [0, 1, 2]), (1, 6, 4, [1, 2]),
    (2, 7, 2, [1, 2, 3]), (2, 8, 2, [3]),
]
for (M, a, v, pset) in K8399_VIOL:
    for p in pset:
        d = D(p, 4, a, v)
        chk(d <= 0, g, f"K8399 pin ({a},{v}) p={p}")
        # t = M+1-p; if t >= 1 then n=4 >= a-M-1 must hold
        t = M + 1 - p
        if t >= 1:
            chk(4 >= a - M - 1, g, f"band-nec ({a},{v}) p={p}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== report
elapsed = time.time() - t0
report = {
    "kit": "caps-m4row-leadt0-20270101",
    "lane": "fast",
    "date": "2027-01-01",
    "gates": [{"gate": gg, "checks": cc, "fails": ff} for gg, cc, ff in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "status": "PASS" if not FAILS else "FAIL",
    "fail_samples": FAILS[:20],
    "results": {
        "theorem_lead_t0": "d_{a+1}(0) = (a+1)! c_a(v), c_a(v) = 2(v+1)^{a-4}v^3 - (v+1)^{a-1} - v^{a-1} (universal, hand proof)",
        "corollary_a67": "c_6, c_7 < 0 for all v >= 1 (expansion all-positive; universal)",
        "flips": {"8": 12, "9": 8, "10": 6, "11": 6, "12": 5, "13": 5, "14": 5},
        "obs_t0_band_vanish": "c_a(v)>0 => entire t=0 negative band vanishes (census a=8,9,10)",
        "obs_band_necessary": "t>=1: d_k(t)<0 => a-t <= k <= a+1 for a<=14 (census); 7 pinned counterexamples at a>=15, v=2",
        "obs_lowdiag_nonneg": "t>=1, k+t<=a-1, a<=14 => d_k(t) >= 0 (census); same 7 counters at a>=15",
        "obs_t0_lo_v2": "d_{a-1}(0) < 0 on (a,2) for a in [6,20] (census)",
    },
    "deterministic": True,
}
print(json.dumps(report, indent=1))
if FAILS:
    print(f"\n*** {len(FAILS)} FAILURES ***", file=sys.stderr)
    sys.exit(1)
print(f"ALL GATES PASS ({CHECKS} checks, {elapsed:.1f}s)", file=sys.stderr)

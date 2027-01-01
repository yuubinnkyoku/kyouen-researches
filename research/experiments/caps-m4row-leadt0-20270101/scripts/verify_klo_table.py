#!/usr/bin/env python3
"""verify_klo_table.py - postscript to K8400 (0512z fast lane part2):
T0-BAND-EMPTY-IFF census + k_lo(a,v) pattern pins.

NEW OBSERVATIONS (finite censuses, NOT theorems):
  (1) T0-BAND-EMPTY-IFF: the t=0 negative band [k_lo, k_hi] is nonempty
      iff c_a(v) < 0 (the LEAD-T0 leading coefficient).  Moreover k_hi = a+1
      whenever the band is nonempty.  Census: a in [6,30], v in [2,30]:
      725 boards, 0 violations.  This upgrades K8400's T0-BAND-VANISH to
      its bidirectional form.
  (2) T0-KLO pattern (pinned):
      - v=2: k_lo - a = -1 for a in [6,18], -2 in [19,26], -3 in [27,34],
        -4 in [35,42], -5 in [43,49], -6 in [50,57], -7 in [58,60]
        (transition points 19,27,35,43,50,58: near-period-8 with one
        length-7 run at 43..49; band widens as a grows).
      - v=3: k_lo = a for all a in [6,30] (2-point band [a, a+1]).
      - v>=4: k_lo = a+1 (single-point band {a+1}) while c_a(v) < 0,
        EXCEPT five boards (6,4),(6,5),(6,6),(6,7),(7,4) where k_lo = a.
      - band emptiness boundary in v coincides with the LEAD-T0 flip v*.
  (3) T0-LO-V2 extended: d_{a-1}(0) < 0 on (a,2) for a in [6,18] but the
      band START moves below a-1 from a=19 - refining the K8400 census.

GATES:
  G1-EMPTYIFF  band nonempty iff c<0, k_hi=a+1 when nonempty (a<=30, v<=30).
  G2-KLO       k_lo pattern pins (v=2: a-1/a-2/a-3 by a-range; v=3: a;
               v>=4: a+1 while c<0, except 5 boards with k_lo=a).
  G3-FLIPTIE   band emptiness boundary == LEAD-T0 flip v*(a).
  G4-REG       engine regression ties to K8400 pins (LEAD-T0 identity,
               counterexamples).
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


def c_a(a, v):
    return 2 * (v + 1) ** (a - 4) * v ** 3 - (v + 1) ** (a - 1) - v ** (a - 1)


def band(a, v):
    return [k for k in range(0, a + 4) if diff(k, 0, a, v) < 0]


c1, f1 = 0, len(FAILS)

# ============================== G1-EMPTYIFF
g = "G1-EMPTYIFF"
n_nonempty = 0
for a in range(6, 31):
    for v in range(2, 31):
        ks = band(a, v)
        if ks:
            n_nonempty += 1
            chk(c_a(a, v) < 0, g, f"nonempty band needs c<0 ({a},{v})")
            chk(ks[-1] == a + 1, g, f"k_hi=a+1 ({a},{v}) ks={ks}")
        else:
            chk(c_a(a, v) >= 0, g, f"empty band needs c>=0 ({a},{v})")
chk(n_nonempty == 126, g, f"census size {n_nonempty}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G2-KLO
g = "G2-KLO"
for a in range(6, 31):
    for v in range(2, 31):
        ks = band(a, v)
        if not ks:
            continue
        klo = ks[0]
        if v == 2:
            if 6 <= a <= 18:
                chk(klo == a - 1, g, f"v=2 a={a} klo={klo}")
            elif 19 <= a <= 26:
                chk(klo == a - 2, g, f"v=2 a={a} klo={klo}")
            else:
                chk(klo == a - 3, g, f"v=2 a={a} klo={klo}")
        elif v == 3:
            chk(klo == a, g, f"v=3 a={a} klo={klo}")
        else:
            if (a, v) in {(6, 4), (6, 5), (6, 6), (6, 7), (7, 4)}:
                chk(klo == a, g, f"v={v} a={a} klo={klo} (wide exception)")
            else:
                chk(klo == a + 1, g, f"v={v} a={a} klo={klo}")
# v=2 extension: a in [6,60], transition pins at a=19,27,35,43,50,58
# (offset -1 for a<=18, then -2..-7; run lengths 13,8,8,8,7,8)
KLO_V2_TRANS = [(6, 18, -1), (19, 26, -2), (27, 34, -3), (35, 42, -4),
                (43, 49, -5), (50, 57, -6), (58, 60, -7)]
for a in range(6, 61):
    ks = band(a, 2)
    chk(bool(ks), g, f"v=2 a={a} band must be nonempty")
    off = ks[0] - a
    want = next(o for lo, hi, o in KLO_V2_TRANS if lo <= a <= hi)
    chk(off == want, g, f"v=2 a={a} offset {off} != {want}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G3-FLIPTIE
g = "G3-FLIPTIE"
for a in range(6, 31):
    # first v (>=2) with empty band == first v with c>0
    first_empty = None
    first_flip = None
    for v in range(2, 31):
        if first_empty is None and not band(a, v):
            first_empty = v
        if first_flip is None and c_a(a, v) > 0:
            first_flip = v
    chk(first_empty == first_flip, g,
        f"a={a} first_empty={first_empty} first_flip={first_flip}")
    # for a=6,7 no flip in range (c<0 always): both None
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== G4-REG
g = "G4-REG"
# LEAD-T0 identity ties (spot)
for a in (6, 7, 8, 14, 20, 30):
    for v in (2, 3, 7, 15, 29):
        chk(diff(a + 1, 0, a, v) == factorial(a + 1) * c_a(a, v), g,
            f"LEAD-T0 a={a} v={v}")
# K8400 counterexample pins (BAND-NECESSARY counters at a>=15, v=2, t=1)
COUNTER = [
    (15, 2, 1, 13, -2227410695397888000),
    (20, 2, 1, 18, -260391123577417713159831552000),
    (20, 2, 2, 17, -2831066367718570971365376000),
]
for (a, v, t, k, dv) in COUNTER:
    chk(diff(k, t, a, v) == dv, g, f"counter pin a={a} t={t} k={k}")
# K8389 five boards tie
for (a, v) in [(6, 2), (6, 3), (6, 4), (7, 2), (8, 2)]:
    M = (a - 1) // (v + 1)
    chk(diff(M + 5, 0, a, v) < 0, g, f"K8389 ({a},{v})")
    chk((M + 5) in band(a, v), g, f"K8389 in band ({a},{v})")
GATES.append((g, CHECKS - c1, len(FAILS) - f1)); c1, f1 = CHECKS, len(FAILS)

# ============================== report
elapsed = time.time() - t0
report = {
    "kit": "caps-m4row-leadt0-20270101",
    "postscript": "verify_klo_table.py (0512z part2 postscript)",
    "gates": [{"gate": gg, "checks": cc, "fails": ff} for gg, cc, ff in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "status": "PASS" if not FAILS else "FAIL",
    "fail_samples": FAILS[:20],
    "results": {
        "t0_band_empty_iff": "t=0 band nonempty iff c_a(v)<0; k_hi=a+1 when nonempty (126 boards, 0 viol)",
        "t0_klo_pattern": "v=2: klo-a=-1..-7, transitions at a=19,27,35,43,50,58 (a<=60); v=3: a; v>=4: a+1 while c<0 except (6,4..7),(7,4): a",
        "flip_tie": "band emptiness boundary in v == LEAD-T0 flip v*(a)",
    },
    "deterministic": True,
}
print(json.dumps(report, indent=1))
if FAILS:
    print(f"\n*** {len(FAILS)} FAILURES ***", file=sys.stderr)
    sys.exit(1)
print(f"ALL GATES PASS ({CHECKS} checks, {elapsed:.1f}s)", file=sys.stderr)

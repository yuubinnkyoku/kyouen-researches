#!/usr/bin/env python3
"""x3_prove_ag.py - INDEPENDENT proof of K3717 (all-ones family slice
A_t master theorem, uniform in t), with a DIFFERENT proof shape from the
authors' kit:

  authors (cm7-ageneral-2230z): symbolic case enumeration uniform in t
    (99 identities over row-type x z-region x parity, A0..A11 case family)
    + 62 representative instantiations + numeric closure grids t=0..15.
  this kit (x3): R STRONG INDUCTION + a finite ZONE x SIGNATURE CLASS
    SYSTEM + per-class determination of every child value + window
    saturation + constructive coverage of the full class space.

Structural observations (mirroring the S-side K3716 xcheck):
  - the claim's anchors: staircase rows branch on z vs w(k)=t-1-2*floor(k/2)
    (anchored at t, moving with k), FIT rows branch on z vs head
    (t-1 for k=1, 1 for k=t-1 t-even, (t+1)/2 for t==3 mod 4 alive).
  - row-type boundaries live at k in {0, 1, t-2, t-1, t, (t-1)/2, (t+1)/2}:
    k-t is unbounded, so k-classes anchor DIFFERENTLY per t-parity:
    t even: krel = k-t (boundaries -2, -1, 0 exact);
    t odd:  kh = k-(t+1)/2 (staircase kh<=-1, boundary kh=0 exact).
  - zones: E0 (k=0), P01 (t<=1), F1 (k=1 FIT@(t-1)), SC (staircase),
    FT (t even k=t-1 FIT@1), PE (t even k>=t pure), PO (t==1 mod 4 pure),
    FA (t==3 mod 4 FIT alive half-line).
  - R = 2k+z-t: for odd t, R = 2*kh+z+1 (t-free); R=0 pins z=t-2k.
    The r0 flag separates terminal parents; child values are claim values
    (R-independent, and claim==0==engine at R=0 by the base check), so
    no r1 flag is needed (unlike the S-side, verified mechanically).
  - z0 flag is required in SC and FA (z is not a class coordinate there;
    the B-move's absence changes the opts set), not in FT (z is exact)
    and not in F1 (z=0 forces R=0 there).

Pieces:
  P0  engine cross of the claim (moderate window) + empty-family cross.
  P3a determination: child values are parent-class determined (multi reps).
  P3b claim-from-classes consistency (sigF == claim) at every witness.
  P3d equation: claim == mex(child values) at every witness.
  P3c window saturation: per-class opts identity + mex == claim, all cells.
  P3e base: all R=0 cells (t=2k+z, t<=60) have claim 0 = engine terminal.

Oracle: my own re-implementation of the claim from the K3717 statement only.
Domain: t>=0, k>=0, z>=0, R=2k+z-t>=0.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H  # used ONLY by P0/P3e (engine cross); proof is oracle-only

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------------------------------------------------------------- claim (oracle)

def val(t, k, z):
    if k == 0:
        return 0
    if t <= 1:
        return k % 2
    if k == 1:
        h = t - 1
        if z < h: return 0
        if z == h: return 2
        return 1
    if t % 2 == 0:
        if 2 <= k <= t - 2:
            w = t - 1 - 2 * (k // 2)
            if z <= w:
                return 2 if (z - w) % 2 == 0 else 0
            return k % 2
        if k == t - 1:
            if z < 1: return 0
            if z == 1: return 2
            return 1
        return k % 2
    if 2 <= k <= (t - 1) // 2:
        w = t - 1 - 2 * (k // 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return k % 2
    if t % 4 == 1:
        return k % 2
    h = (t + 1) // 2
    s = k % 2
    if z < h: return 1 ^ s
    if z == h: return 2
    return s

def w_of(t, k):
    return t - 1 - 2 * (k // 2)

# ---------------------------------------------------------------- signature

def kcls(c):
    """exact [-12..12]; far classes carry parity (direction by zone)."""
    if -12 <= c <= 12:
        return c
    return 98 if (c % 2) == 0 else 97

def zcls(c):
    if -12 <= c <= 9:
        return c
    if c <= -13:
        return 98 if (c % 2) == 0 else 97
    return 99

def zabscls(c):
    if 0 <= c <= 12:
        return c
    return 98

def sig(t, k, z):
    R = 2 * k + z - t
    r0 = 1 if R == 0 else 0
    z0 = 1 if z == 0 else 0
    tc = t if t <= 13 else 90 + (t % 4)
    if k == 0:
        return ("E0", tc, z0, r0)
    if t <= 1:
        return ("P01", tc, 1 if k == 1 else 0, k % 2, z0, r0)
    if k == 1:
        return ("F1", tc, zcls(z - (t - 1)), r0)
    if t % 2 == 0:
        kr = k - t
        if 2 <= k <= t - 2:
            return ("SC", tc, kcls(kr), zcls(z - w_of(t, k)), z0, r0)
        if k == t - 1:
            return ("FT", tc, zabscls(z), r0)
        return ("PE", tc, kcls(kr), z0, r0)
    kh = k - (t + 1) // 2
    if 2 <= k <= (t - 1) // 2:
        return ("SC", tc, kcls(kh), zcls(z - w_of(t, k)), z0, r0)
    if t % 4 == 1:
        return ("PO", tc, kcls(kh), zcls(z - (t - 1) // 2), z0, r0)
    return ("FA", tc, kcls(kh), zcls(z - (t + 1) // 2), z0, r0)

def sigF(cl):
    """claim value from the class tuple only."""
    Z = cl[0]
    if Z == "E0":
        return 0
    if Z == "P01":
        # ("P01", tc, k1, kpar, z0, r0)
        return cl[3]
    if Z == "F1":
        # ("F1", tc, zc, r0)
        zc = cl[2]
        if zc in (98, 97):
            return 0
        if zc < 0: return 0
        if zc == 0: return 2
        return 1
    if Z == "SC":
        # ("SC", tc, kc, zc, z0, r0)
        tc, kc, zc = cl[1], cl[2], cl[3]
        if tc >= 90:
            p4 = (tc - 90) % 4          # t == p4 (mod 4) for far classes
        else:
            p4 = tc % 4
        kv = kc if -12 <= kc <= 12 else (0 if kc == 98 else 1)
        if p4 in (0, 2):
            mp = kv & 1                 # t even: k%2 = krel%2
        elif p4 == 1:
            mp = (kv + 1) & 1           # t==1 mod 4: k%2 = (kh+1)%2
        else:
            mp = kv & 1                 # t==3 mod 4: k%2 = kh%2
        if zc == 99:
            return mp
        if zc == 98:
            return 2
        if zc == 97:
            return 0
        if zc <= 0:
            return 2 if (zc % 2) == 0 else 0
        return mp
    if Z == "FT":
        # ("FT", tc, zabs, r0)
        za = cl[2]
        if za <= 0: return 0
        if za == 1: return 2
        return 1
    if Z == "PE":
        # ("PE", tc, kc, z0, r0)
        kc = cl[2]
        return (kc if -12 <= kc <= 12 else (0 if kc == 98 else 1)) & 1
    if Z == "PO":
        # ("PO", tc, kc, zc, z0, r0)
        kc = cl[2]
        return (((kc if -12 <= kc <= 12 else (0 if kc == 98 else 1)) + 1) & 1)
    # FA: ("FA", tc, kc, zc, z0, r0)
    kc, zc = cl[2], cl[3]
    s = (kc if -12 <= kc <= 12 else (0 if kc == 98 else 1)) & 1
    if zc in (98, 97):
        return 1 ^ s
    if zc < 0:
        return 1 ^ s
    if zc == 0:
        return 2
    return s

# ---------------------------------------------------------------- oracle children

def child_values(t, k, z):
    """child VALUES mirroring engine moves on X=(1^k):
    R==0: engine TERMINAL (no moves);
    k>=1: remove one 1-token -> child (1^(k-1), z+1); k==1 -> EMPTY (0);
    flip z>=1 -> z-1 with value 1^child."""
    if 2 * k + z - t == 0:
        return []
    out = []
    if k >= 2:
        out.append(val(t, k - 1, z + 1))
    elif k == 1:
        out.append(0)                     # empty family
    if z >= 1:
        out.append(1 ^ val(t, k, z - 1))
    return out

def step(t, k, z):
    return val(t, k, z), mex(set(child_values(t, k, z)))

# ---------------------------------------------------------------- P0

def p0_engine_cross():
    BAD = 0
    t = 0
    for tt in range(0, 11):
        for k in range(0, 26):
            for z in range(max(0, tt - 2 * k), 51):
                t += 1
                if val(tt, k, z) != H(2 * k + z - tt, tuple([1] * k), z):
                    BAD += 1
                    if BAD <= 10: print(f"P0 BAD t={tt} k={k} z={z}")
    print(f"P0 claim-vs-engine cross: cells={t} BAD={BAD}")
    t = 0
    for R in range(0, 13):
        for w in range(0, 13):
            t += 1
            if H(R, (), w) != 0:
                BAD += 1
                if BAD <= 10: print(f"P0 empty BAD R={R} w={w}")
    print(f"P0 empty-family cross: cells={t} BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- witnesses

def tcands(tc):
    if tc <= 13:
        return [tc]
    p = tc - 90
    t0 = {0: 16, 1: 17, 2: 14, 3: 15}[p]
    return [t0 + 4 * i for i in range(12)]  # covers z0/r0 pins and minimal-t of deep classes

def krvals(kc):
    """k-coordinate values: exact, or far with the right direction/parity."""
    if -12 <= kc <= 12:
        return [kc]
    if kc == 98:
        return [14, 16, 28]      # far-above even / far-below even (negated by caller)
    return [13, 15, 25]

def zrvals(zc):
    if -12 <= zc <= 9:
        return [zc]
    if zc == 98:
        return [-14, -16, -28]
    if zc == 97:
        return [-13, -15, -25]
    return [10, 20, 35]

def zabsvals(zc):
    if zc <= 12:
        return [zc]
    return [13, 20, 35]

def gen_reps(cl):
    """constructive witnesses for one class tuple."""
    Z = cl[0]
    reps = []
    def try_cell(t, k, z):
        if k < 0 or z < 0 or 2 * k + z - t < 0:
            return
        if sig(t, k, z) != cl:
            return
        reps.append((t, k, z))
    if Z == "E0":
        _, tc, z0, r0 = cl
        for t in tcands(tc):
            if r0:
                zs = [t]                     # R = z - t = 0
            elif z0:
                zs = [0]
            else:
                zs = [1, 2, 5, 20]
            for z in zs:
                try_cell(t, 0, z)
    elif Z == "P01":
        _, tc, k1, kp, z0, r0 = cl
        ks = [1] if k1 else ([2, 4, 10] if kp == 0 else [3, 5, 11])
        zs = [0] if z0 else [1, 2, 5, 20]
        for t in (0, 1):
            if t != tc:
                continue
            for k in ks:
                for z in zs:
                    try_cell(t, k, z)
    elif Z == "F1":
        _, tc, zc, r0 = cl
        for t in tcands(tc):
            if t < 2:
                continue
            if r0:
                zs = [t - 2]
            else:
                zs = [zr + t - 1 for zr in zrvals(zc)]
            for z in zs:
                try_cell(t, 1, z)
    elif Z == "SC":
        _, tc, kc, zc, z0, r0 = cl
        for t in tcands(tc):
            if t < 2:
                continue
            if t % 2 == 0:
                kvs = [t + kr for kr in krvals(kc)] + [t - kr2 for kr2 in ([14, 16, 28] if kc == 98 else [13, 15, 25])] if kc in (98, 97) else [t + kc]
                # far-below: k = t + (negative even/odd)
                if kc in (98, 97):
                    kvs = [t - v for v in ([14, 16, 28] if kc == 98 else [13, 15, 25])]
                else:
                    kvs = [t + kc]
            else:
                if kc in (98, 97):
                    kvs = [(t + 1) // 2 - v for v in ([14, 16, 28] if kc == 98 else [13, 15, 25])]
                else:
                    kvs = [(t + 1) // 2 + kc]
            for k in kvs:
                if k < 2:
                    continue
                if r0:
                    zs = [t - 2 * k]
                elif z0:
                    zs = [0]
                else:
                    zs = [zr + w_of(t, k) for zr in zrvals(zc)]
                for z in zs:
                    try_cell(t, k, z)
    elif Z == "FT":
        _, tc, zc, r0 = cl
        for t in tcands(tc):
            if t < 4 or t % 2 != 0:
                continue
            for z in zabsvals(zc):
                try_cell(t, t - 1, z)
    elif Z == "PE":
        _, tc, kc, z0, r0 = cl
        for t in tcands(tc):
            if t < 2 or t % 2 != 0:
                continue
            if kc in (98, 97):
                kvs = [t + v for v in ([14, 16, 28] if kc == 98 else [13, 15, 25])]
            else:
                kvs = [t + kc]
            zs = [0] if z0 else [1, 2, 5, 20]
            for k in kvs:
                for z in zs:
                    try_cell(t, k, z)
    elif Z == "PO":
        _, tc, kc, zc, z0, r0 = cl
        for t in tcands(tc):
            if t < 5 or t % 4 != 1:
                continue
            if kc in (98, 97):
                kvs = [(t + 1) // 2 + v for v in ([14, 16, 28] if kc == 98 else [13, 15, 25])]
            else:
                kvs = [(t + 1) // 2 + kc]
            for k in kvs:
                if r0:
                    zs = [t - 2 * k]
                elif z0:
                    zs = [0]
                else:
                    zs = [zr + (t - 1) // 2 for zr in zrvals(zc)]
                for z in zs:
                    try_cell(t, k, z)
    elif Z == "FA":
        _, tc, kc, zc, z0, r0 = cl
        for t in tcands(tc):
            if t < 3 or t % 4 != 3:
                continue
            if kc in (98, 97):
                kvs = [(t + 1) // 2 + v for v in ([14, 16, 28] if kc == 98 else [13, 15, 25])]
            else:
                kvs = [(t + 1) // 2 + kc]
            for k in kvs:
                if r0:
                    zs = [t - 2 * k]
                elif z0:
                    zs = [0]
                else:
                    zs = [zr + (t + 1) // 2 for zr in zrvals(zc)]
                for z in zs:
                    try_cell(t, k, z)
    return reps

# ---------------------------------------------------------------- P3a/P3b/P3d

def all_classes():
    cls = []
    for tc in list(range(0, 14)) + [90, 91, 92, 93]:
        for z0 in (0, 1):
            for r0 in (0, 1):
                cls.append(("E0", tc, z0, r0))
    for tc in (0, 1):
        for k1 in (0, 1):
            for kp in (0, 1):
                for z0 in (0, 1):
                    for r0 in (0, 1):
                        cls.append(("P01", tc, k1, kp, z0, r0))
    for tc in list(range(2, 14)) + [90, 91, 92, 93]:
        for zc in list(range(-12, 10)) + [98, 97, 99]:
            for r0 in (0, 1):
                cls.append(("F1", tc, zc, r0))
    tc_sc = [t for t in range(2, 14)] + [90, 91, 92, 93]
    for tc in tc_sc:
        for kc in list(range(-12, 13)) + [98, 97]:
            for zc in list(range(-12, 10)) + [98, 97, 99]:
                for z0 in (0, 1):
                    for r0 in (0, 1):
                        cls.append(("SC", tc, kc, zc, z0, r0))
    for tc in [4, 6, 8, 10, 12, 90, 92]:
        for zc in list(range(0, 13)) + [98]:
            for r0 in (0, 1):
                cls.append(("FT", tc, zc, r0))
    for tc in [2, 4, 6, 8, 10, 12, 90, 92]:
        for kc in list(range(0, 13)) + [98, 97]:
            for z0 in (0, 1):
                for r0 in (0, 1):
                    cls.append(("PE", tc, kc, z0, r0))
    for tc in [5, 9, 13, 91]:
        for kc in list(range(0, 13)) + [98, 97]:
            for zc in list(range(-12, 10)) + [98, 97, 99]:
                for z0 in (0, 1):
                    for r0 in (0, 1):
                        cls.append(("PO", tc, kc, zc, z0, r0))
    for tc in [3, 7, 11, 93]:
        for kc in list(range(0, 13)) + [98, 97]:
            for zc in list(range(-12, 10)) + [98, 97, 99]:
                for z0 in (0, 1):
                    for r0 in (0, 1):
                        cls.append(("FA", tc, kc, zc, z0, r0))
    return cls

def scan_classes():
    BAD_det = 0
    BAD_eq = 0
    BAD_sigF = 0
    NW = 0
    SAT = 0
    UNSAT = 0
    WIT = 0
    satset = set()
    for cl in all_classes():
        NW += 1
        reps = gen_reps(cl)
        if not reps:
            UNSAT += 1
            continue
        SAT += 1
        WIT += len(reps)
        satset.add(cl)
        res = set()
        for (t, k, z) in reps:
            vals = tuple(child_values(t, k, z))
            cc, g = step(t, k, z)
            res.add((vals, cc, g))
            sf = sigF(cl)
            if sf != cc:
                BAD_sigF += 1
                if BAD_sigF <= 8:
                    print(f"P3b sigF MISMATCH class={cl} cell={(t,k,z)} sigF={sf} claim={cc}")
        if len(res) != 1:
            BAD_det += 1
            if BAD_det <= 10:
                print(f"P3a identity FAIL class={cl}: {sorted(res)[:3]}")
        else:
            vals, cc, g = res.pop()
            if cc != g:
                BAD_eq += 1
                if BAD_eq <= 10:
                    print(f"P3d equation FAIL class={cl}: claim={cc} mex={g}")
    print(f"P3a/P3b/P3d: classes={NW} satisfiable={SAT} unsatisfiable={UNSAT} witnesses={WIT}")
    print(f"P3a determination BAD={BAD_det}  P3b sigF BAD={BAD_sigF}  P3d equation BAD={BAD_eq}")
    return BAD_det + BAD_sigF + BAD_eq, satset

# ---------------------------------------------------------------- P3c

def p3c_window(t_lo, t_hi, k_hi, z_hi, label):
    BAD = 0
    TOT = 0
    classes = {}
    for t in range(t_lo, t_hi + 1):
        for k in range(0, k_hi + 1):
            for z in range(max(0, t - 2 * k), z_hi + 1):
                TOT += 1
                S = sig(t, k, z)
                opts = frozenset(child_values(t, k, z))
                cc, g = step(t, k, z)
                if cc != g:
                    BAD += 1
                    if BAD <= 10:
                        print(f"P3c BAD {label} t={t} k={k} z={z}: claim={cc} mex={g}")
                if S in classes:
                    if classes[S] != opts:
                        BAD += 1
                        if BAD <= 10:
                            print(f"P3c opts identity FAIL {label} class={S} at {(t,k,z)}")
                else:
                    classes[S] = opts
    print(f"P3c window {label}: cells={TOT} classes={len(classes)} BAD={BAD}")
    return BAD, set(classes.keys())

# ---------------------------------------------------------------- P3e

def p3e_base():
    BAD = 0
    t = 0
    for tt in range(0, 61):
        for k in range(0, tt // 2 + 1):
            z = tt - 2 * k
            t += 1
            if val(tt, k, z) != 0:
                BAD += 1
                if BAD <= 10: print(f"P3e R=0 claim nonzero t={tt} k={k}")
            if H(0, tuple([1] * k), z) != 0:
                BAD += 1
                if BAD <= 10: print(f"P3e R=0 engine nonzero t={tt} k={k}")
    print(f"P3e R=0 bases: cells={t} BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- main

def main():
    print("=== x3: independent proof of K3717 (A_t slice family master theorem) ===")
    total = 0
    total += p0_engine_cross()
    bad_scan, satset = scan_classes()
    total += bad_scan
    bad1, cls1 = p3c_window(0, 13, 60, 100, "W1 t in [0,13] k<=60 z<=100")
    bad2, cls2 = p3c_window(14, 61, 90, 160, "W2 t in [14,61] k<=90 z<=160")
    total += bad1 + bad2
    total += p3e_base()
    u = cls1 | cls2
    ok_sub = (cls1 <= satset) and (cls2 <= satset)
    ok_sat = (u == satset)
    print(f"saturation: W1<=SAT: {cls1 <= satset}; W2<=SAT: {cls2 <= satset}; (W1 u W2)==SAT: {ok_sat} ({len(u)} vs {len(satset)})")
    if not ok_sub or not ok_sat:
        missing = satset - u
        extra = u - satset
        total += 1
        print(f"  SAT - windows missing: {sorted(missing)[:8]}")
        print(f"  windows - SAT extra: {sorted(extra)[:8]}")
    print(f"TOTAL BAD={total}")
    print("X3 ALL PASS" if total == 0 else "X3 FAIL")
    return total

if __name__ == "__main__":
    main()

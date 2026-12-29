#!/usr/bin/env python3
"""x3_prove_sg.py - INDEPENDENT proof of K3716 (single-token slice family
S_c master theorem, uniform in c), with a DIFFERENT proof shape from the
authors' kit:

  authors (cm7-slicesgeneral-2230z): symbolic parity-case enumeration
    uniform in c (42 identities over row-type x z-region x parity) +
    representative instantiation checks + numeric closure grids.
  this kit (x3): R STRONG INDUCTION + a finite TWO-ZONE SIGNATURE CLASS
    SYSTEM + per-class determination of every child value + window
    saturation + CONSTRUCTIVE coverage of the full class space.
    No symbolic case tables; the case structure is discovered by the
    class scan itself.

Structural observation: the claim has two anchor structures -
  echo rows (m <= c) branch on z vs w = c-1+(m%2)   -> anchored at c,
  FIT rows  (m >= c+1, c odd) branch on z vs m      -> anchored at m.
With m-c unbounded no single flat coordinate classes both, so the class
system splits into two zones:
  Zone E (m <= c): classes over (cpar, mrel=m-c, zrel=z-c+1, m1, z0)
  Zone F (m >= c+1): classes over (cpar, mrel=m-c, zrelM=z-m, m1, z0)
Zone E is closed under children; Zone F's mrel=1 row crosses to Zone E
(determined: child zrel = zrelM+mrel). m=1 (A-child = empty family) and
z=0 (no B move) are explicit flags.

Pieces:
  P0  engine cross of the claim (moderate window) + empty-family lemma.
  P3a determination: child values are parent-class determined (multi reps).
  P3b claim-from-classes consistency (sigF == claim) at every witness.
  P3c window saturation: per-class opts identity + mex == claim.
  P3d constructive coverage of the full two-zone class space.
  P3e base: all R=0 cells (m+z=c, 1<=m<=c) have claim 0 = engine terminal.

Oracle: my own re-implementation of the claim from the K3716 statement only.
Domain: c>=0, m>=1, z>=0, R=m+z-c>=0.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H  # used ONLY by P0 (engine cross); the proof is oracle-only

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------------------------------------------------------------- claim (oracle)

def val(c, m, z):
    if m <= c:
        w = c - 1 + (m % 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return m % 2
    if c % 2 == 1:
        s = m % 2
        if z < m:
            return 1 ^ s
        if z == m:
            return 2
        return s
    return m % 2

# ---------------------------------------------------------------- two-zone signature

def cls_rel(r, lo, hi):
    """clamp r into [lo..hi] exact; far classes carry parity when needed."""
    if lo <= r <= hi:
        return r
    return None

def mrelclsE(mrel):
    if -12 <= mrel <= 0:
        return mrel
    return 98 if (mrel % 2) == 0 else 97   # far-below even/odd

def zrelclsE(zrel):
    if -12 <= zrel <= 9:
        return zrel
    if zrel <= -13:
        return 98 if (zrel % 2) == 0 else 97
    return 99                            # far-above: tail only, no parity needed

def mrelclsF(mrel):
    if 1 <= mrel <= 12:
        return mrel
    return 98 if (mrel % 2) == 0 else 97   # far-above even/odd

def zrelclsF(zrelM):
    if -12 <= zrelM <= 9:
        return zrelM
    if zrelM <= -13:
        # far-below: the mrel=1 A-child crosses to Zone E with child
        # zrel = zrelM+1, whose echo prefix value depends on zrelM PARITY,
        # so far-below must carry parity.
        return 98 if (zrelM % 2) == 0 else 97
    return 99                              # far-above: suffix only

def zone(c, m):
    return "E" if m <= c else "F"

def sig(c, m, z):
    Z = zone(c, m)
    if Z == "E":
        R = m + z - c
        return ("E", c % 2, mrelclsE(m - c), zrelclsE(z - c + 1),
                1 if m == 1 else 0, 1 if z == 0 else 0,
                1 if R == 0 else 0, 1 if R == 1 else 0)
    return ("F", c % 2, mrelclsF(m - c), zrelclsF(z - m),
            1 if m == 1 else 0, 1 if z == 0 else 0)

def sigF(Z, CP, MR, ZR, M1, Z0, R0=0, R1=0):
    """claim value from classes only."""
    if Z == "E":
        if R0:
            return 0                          # R=0: engine terminal, claim 0 (P3e)
        mp = (CP + (MR if -12 <= MR <= 0 else (0 if MR == 98 else 1))) & 1
        # echo: z vs w = c-1+mp  <=>  zrel vs mp ; zrel = ZR (exact) or far
        if ZR == 99:
            return mp                      # z > w tail
        if ZR == 98 or ZR == 97:
            zr = 0 if ZR == 98 else 1      # far-below: z < w, parity = class parity
            return 2 if (zr - mp) % 2 == 0 else 0
        # exact zrel
        if ZR <= mp:
            return 2 if (ZR - mp) % 2 == 0 else 0
        return mp
    # Zone F
    mp = (CP + (MR if 1 <= MR <= 12 else (0 if MR == 98 else 1))) & 1
    if CP == 0:
        return mp                          # dead: pure parity
    # alive FIT: z vs m <=> zrelM vs 0
    if ZR == 98 or ZR == 97:
        return 1 ^ mp                      # z < m (prefix; class parity is for children)
    if ZR == 99:
        return mp                          # z > m
    if ZR < 0:
        return 1 ^ mp
    if ZR == 0:
        return 2
    return mp

# ---------------------------------------------------------------- oracle children

def child_values(c, m, z):
    """child VALUES mirroring engine moves on X=(m,):
    R==0: engine TERMINAL (no moves);
    m>=2: decrement (z same); m==1: removal -> EMPTY (value 0); flip z>=1."""
    if m + z - c == 0:
        return []
    out = []
    if m >= 2:
        out.append(val(c, m - 1, z))
    else:
        out.append(0)                     # empty family
    if z >= 1:
        out.append(1 ^ val(c, m, z - 1))
    return out

def step(c, m, z):
    return val(c, m, z), mex(set(child_values(c, m, z)))

# ---------------------------------------------------------------- P0

def p0_engine_cross():
    BAD = 0
    t = 0
    for c in range(0, 11):
        for m in range(1, 31):
            for z in range(max(0, c - m), 61):
                t += 1
                if val(c, m, z) != H(m + z - c, (m,), z):
                    BAD += 1
                    if BAD <= 10: print(f"P0 BAD c={c} m={m} z={z}")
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

# ---------------------------------------------------------------- witness generation

def zoneE_reps(CP, MR, ZR, M1, Z0, R0=0, R1=0):
    """(c, m, z) witnesses of a Zone-E class.
    R = c+mrel+zrel-1 within the class, so R=0 and R=1 each pin c exactly;
    r0=r1=0 classes have R>=2 (children never terminal)."""
    reps = []
    def try_cell(c, mrel, zrel):
        m = c + mrel
        z = zrel + c - 1
        if m < 1 or z < 0 or m + z - c < 0:
            return
        if m != 1 and M1:
            return
        if m == 1 and not M1:
            return
        if (z == 0) != (Z0 == 1):
            return
        if sig(c, m, z) != ("E", CP, MR, ZR, M1, Z0, R0, R1):
            return
        reps.append((c, m, z))
    # zrel candidates (exact value, or far values with the right class)
    if ZR == 98:
        zrels = [-14, -16, -28, -40]
    elif ZR == 97:
        zrels = [-15, -25, -35, -45]
    elif ZR == 99:
        zrels = [10, 20, 35]
    else:
        zrels = [ZR]
    # mrel candidates
    if MR in (98, 97):
        mrels = [-14 - 2 * i for i in range(4)] if MR == 98 else [-13 - 2 * i for i in range(4)]
    else:
        mrels = [MR]
    for mrel in mrels:
        for zrel in zrels:
            # c candidates: satisfy m>=1, z>=0, R>=0 (and m==1 / z==0 pins)
            clo = max(0, 1 - mrel, 1 - zrel, 1 - mrel - zrel)
            cs = []
            if R0:
                cs = [1 - mrel - zrel]      # R=0 pins c
            elif R1:
                cs = [2 - mrel - zrel]      # R=1 pins c
            elif M1:
                cs = [1 - mrel]
            elif Z0:
                cs = [zrel + 1]            # z=0 <=> zrel = c-1 <=> c = zrel+1
            else:
                c0 = clo if (clo % 2) == CP else clo + 1
                cs = [c0, c0 + 2, c0 + 16]
            for c in cs:
                if c < 0 or (c % 2) != CP:
                    continue
                try_cell(c, mrel, zrel)
    return reps

def zoneF_reps(CP, MR, ZR, M1, Z0):
    """(c, m, z) witnesses of a Zone-F class. zrelM = z-m."""
    reps = []
    def try_cell(c, mrel, zrelM):
        m = c + mrel
        z = zrelM + m
        if m < 1 or z < 0 or m + z - c < 0:
            return
        if (m == 1) != (M1 == 1):
            return
        if (z == 0) != (Z0 == 1):
            return
        if sig(c, m, z) != ("F", CP, MR, ZR, M1, Z0):
            return
        reps.append((c, m, z))
    if ZR == 98:
        zrelMs = [-14, -16, -28, -40]
    elif ZR == 97:
        zrelMs = [-15, -25, -35, -45]
    elif ZR == 99:
        zrelMs = [10, 20, 35]
    else:
        zrelMs = [ZR]
    if MR in (98, 97):
        mrels = [14 + 2 * i for i in range(4)] if MR == 98 else [13 + 2 * i for i in range(4)]
    else:
        mrels = [MR]
    for mrel in mrels:
        for zrelM in zrelMs:
            # constraints: m = c+mrel >= 1; z = zrelM+m >= 0; R = c+2*mrel+zrelM >= 0
            clo = max(0, 1 - mrel, -mrel - zrelM, -2 * mrel - zrelM)
            cs = []
            if M1:
                cs = [1 - mrel]
            elif Z0:
                # z=0 <=> zrelM = -m <=> c = -zrelM - mrel
                cs = [-zrelM - mrel]
            else:
                c0 = clo if (clo % 2) == CP else clo + 1
                cs = [c0, c0 + 2, c0 + 16]
            for c in cs:
                if c < 0 or (c % 2) != CP:
                    continue
                try_cell(c, mrel, zrelM)
    return reps

# ---------------------------------------------------------------- P3a/P3b/P3d

def scan_classes():
    BAD_det = 0
    BAD_eq = 0
    BAD_sigF = 0
    NW = 0
    SAT = 0
    UNSAT = 0
    WIT = 0
    satset = set()
    for CP in (0, 1):
        for MR in list(range(-12, 1)) + [98, 97]:
            for ZR in list(range(-12, 10)) + [98, 97, 99]:
                for M1 in (0, 1):
                    for Z0 in (0, 1):
                      for R0 in (0, 1):
                        for R1 in (0, 1):
                            if R0 and R1:
                                continue
                            NW += 1
                            reps = zoneE_reps(CP, MR, ZR, M1, Z0, R0, R1)
                            if not reps:
                                UNSAT += 1
                                continue
                            SAT += 1
                            WIT += len(reps)
                            satset.add(("E", CP, MR, ZR, M1, Z0, R0, R1))
                            res = set()
                            for (c, m, z) in reps:
                                vals = tuple(child_values(c, m, z))
                                cc, g = step(c, m, z)
                                res.add((vals, cc, g))
                                if sigF("E", CP, MR, ZR, M1, Z0, R0, R1) != cc:
                                    BAD_sigF += 1
                                    if BAD_sigF <= 5:
                                        print(f"P3b sigF MISMATCH E class={(CP,MR,ZR,M1,Z0,R0,R1)} cell={(c,m,z)}")
                            if len(res) != 1:
                                BAD_det += 1
                                if BAD_det <= 10:
                                    print(f"P3a identity FAIL E class={(CP,MR,ZR,M1,Z0,R0,R1)}: {res}")
                            else:
                                vals, cc, g = res.pop()
                                if cc != g:
                                    BAD_eq += 1
                                    if BAD_eq <= 10:
                                        print(f"P3d equation FAIL E class={(CP,MR,ZR,M1,Z0,R0,R1)}: claim={cc} mex={g}")
    for CP in (0, 1):
        for MR in list(range(1, 13)) + [98, 97]:
            for ZR in list(range(-12, 10)) + [98, 97, 99]:
                for M1 in (0, 1):
                    for Z0 in (0, 1):
                        NW += 1
                        reps = zoneF_reps(CP, MR, ZR, M1, Z0)
                        if not reps:
                            UNSAT += 1
                            continue
                        SAT += 1
                        WIT += len(reps)
                        satset.add(("F", CP, MR, ZR, M1, Z0))
                        res = set()
                        for (c, m, z) in reps:
                            vals = tuple(child_values(c, m, z))
                            cc, g = step(c, m, z)
                            res.add((vals, cc, g))
                            if sigF("F", CP, MR, ZR, M1, Z0) != cc:
                                BAD_sigF += 1
                                if BAD_sigF <= 5:
                                    print(f"P3b sigF MISMATCH F class={(CP,MR,ZR,M1,Z0)} cell={(c,m,z)}")
                        if len(res) != 1:
                            BAD_det += 1
                            if BAD_det <= 10:
                                print(f"P3a identity FAIL F class={(CP,MR,ZR,M1,Z0)}: {res}")
                        else:
                            vals, cc, g = res.pop()
                            if cc != g:
                                BAD_eq += 1
                                if BAD_eq <= 10:
                                    print(f"P3d equation FAIL F class={(CP,MR,ZR,M1,Z0)}: claim={cc} mex={g}")
    print(f"P3a/P3b/P3d: classes={NW} satisfiable={SAT} unsatisfiable={UNSAT} witnesses={WIT}")
    print(f"P3a determination BAD={BAD_det}  P3b sigF BAD={BAD_sigF}  P3d equation BAD={BAD_eq}")
    return BAD_det + BAD_sigF + BAD_eq, satset

# ---------------------------------------------------------------- P3c

def p3c_window(c_lo, c_hi, m_hi, z_hi, label):
    BAD = 0
    TOT = 0
    classes = {}
    for c in range(c_lo, c_hi + 1):
        for m in range(1, m_hi + 1):
            for z in range(max(0, c - m), z_hi + 1):
                TOT += 1
                S = sig(c, m, z)
                opts = frozenset(child_values(c, m, z))
                cc, g = step(c, m, z)
                if cc != g:
                    BAD += 1
                    if BAD <= 10:
                        print(f"P3c BAD {label} c={c} m={m} z={z}: claim={cc} mex={g}")
                if S in classes:
                    if classes[S] != opts:
                        BAD += 1
                        if BAD <= 10:
                            print(f"P3c opts identity FAIL {label} class={S} at {(c,m,z)}")
                else:
                    classes[S] = opts
    print(f"P3c window {label}: cells={TOT} classes={len(classes)} BAD={BAD}")
    return BAD, set(classes.keys())

# ---------------------------------------------------------------- P3e

def p3e_base():
    BAD = 0
    t = 0
    for c in range(0, 41):
        for m in range(1, c + 1):
            z = c - m
            t += 1
            if val(c, m, z) != 0:
                BAD += 1
                if BAD <= 10: print(f"P3e R=0 claim nonzero c={c} m={m}")
            if H(0, (m,), z) != 0:
                BAD += 1
                if BAD <= 10: print(f"P3e R=0 engine nonzero c={c} m={m}")
    print(f"P3e R=0 bases: cells={t} BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- main

def main():
    print("=== x3: independent proof of K3716 (S_c slice family master theorem) ===")
    total = 0
    total += p0_engine_cross()
    bad_scan, satset = scan_classes()
    total += bad_scan
    bad1, cls1 = p3c_window(0, 12, 50, 80, "W1 c in [0,12] m<=50 z<=80")
    bad2, cls2 = p3c_window(13, 40, 70, 100, "W2 c in [13,40] m<=70 z<=100")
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

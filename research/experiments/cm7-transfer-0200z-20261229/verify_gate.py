#!/usr/bin/env python3
"""verify_gate.py - FORMAL VERIFICATION SUITE for the anti-diagonal transfer
gate analysis (K3733).  Modes: GATE / DELTA / CLOSURE / PURE / FIT.

Engine semantics (from source, pin 447f639d): stone removal from pile
x >= 2 keeps z; removing a 1-pile increments z; z-hand move is
1 ^ H(R-1, X, z-1); every move decrements R.

CLAIMS:
(GATE) gate(R',k,z) fails iff  [z=0 and R' in {2,3}] or
       [z odd and R'=z+1 and z <= k-2-(k%2==0)] or
       [k odd and z=k-1 and R'=k].
(DELTA) lens t = k+2j+z-R: direct value-transfer failures never occur at
       t >= k-1 (delta <= 1); i.e. anti-diagonal VALUE transfer holds for
       m+b <= t+1.  (In K3732 terms: the strict zone.)
(CLOSURE) every direct transfer-all failure is gate-reachable (necessary
       condition of the structural theorem; the closure over-predicts due
       to mex-coincidences, which is expected).
(PURE)  PURE-ness (death structure) transfers exactly in the K3732 zone
       k <= t+2 for t=3(4) (LAW-D): is_pure(m,b,j) == is_pure(k-1,1,j).
(FIT)   FIT floor transfers for k <= t+1 for t=1(4) (LAW-F strict zone).
Engine pin 447f639d.  EMPIRICAL + structural, finite window, no universal
claim, no 11x11 claim."""
import sys
sys.setrecursionlimit(3000000)
from engine import H


def mex(vals):
    s = set(vals)
    g = 0
    while g in s:
        g += 1
    return g


def gate_fails(Rp, k, z):
    a = H(Rp, (k - 2, 1), z)
    opts = [a]
    if z >= 1:
        opts.append(1 ^ H(Rp, (k - 1, 1), z - 1))
    s = H(Rp, (k - 1,), z + 1)
    return s == mex(opts)


def gate_pred(Rp, k, z):
    if z == 0:
        return Rp in (2, 3)
    if z % 2 == 1:
        return Rp == z + 1 and z <= k - 2 - (1 if k % 2 == 0 else 0)
    if k % 2 == 1 and z == k - 1:
        return Rp == k
    return False


def rowvals(m, b, j, zmax, t):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - t
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
    return vals


def is_pure(m, b, j, vals):
    sg = (m + b + j) % 2
    return all(v == sg for v in vals.values())


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "GATE"
    if which == "GATE":
        kmax, zmax, Rpmax = 40, 40, 80
        bad = 0
        chk = 0
        for k in range(4, kmax + 1):
            for z in range(0, zmax + 1):
                for Rp in range(0, Rpmax + 1):
                    chk += 1
                    if gate_fails(Rp, k, z) != gate_pred(Rp, k, z):
                        bad += 1
                        if bad <= 20:
                            print(f"  GATE-BAD k={k} z={z} Rp={Rp}: "
                                  f"actual={gate_fails(Rp, k, z)} pred={gate_pred(Rp, k, z)}")
        print(f"[GATE] k<={kmax} z<={zmax} R'<={Rpmax}: {chk} pts BAD={bad} -> "
              f"{'ALL PASS' if bad == 0 else 'FAILED'}")
    elif which == "DELTA":
        Rmax, Kmax, Jmax, Zmax = 40, 26, 10, 26
        bad = 0
        chk = 0
        strict_ok = 0
        for R in range(0, Rmax + 1):
            for k in range(4, Kmax + 1):
                for j in range(0, Jmax + 1):
                    for z in range(0, Zmax + 1):
                        t = k + 2 * j + z - R
                        for b in range(2, k // 2 + 1):
                            m = k - b
                            if m < b:
                                continue
                            v1 = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
                            v2 = H(R, tuple(sorted((k - 1, 1) + (1,) * j, reverse=True)), z)
                            chk += 1
                            if v1 != v2:
                                if t >= k - 1:
                                    bad += 1
                                    if bad <= 20:
                                        print(f"  DELTA-BAD R={R} k={k} m={m} b={b} j={j} z={z} "
                                              f"t={t}: {v1} != {v2}")
                                elif t == k - 2:
                                    strict_ok += 1
        print(f"[DELTA] R<={Rmax} k<={Kmax} j<={Jmax} z<={Zmax}: {chk} cells, "
              f"failures at t>=k-1: {bad}, at t==k-2 (boundary, expected): {strict_ok} -> "
              f"{'ALL PASS' if bad == 0 else 'FAILED'}")
    elif which == "CLOSURE":
        Rmax, Kmax, Jmax, Zmax = 34, 22, 8, 22
        direct = set()
        for R in range(0, Rmax + 1):
            for k in range(4, Kmax + 1):
                for j in range(0, Jmax + 1):
                    for z in range(0, Zmax + 1):
                        anyfail = False
                        for b in range(2, k // 2 + 1):
                            m = k - b
                            if m < b:
                                continue
                            v1 = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
                            v2 = H(R, tuple(sorted((k - 1, 1) + (1,) * j, reverse=True)), z)
                            if v1 != v2:
                                anyfail = True
                                break
                        if anyfail:
                            direct.add((R, k, j, z))
        clos = set()
        frontier = []
        for k in range(4, Kmax + 1):
            for z in range(0, Zmax + 1):
                for Rp in range(0, Rmax):
                    if gate_fails(Rp, k, z):
                        p = (Rp + 1, k, 0, z)
                        if p[0] <= Rmax:
                            frontier.append(p)
        clos.update(frontier)
        while frontier:
            nxt = []
            for (R, k, j, z) in frontier:
                for p in ((R + 1, k + 1, j, z), (R + 1, k, j + 1, z - 1), (R + 1, k, j, z + 1)):
                    if p[0] > Rmax or p[1] > Kmax or p[2] > Jmax or p[3] > Zmax or p[3] < 0:
                        continue
                    if p not in clos:
                        clos.add(p)
                        nxt.append(p)
            frontier = nxt
        d_not_c = sorted(direct - clos)
        print(f"[CLOSURE] R<={Rmax} k<={Kmax} j<={Jmax} z<={Zmax}: direct={len(direct)} "
              f"closure={len(clos)} direct-not-reachable={len(d_not_c)} -> "
              f"{'ALL PASS (every failure gate-explained)' if not d_not_c else 'FAILED'}")
        if d_not_c:
            print(f"  first: {d_not_c[:10]}")
    elif which == "PURE":
        zmax, jcap = 40, 14
        for t in (7, 11, 13, 15):
            zone_bad = 0
            out_first = []
            chk = 0
            for k in range(4, t + 12):
                for b in range(2, k // 2 + 1):
                    m = k - b
                    if m < b:
                        continue
                    for j in range(0, jcap + 1):
                        v1 = rowvals(m, b, j, zmax, t)
                        v2 = rowvals(k - 1, 1, j, zmax, t)
                        if not v1 or not v2:
                            continue
                        p1 = is_pure(m, b, j, v1)
                        p2 = is_pure(k - 1, 1, j, v2)
                        if k <= t + 2:
                            chk += 1
                            if p1 != p2:
                                zone_bad += 1
                                if len(out_first) < 5:
                                    out_first.append((k, m, b, j, p1, p2))
            print(f"[PURE] t={t}: zone(k<=t+2) {chk} checks BAD={zone_bad} "
                  f"{'ALL PASS' if zone_bad == 0 else 'FAILED'} {out_first[:3]}")
    elif which == "FIT":
        zmax = 40

        def fit_head(vals, sg):
            f = None
            for z, v in vals.items():
                if v == 2:
                    if f is not None:
                        return None
                    f = z
            if f is None:
                return None
            for z, v in vals.items():
                if z < f and v != (1 ^ sg):
                    return None
                if z > f and v != sg:
                    return None
            return f

        def ref_floor(t, mp):
            s = t + 1
            if mp > t + 1:
                return None
            if mp % 2 == 0:
                return s // 2 - 2 * ((mp + 1) // 4)
            if mp % 4 == 1:
                return (s - mp + 3) // 2
            return (s - mp + 1) // 2

        for t in (5, 9, 13, 17):
            strict_bad = 0
            bnd = 0
            chk = 0
            for k in range(4, t + 8):
                for b in range(2, k // 2 + 1):
                    m = k - b
                    if m < b:
                        continue
                    heads1 = []
                    heads2 = []
                    ok = True
                    for j in (24, 26):
                        v1 = rowvals(m, b, j, zmax, t)
                        v2 = rowvals(k - 1, 1, j, zmax, t)
                        sg = (k + j) % 2
                        h1 = fit_head(v1, sg)
                        h2 = fit_head(v2, sg)
                        heads1.append(h1)
                        heads2.append(h2)
                    if None in heads1 or None in heads2:
                        continue
                    if heads1[0] != heads1[1] or heads2[0] != heads2[1]:
                        continue
                    f1, f2 = heads1[0], heads2[0]
                    rf = ref_floor(t, k - 1)
                    if k <= t + 1:
                        chk += 1
                        if not (f1 == f2 == rf):
                            strict_bad += 1
                            if strict_bad <= 5:
                                print(f"  FIT-BAD t={t} k={k} m={m} b={b}: f1={f1} f2={f2} rf={rf}")
                    elif k == t + 2:
                        bnd += 1
            print(f"[FIT] t={t}: strict zone(k<=t+1) {chk} rows BAD={strict_bad} "
                  f"(boundary k=t+2 rows seen: {bnd}) "
                  f"{'ALL PASS' if strict_bad == 0 else 'FAILED'}")
    else:
        print("modes: GATE DELTA CLOSURE PURE FIT")
        sys.exit(1)


if __name__ == "__main__":
    main()

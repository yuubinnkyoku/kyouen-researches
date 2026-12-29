#!/usr/bin/env python3
"""verify_line_family.py - CORRECTED j_max / floor laws for the K3719 line family
(m,b,1^j), all b>=1, replacing the refuted K3719 j_max formula (K3730).

Cell: H(m+b+2j+z-t, (m,b,1^j), z), line c=j-t, m>=b>=1, t odd.
Band: m <= b+t+1 (m=b+t+2 and beyond: ALL-PURE, both parities).

LAW-D (t = 3 mod 4): every row dies. Death index (last non-PURE column):
  jm(t,b,m) = min( REF_JM(t, m+b-1), max(t-1, floor((m+b+t-3)/2)
                  - max(0, max(m,b)-t-1)) )
  REF_JM(t, m') = jm of the b=1 row m' (K3728 even / K3731 odd, line coords
  jm_T - 1), defined for m' <= t+1, +infinity beyond.
  Dead tail: columns j > jm are PURE with value (m+b+j)%2.

LAW-F (t = 1 mod 4): no row ever dies (through the cap). Each row stabilizes
  to FIT@f (values (1^sg)@z<f, 2@z=f, sg@z>f, sg=(m+b+j)%2) with
  f(t,b,m) = max( REF_F(t, m+b-1), (m+b+t+1-2t) - 2*max(0, max(m,b)-t) )
           = max( REF_F(t, m+b-1), (m+b-t+1) - 2*max(0, max(m,b)-t) )
  REF_F(t, m') = b=1 floor (K3728 W2 even / K3731 odd), m' <= t+1, -inf beyond.

Engine pin 447f639d. t=7,11 / 5,9 are the fitting grids; t=15,19 (death) and
t=13 (floor) are HOLDOUTS.
"""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def rowvals(b, m, j, zmax, t):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - t
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
    return vals

def is_pure(b, m, j, vals):
    sg = (m + b + j) % 2
    return all(v == sg for v in vals.values())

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

def ref_jm(t, mp):
    """b=1 death index in line coords (jm_T - 1); s=t+1 = 0 mod 4."""
    s = t + 1
    if mp > t + 1:
        return None  # out of b=1 band -> +inf
    if mp % 2 == 0:
        jmT = s // 2 + 2 * ((mp + 1) // 4) - (1 if mp == s else 0)
    else:
        jmT = (s + mp) // 2 - (1 if mp % 4 == 1 else 0)
    return jmT - 1

def ref_floor(t, mp):
    """b=1 FIT floor; s=t+1 = 2 mod 4 (K3728 W2 even / K3731 odd)."""
    s = t + 1
    if mp > t + 1:
        return None  # -inf
    if mp % 2 == 0:
        return s // 2 - 2 * ((mp + 1) // 4)
    if mp % 4 == 1:
        return (s - mp + 3) // 2
    return (s - mp + 1) // 2

def law_jm(t, b, m):
    k = m + b
    r = ref_jm(t, k - 1)
    second = max(t - 1, (k + t - 3) // 2 - max(0, max(m, b) - t - 1))
    if r is None:
        return second
    return min(r, second)

def law_floor(t, b, m):
    k = m + b
    r = ref_floor(t, k - 1)
    second = (k - t + 1) - 2 * max(0, max(m, b) - t)
    if r is None:
        return second
    return max(r, second)

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "D1"
    zmax = 50
    if which == "D1":
        ts = [7, 11, 15]
    elif which == "D2":
        ts = [19]
    elif which == "F1":
        ts = [5, 9]
    else:
        ts = [13, 17]
    total_bad = 0
    total_rows = 0
    for t in ts:
        bmax = 6 if t <= 15 else 4
        jcap = min(30, t + 11)
        pure_run = 5
        bad = 0
        rows = 0
        for b in range(1, bmax + 1):
            for m in range(b, b + t + 2):
                rows += 1
                # band check: m = b+t+2 must be ALL-PURE for j=0..8
                if m == b + t + 2:
                    allpure = all(is_pure(b, m, j, rowvals(b, m, j, min(zmax, 30), t)) for j in range(0, 9))
                    if not allpure:
                        bad += 1
                        print(f"  BAND-BAD t={t} b={b} m={m}: not all-pure")
                    continue
                pred = law_jm(t, b, m) if t % 4 == 3 else None
                if t % 4 == 3:
                    # find actual jm
                    jm = None
                    streak = 0
                    for j in range(0, jcap + 1):
                        vals = rowvals(b, m, j, zmax, t)
                        if not vals:
                            continue
                        if is_pure(b, m, j, vals):
                            streak += 1
                        else:
                            jm = j
                            streak = 0
                        if streak >= pure_run and jm is not None:
                            break
                    if jm is None or streak < pure_run:
                        bad += 1
                        print(f"  t={t} b={b} m={m}: NO DEATH through jcap={jcap} (pred jm={pred})")
                        continue
                    if jm != pred:
                        bad += 1
                        print(f"  JM-BAD t={t} b={b} m={m}: actual={jm} pred={pred}")
                    # dead tail check well beyond jm
                    jfar = min(jm + 6, jcap)
                    if jfar > jm:
                        vals = rowvals(b, m, jfar, zmax, t)
                        if not is_pure(b, m, jfar, vals):
                            bad += 1
                            print(f"  TAIL-BAD t={t} b={b} m={m} j={jfar}")
                else:
                    # t = 1 mod 4: alive through cap + FIT floor law
                    alive = False
                    for j in range(jcap - 2, jcap + 1):
                        vals = rowvals(b, m, j, zmax, t)
                        if vals and not is_pure(b, m, j, vals):
                            alive = True
                            break
                    if not alive:
                        bad += 1
                        print(f"  ALIVE-BAD t={t} b={b} m={m}: pure at jcap={jcap}")
                        continue
                    pred_f = law_floor(t, b, m)
                    heads = []
                    for j in (jcap - 6, jcap - 4):
                        vals = rowvals(b, m, j, zmax, t)
                        sg = (m + b + j) % 2
                        h = fit_head(vals, sg)
                        heads.append(h)
                    if heads[0] is None or heads[0] != heads[1]:
                        bad += 1
                        print(f"  FIT-BAD t={t} b={b} m={m}: heads {heads} (pred f={pred_f})")
                    elif heads[0] != pred_f:
                        bad += 1
                        print(f"  FLOOR-BAD t={t} b={b} m={m}: actual={heads[0]} pred={pred_f}")
        total_bad += bad
        total_rows += rows
        print(f"[{which}] t={t}: {rows} rows, BAD={bad}")
    print(f"[{which}] TOTAL rows={total_rows} BAD={total_bad} -> {'ALL PASS' if total_bad == 0 else 'FAILED'}")

if __name__ == "__main__":
    main()

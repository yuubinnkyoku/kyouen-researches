#!/usr/bin/env python3
"""verify_k3719_corrigendum.py - K3719 (line classifier t=5,7,9) corrigendum evidence.

Uses K3719's EXACT prediction code (replicated from its verify_odd_lines.py).
Claims demonstrated:
 [C1] t=1(mod 4) (t=5,9,13): K3719 j_max predictions are violated -- rows are
      ALIVE (non-PURE) at line j = jm_pred+1..+3 and through jcap, with stable
      positive head floors. Only the (b,m)=(1,2) 'alive forever' case was right.
 [C2] z0 (head at j=0) formula SURVIVES for t=5,9,13 (no corrigendum needed).
 [C3] Verifier hole A: m=1 never checked (range starts at 2). The band claim
      'outside band -> PURE' is FALSE at (b,m)=(1,1) for t=5,9,13 (alive columns).
 [C4] Verifier hole B: 'jm_actual < jcap' skip: rows alive to the cap pass
      vacuously. Replicating their loop for t=5 gives BAD=0, but the corrected
      check (jm_pred < jcap and alive to cap -> violation) flags them.
 [C5] t=11 extrapolation failure (t=3 mod 4!): j_max formula fails at
      b=1, m in {8,10,12} -- so the formula is NOT uniform in t even in the
      t=3(mod 4) class; it was effectively fitted at t=7 only.
 [C6] t=7 (K3713 scope) re-verified: all j_max/z0 predictions still PASS.
Engine pin 447f639d. T_s(m,j',z) := H(m+2j'+z-s,(m,1^j'),z); line j = T j'-1.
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

def max2z(vals):
    best = None
    for z, v in vals.items():
        if v == 2 and (best is None or z > best):
            best = z
    return best

def k3719_pred(t, b, m):
    """K3719's exact z0/jm prediction (line coords). jm None = alive forever."""
    cand = (b + t) - abs(m - t)
    z0 = cand if cand >= t - 1 else (t - 1) + ((b + m) % 2)
    if (b, m) == (1, 2):
        return z0, ((t - 1) // 2 if t % 4 == 3 else None)
    if m < t and z0 == t - 1:
        return z0, (t + 1) // 2
    if m <= t:
        return z0, z0 // 2 + 2
    return z0, z0 // 2 + 3

def main():
    ZMAX = 70
    print("verify_k3719_corrigendum (pin 447f639d)")
    print()

    # [C1]+[C2] t = 1 mod 4
    print("[C1] t=1(4): j_max violations (rows alive beyond predicted death)")
    viol = 0; z0bad = 0; checked = 0
    for t in (5, 9, 13):
        s = t + 1
        for m in range(2, s + 2):
            z0, jm = k3719_pred(t, 1, m)
            if jm is None:
                continue  # (1,2) alive-forever case: correct, skip
            checked += 1
            # row must be PURE (dead) for all j > jm; test jm+1..jm+3 and cap
            alive_after = []
            for j in range(jm + 1, min(jm + 4, 26) + 1):
                vals = rowvals(1, m, j, ZMAX, t)
                if vals and not is_pure(1, m, j, vals):
                    alive_after.append((j, max2z(vals)))
            if alive_after:
                viol += 1
                print(f"  t={t:2d} (1,m={m:2d}): z0={z0:2d} jm_pred={jm:2d} -> ALIVE at j={alive_after[0][0]} head={alive_after[0][1]}")
            # [C2] z0 survival
            vals0 = rowvals(1, m, 0, ZMAX, t)
            if vals0 and max2z(vals0) != z0:
                z0bad += 1
                print(f"  z0 BAD t={t} m={m}: {max2z(vals0)} != {z0}")
    print(f"  -> {viol}/{checked} predicted-death rows VIOLATED (alive); z0 BADs: {z0bad}")
    print()

    # [C3] hole A: m=1
    print("[C3] hole A: (b,m)=(1,1) never checked; 'outside band -> PURE' false")
    for t in (5, 9, 13):
        alive = [j for j in range(0, 6) if (lambda v: v and not is_pure(1, 1, j, v))(rowvals(1, 1, j, ZMAX, t))]
        print(f"  t={t}: (1,1) alive at line j in {alive}  (band=[2,{t+1}], m=1 outside)")
    print()

    # [C4] hole B: replicate their loop (jcap=18) then apply corrected check
    print("[C4] hole B: replica BAD=0 vs corrected check")
    for t in (5, 9, 13):
        jcap = 18
        BAD_replica = 0
        BAD_fixed = 0
        for m in range(2, t + 2):
            z0, jm_pred = k3719_pred(t, 1, m)
            jm_actual = None
            for j in range(0, jcap + 1):
                vals = rowvals(1, m, j, ZMAX, t)
                if vals and not is_pure(1, m, j, vals):
                    jm_actual = j
            if jm_pred is None:
                continue
            if jm_actual is None:
                if jm_pred < jcap: BAD_replica += 1; BAD_fixed += 1
            elif jm_actual != jm_pred and jm_actual < jcap and jm_pred < jcap:
                BAD_replica += 1; BAD_fixed += 1
            elif jm_actual == jcap and jm_pred < jcap:
                BAD_fixed += 1  # the hole: predicted dead, alive through cap
        print(f"  t={t}: replica BAD={BAD_replica} (passes!), corrected BAD={BAD_fixed}")
    print()

    # [C5] t=11 extrapolation
    print("[C5] t=11 (3 mod 4) extrapolation failure, b=1, jcap=24")
    t = 11
    fails = 0; total = 0
    for m in range(2, t + 2):
        z0, jm_pred = k3719_pred(t, 1, m)
        if jm_pred is None:
            continue
        jm_actual = None
        for j in range(0, 25):
            vals = rowvals(1, m, j, ZMAX, t)
            if vals and not is_pure(1, m, j, vals):
                jm_actual = j
        total += 1
        mark = ""
        if jm_actual != jm_pred:
            fails += 1
            mark = "  <-- FAIL"
        print(f"  m={m:2d}: z0={z0:2d} jm_pred={jm_pred:2d} jm_actual={jm_actual} (T jm'={jm_actual+1 if jm_actual is not None else None}){mark}")
    print(f"  -> {fails}/{total} rows FAIL at t=11 (formula fitted at t=7 only)")
    print()

    # [C6] t=7 re-verification
    print("[C6] t=7 re-verification (K3713 scope), b=1..6, jcap=18")
    t = 7
    fails = 0; total = 0
    for b in range(1, 7):
        for m in range(max(b, 2), 40):
            in_band = m <= b + t + 1
            z0, jm_pred = k3719_pred(t, b, m)
            jm_actual = None
            for j in range(0, 19):
                vals = rowvals(b, m, j, ZMAX, t)
                if vals and not is_pure(b, m, j, vals):
                    jm_actual = j
            if not in_band:
                if jm_actual is not None:
                    fails += 1
                    print(f"  outside-band alive: b={b} m={m} j={jm_actual}")
                continue
            total += 1
            vals0 = rowvals(b, m, 0, ZMAX, t)
            if vals0 and max2z(vals0) != z0:
                fails += 1
                print(f"  z0 BAD b={b} m={m}")
            if jm_pred is None:
                if jm_actual is None:
                    fails += 1
                    print(f"  pred alive-forever but dead b={b} m={m}")
            elif jm_actual is None:
                if jm_pred < 18:
                    fails += 1
                    print(f"  pred jm={jm_pred} but dead b={b} m={m}")
            elif jm_actual != jm_pred:
                fails += 1
                print(f"  jm BAD b={b} m={m}: {jm_actual} != {jm_pred}")
    print(f"  -> t=7: {fails} failures / {total} in-band rows (K3713/K3719 t=7 UNHARMED)" if fails == 0 else f"  -> t=7: {fails} FAILS")
    print()
    print("RESULT: see per-section counts above")

if __name__ == "__main__":
    main()

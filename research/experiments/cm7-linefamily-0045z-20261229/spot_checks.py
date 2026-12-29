#!/usr/bin/env python3
"""spot_checks.py - b=7,8 extension + symmetric half (m<b) + zmax robustness."""
import sys
sys.setrecursionlimit(3000000)
from engine import H
from verify_line_family import rowvals, is_pure, fit_head, law_jm, law_floor

def main():
    zmax = 50
    bad = 0
    # 1) b=7,8 death law (t=7)
    for t in (7, 11):
        for b in (7, 8):
            for m in range(b, b + t + 1):
                pred = law_jm(t, b, m)
                jm = None
                streak = 0
                for j in range(0, 32):
                    vals = rowvals(b, m, j, zmax, t)
                    if not vals:
                        continue
                    if is_pure(b, m, j, vals):
                        streak += 1
                    else:
                        jm = j
                        streak = 0
                    if streak >= 5 and jm is not None:
                        break
                ok = (jm == pred)
                if not ok:
                    bad += 1
                print(f"t={t} b={b} m={m}: jm={jm} pred={pred} {'OK' if ok else 'BAD'}")
    # 2) b=7,8 floor law (t=9)
    for t in (9, 13):
        for b in (7, 8):
            for m in range(b, b + t + 1):
                pred_f = law_floor(t, b, m)
                heads = []
                for j in (24, 26):
                    vals = rowvals(b, m, j, zmax, t)
                    sg = (m + b + j) % 2
                    heads.append(fit_head(vals, sg))
                ok = heads[0] is not None and heads[0] == heads[1] and heads[0] == pred_f
                if not ok:
                    bad += 1
                print(f"t={t} b={b} m={m}: f={heads[0]} pred={pred_f} {'OK' if ok else 'BAD'}")
    # 3) symmetric half m<b: engine sorts tokens so (b,m) game == (m,b) game.
    #    law must use max(m,b). Check a few.
    for (t, b, m) in ((7, 9, 3), (7, 10, 4), (11, 13, 5), (7, 8, 2), (9, 11, 3), (5, 7, 2)):
        # death or floor depending on t parity
        if t % 4 == 3:
            pred = law_jm(t, b, m)
            jm = None
            streak = 0
            for j in range(0, 32):
                vals = rowvals(b, m, j, zmax, t)
                if not vals:
                    continue
                if is_pure(b, m, j, vals):
                    streak += 1
                else:
                    jm = j
                    streak = 0
                if streak >= 5 and jm is not None:
                    break
            ok = (jm == pred)
        else:
            pred_f = law_floor(t, b, m)
            heads = []
            for j in (24, 26):
                vals = rowvals(b, m, j, zmax, t)
                sg = (m + b + j) % 2
                heads.append(fit_head(vals, sg))
            ok = heads[0] is not None and heads[0] == heads[1] and heads[0] == pred_f
        if not ok:
            bad += 1
        print(f"SYM t={t} b={b} m={m}: {'OK' if ok else 'BAD'} (pred={pred if t%4==3 else pred_f})")
    # 4) zmax robustness: re-check 3 floor entries with zmax=90
    for (t, b, m) in ((9, 4, 8), (13, 6, 12), (17, 4, 16)):
        pred_f = law_floor(t, b, m)
        vals = rowvals(b, m, 26, 90, t)
        sg = (m + b + 26) % 2
        h = fit_head(vals, sg)
        ok = h == pred_f
        if not ok:
            bad += 1
        print(f"Z90 t={t} b={b} m={m}: f={h} pred={pred_f} {'OK' if ok else 'BAD'}")
    print(f"SPOT TOTAL BAD={bad} -> {'ALL PASS' if bad == 0 else 'FAILED'}")

if __name__ == "__main__":
    main()

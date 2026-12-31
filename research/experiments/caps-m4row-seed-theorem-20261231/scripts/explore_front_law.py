#!/usr/bin/env python3
"""explore_front_law.py — grid corroboration for the FRONT law (conjecture
grade) discovered during the SEED theorem proof, plus the proved structural
zero lemma Z-ROW on a large grid.

FRONT law (conjecture; "<=" direction is proved as lemma Z-ROW, the ">"
direction is proved at the boundary k = M-3 iff NumL_a(M+1,v) > 0, which
is open; k=0 is the SEED theorem):
    d_k(4,v) = Delta^k NumL_a(4,v) = 0   <=>   k <= M - 4
    M := (a-1) // (v+1)
Equivalently: the zero front of v at year a has exactly max(M-3, 0)
levels {0, ..., M-4}, the boundary derivative d_{M-3} = Num(M+1) > 0,
and d_k(4,v) != 0 for all k >= M-3 (k <= a+1).

This law unifies and retrodicts:
  - K8325 L1 (seed law):  front appears at a = 4v+5  (M reaches 4)
  - K8325 L2 (lifetime v+1):  M increments exactly every v+1 years
  - every-3 / every-4 advance laws for v=2 / v=3
  - all observed fronts a=8..30 (v=2..7), and predicts L(31)+ fronts.

Gates here (exact integers, standard library only):
  (1) structural zero lemma Z-ROW: NumL_a(m,v) == 0 for m in [4, M]
      and NumL_a(M+1, v) > 0 (boundary positivity, conjecture part)
  (2) full FRONT zero pattern: d_k(4,v) == 0 <=> k <= M-4
  (3) collapse identity d_{M-3}(4,v) == NumL_a(M+1, v)
Grid: a = 6..200, v = 2..50, k <= min(60, a-4) (+ boundary k = M-3).
The constructor is evaluated through its defining product form
(equivalence with the polynomial constructor is machine-checked in
verify_seed_theorem.py G1 at t=4 and spot-checked here at t=7,11).
"""
import json
import os
import sys
import time
from math import comb


def Num_prod(a, t, v):
    """NumL_a(t, v) via the defining 6-term product form of the caps
    m=4-row constructor (N = t(v+1), tv = tv):
      NumL_a = 4*t1 + 2*t2 - 2*t3 - t4 - 2*t5 - t6
    with t1..t6 as in verify_seed_theorem.build_NumL_a."""
    N = t * (v + 1)
    tv = t * v
    t1 = 1
    for j in range(4, a):
        t1 *= (N - j)
    for i in range(0, 4):
        t1 *= (tv - i)
    t2 = (t - 1) * t
    for j in range(4, a):
        t2 *= (N - j)
    for i in range(0, 3):
        t2 *= (tv - i)
    t3 = tv
    for j in range(1, a):
        t3 *= (N - j)
    t4 = (t - a) * t
    for j in range(1, a):
        t4 *= (N - j)
    t5 = 1
    for i in range(0, a):
        t5 *= (tv - i)
    t6 = (t - 1) * t
    for i in range(0, a - 1):
        t6 *= (tv - i)
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def spot_check_vs_constructor():
    """Equivalence of the product form with the polynomial constructor."""
    src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "verify_seed_theorem.py")
    src = open(src_path).read().replace(
        'if __name__ == "__main__":\n    main()', '')
    mod = type(sys)("v")
    exec(src, mod.__dict__)
    for a in [6, 12, 20, 29, 40]:
        num = mod.build_NumL_a(a)
        for v in [2, 5, 9]:
            for t in [4, 7, 11]:
                lhs = sum(mod.pval(num[j], v) * t ** j
                          for j in range(len(num)))
                if lhs != Num_prod(a, t, v):
                    print(f"EQUIVALENCE FAIL a={a} v={v} t={t}")
                    return False
    return True


def main():
    t0 = time.time()
    ok = spot_check_vs_constructor()
    print("product form == constructor (spot, t=4,7,11):",
          "OK" if ok else "FAIL")
    if not ok:
        sys.exit(1)

    A_MAX, V_MAX, K_MAX = 200, 50, 60
    bad = 0
    n_front = n_zero = n_collapse = n_bound = 0
    for a in range(6, A_MAX + 1):
        for v in range(2, V_MAX + 1):
            M = (a - 1) // (v + 1)
            kmax = min(K_MAX, a - 4)
            top = max(kmax, M - 3) if M >= 4 else kmax
            vals = [Num_prod(a, 4 + j, v) for j in range(top + 1)]
            # (1) structural zero lemma Z-ROW on this grid
            for m in range(4, M + 1):
                if Num_prod(a, m, v) != 0:
                    bad += 1
                    print(f"Z-ROW FAIL a={a} v={v} m={m}")
                n_zero += 1
            # difference table: d_k(4,v) = table[k][0]
            table = [vals[:]]
            for _ in range(1, top + 1):
                prev = table[-1]
                table.append([prev[j + 1] - prev[j]
                              for j in range(len(prev) - 1)])
            # (2) FRONT zero pattern
            for k in range(0, kmax + 1):
                dk = table[k][0]
                if (dk == 0) != (k <= M - 4):
                    bad += 1
                    if bad <= 10:
                        print(f"FRONT FAIL a={a} v={v} k={k} "
                              f"claim_zero={k <= M - 4}")
                n_front += 1
            if M >= 4:
                k = M - 3
                # (3) collapse identity
                if table[k][0] != vals[M - 3]:
                    bad += 1
                    print(f"COLLAPSE FAIL a={a} v={v}")
                n_collapse += 1
                # boundary positivity Num(M+1) > 0 (conjecture part)
                if vals[M - 3] <= 0:
                    bad += 1
                    print(f"BOUNDARY <= 0 a={a} v={v} k={k}")
                n_bound += 1
        if a % 50 == 0:
            print(f"  a={a}: front={n_front} zero={n_zero} "
                  f"collapse={n_collapse} bound={n_bound} "
                  f"bad={bad} ({time.time()-t0:.0f}s)")

    total = n_front + n_zero + n_collapse + n_bound
    print(f"FRONT grid: {total} checks, {bad} failures, "
          f"{time.time()-t0:.1f}s")
    if bad:
        print("RESULT: FAIL")
        sys.exit(1)
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "..", "output")
    os.makedirs(outdir, exist_ok=True)
    report = {
        "script": "explore_front_law.py",
        "claim": "FRONT law (conjecture): d_k(4,v)=0 <=> k <= (a-1)//(v+1)-4; "
                 "boundary d_{M-3} = Num(M+1) > 0; Z-ROW lemma proved, "
                 "collapse identity proved, boundary positivity open",
        "grade": "conjecture (<= direction proved; k=0 is the SEED theorem)",
        "grid": {"a_max": A_MAX, "v_max": V_MAX, "k_max": K_MAX},
        "checks": {
            "front_zero_pattern": n_front,
            "structural_zero_ZROW": n_zero,
            "collapse_identity": n_collapse,
            "boundary_positivity": n_bound,
        },
        "failures": bad,
        "duration_seconds": round(time.time() - t0, 1),
        "result": "ALL CHECKS PASS (grid corroboration)",
    }
    outpath = os.path.join(outdir, "front_law_grid_report.json")
    with open(outpath, "w") as f:
        json.dump(report, f, indent=2)
    print(f"report: {outpath}")


if __name__ == "__main__":
    main()

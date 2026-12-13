#!/usr/bin/env python3
"""q3_published_scan.py -- System C: direct port of the published
hybrid_q3.mjs O(k) quadratic-scan algorithm (0315z kit), native Python
bigint, validated against the resultant pipeline (System A/B) on all
published q=3 anchors, then run on k = 115,965,452.

For each c0 in its second-moment class (c0 = k - Q mod 3, step 3), the
tri[0] equation is an exact quadratic in c1:
    2*tri[0] = a2*c1^2 + b2*c1 + cc,
    a2 = m - 2 - 2*c0,  b2 = 2*m*(c0+1) - m^2,  m = k - c0,
    cc = 2*(C(c0,3) + C(m,3)) - 2*W0,  W0 = B[0] - c0 + [su=0]
solved exactly by discriminant + isqrt; integer roots (deduped: the disc=0
double-root duplicate, published kit bug #2, is removed) then verified
against capacity, first/second moment mod 3, and the tri[0], tri[1], tri[2]
accounting equations (all three, as in the published consider()).
Binomials are maintained incrementally (O(1) bigint work per c0 step) and
initialized at the class start c0 = (k-Q) mod 3 (initialization-at-zero was
a porting bug caught by the k=19 anchor and fixed).
Resume: state file records STATE (per-S progress), FEASIBLE and DONE lines;
feasible counts found before a restart are preserved.

Usage: python3 q3_published_scan.py K [statefile]
"""
import sys
from math import comb, isqrt
from q3_resultant import moment_candidates, board_counts3, tri_counts

K = int(sys.argv[1])
STATE = sys.argv[2] if len(sys.argv) > 2 else None

n, cands = moment_candidates(K)
Bc = board_counts3(n)
print(f"# published-scan (System C): k={K} n={n}")
print(f"# moment S-candidates: {cands}")

total_feasible = 0
# resume bookkeeping: FEASIBLE/DONE lines survive restarts
done = {}
pre_feas = {}
if STATE:
    try:
        with open(STATE) as f:
            for line in f:
                p = line.split()
                if len(p) >= 2 and p[0] == "FEASIBLE":
                    pre_feas[int(p[1])] = pre_feas.get(int(p[1]), 0) + 1
                elif len(p) >= 3 and p[0] == "DONE":
                    done[int(p[1])] = int(p[2])
    except OSError:
        pass
for (S, Q) in cands:
    su = (S * (K * (K - 3) // 2)) % 3
    c0class = (K - Q) % 3
    d0 = 1 if su == 0 else 0
    print(f"# S={S} Q%3={Q%3} su={su} c0class={c0class}")
    if S in done:
        print(f"# S={S}: already complete (DONE), feasible={done[S]}")
        total_feasible += done[S]
        continue
    # resume state
    start_c0 = c0class
    C2 = comb(c0class, 2); C3v = comb(c0class, 3)
    if STATE:
        last = None
        try:
            with open(STATE) as f:
                for line in f:
                    if line.startswith("STATE"):
                        last = line
        except OSError:
            pass
        if last:
            parts = last.split()
            if int(parts[1]) == S:
                start_c0 = int(parts[2])
                C2 = int(parts[3]); C3v = int(parts[4])
                print(f"# resume S={S} from c0={start_c0}")
    m0 = K - start_c0
    D2 = comb(m0, 2); D3 = comb(m0, 3)
    feas = pre_feas.get(S, 0)
    c0 = start_c0
    log = open(STATE, "a") if STATE else None
    import time
    t0 = time.time()
    while c0 <= K:
        m = K - c0
        W0 = Bc[0] - c0 + d0
        a2 = m - 2 - 2 * c0
        b2 = 2 * m * (c0 + 1) - m * m
        cc = 2 * (C3v + D3) - 2 * W0
        roots_c1 = []
        if a2 == 0:
            if b2 == 0:
                if cc == 0:
                    # tri[0] constant = W0: all c1 in first-moment class
                    c1c = ((2 * m - S) % 3)
                    roots_c1 = list(range(c1c, m + 1, 3))
            elif cc % b2 == 0:
                c1 = -cc // b2
                if c1 >= 0:
                    roots_c1.append(c1)
        else:
            disc = b2 * b2 - 4 * a2 * cc
            if disc >= 0:
                s = isqrt(disc)
                if s * s == disc:
                    den = 2 * a2
                    for num in (-b2 - s, -b2 + s):
                        if num % den == 0:
                            c1 = num // den
                            if 0 <= c1 <= m:
                                roots_c1.append(c1)
        for c1 in dict.fromkeys(roots_c1):
            c2 = m - c1
            if c0 > Bc[0] or c1 > Bc[1] or c2 > Bc[2]:
                continue
            if (c1 + 2 * c2) % 3 != S % 3:
                continue
            if (c1 + c2) % 3 != Q % 3:
                continue
            t0_, t1_, t2_ = tri_counts(c0, c1, c2)
            if (t0_ == Bc[0] - c0 + (1 if su == 0 else 0)
                    and t1_ == Bc[2] - c2 + (1 if su == 1 else 0)
                    and t2_ == Bc[1] - c1 + (1 if su == 2 else 0)):
                feas += 1
                print(f"FEASIBLE S={S} c=({c0},{c1},{c2})")
                if log:
                    log.write(f"FEASIBLE {S} {c0} {c1} {c2}\n")
                    log.flush()
        # advance c0 by 3 with incremental binomials (3 unit steps)
        for _ in range(3):
            C3v += C2
            C2 += c0
            c0 += 1
            D3 -= (D2 - (m - 1))
            D2 -= (m - 1)
            m -= 1
        if log and (c0 % 3000000 < 3):
            log.write(f"STATE {S} {c0} {C2} {C3v}\n")
            log.flush()
    if log:
        log.write(f"DONE {S} {feas}\n")
        log.close()
    print(f"# S={S}: scan complete, feasible={feas} "
          f"({time.time()-t0:.0f}s)")
    total_feasible += feas

print(f"RESULT: k={K} n={n}: " +
      (f"KILLED at q=3 (published O(k) scan reproduced, System C)"
       if total_feasible == 0 else
       f"SURVIVES q=3 with {total_feasible} feasible (System C)"))

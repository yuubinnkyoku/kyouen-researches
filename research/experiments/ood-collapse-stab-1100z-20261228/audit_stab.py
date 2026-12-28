#!/usr/bin/env python3
"""audit_stab.py - machine audit of the out-of-domain collapse theorem (STAB).
Claims:
  T1 (STAB): H(s+d, X, z) == s mod 2 for all d >= max(1, n(X)+z-1).
  T2 (BND-OD): out-of-domain values in {0,1,2} (CLAIM grade support).
  T3 (TSI-window): TSI holds for all d >= max(1, n+z-1) (z>=2); failures confined below.
  T4 (sigma): stable value = s mod 2, z-independent.
  T5 (sharpness): census of d* == bound equality cases.
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 24

t1_checks = t1_bad = 0
t1_bad_ex = []
t2_bad = []
t3_checks = t3_bad = 0
t3_fail_window = {}   # deficit d -> failures (d < bound)
t4_bad = []
t5_eq = []; t5_dstar = {}
dstar_bad = []

for s_ in range(1, S_MAX + 1):
    for X in partitions(s_):
        n = len(X); p = s_ % 2
        for z in range(0, Z_MAX + 1):
            bound = max(1, n + z - 1)
            # T4: stable value at trivial-stable R
            big = H(s_ + n + z + 2, X, z)
            if big != p: t4_bad.append((X, z, big, p))
            # d* determination up to D_MAX
            seq = [H(s_ + d, X, z) for d in range(1, D_MAX + 1)]
            dstar = None
            for d in range(1, D_MAX + 1):
                if all(seq[k-1] == p for k in range(d, D_MAX + 1)):
                    dstar = d; break
            if dstar is None or dstar > bound:
                dstar_bad.append((X, z, n, dstar, bound))
            elif dstar == bound:
                t5_eq.append((X, z, n, dstar))
            t5_dstar[dstar] = t5_dstar.get(dstar, 0) + 1
            for d in range(1, D_MAX + 1):
                v = H(s_ + d, X, z)
                # T1
                if d >= bound:
                    t1_checks += 1
                    if v != p:
                        t1_bad += 1
                        if len(t1_bad_ex) < 10: t1_bad_ex.append((X, z, d, v, p))
                # T2
                if v > 2:
                    t2_bad.append((X, z, d, v))
                # T3
                if z >= 2 and d >= 2:
                    tgt = H(s_ + d - 2, X, z - 2)
                    if d >= bound:
                        t3_checks += 1
                        if v != tgt:
                            t3_bad += 1
                    else:
                        if v != tgt:
                            t3_fail_window[d] = t3_fail_window.get(d, 0) + 1

print(f"S_MAX={S_MAX} Z_MAX={Z_MAX} D_MAX={D_MAX}")
print(f"T1 STAB (d>=max(1,n+z-1) -> s%2): checks={t1_checks} BAD={t1_bad}", t1_bad_ex)
print(f"T2 BND-OD (values<=2): BAD={len(t2_bad)}", t2_bad[:10])
print(f"T3 TSI window (z>=2, d>=bound): checks={t3_checks} BAD={t3_bad}")
print(f"T3 TSI failures inside window (d<bound) by deficit: {sorted(t3_fail_window.items())}")
print(f"T4 sigma (=s%2 at trivial-stable R): BAD={len(t4_bad)}", t4_bad[:5])
print(f"T5 d* <= bound violations: {len(dstar_bad)}", dstar_bad[:10])
print(f"T5 d* histogram: {sorted((k,v) for k,v in t5_dstar.items() if k is not None)}")
print(f"T5 sharpness: d*==bound cases: {len(t5_eq)}; single-token eq: "
      f"{[e for e in t5_eq if len(e[0])==1][:8]}; two-token eq: {[e for e in t5_eq if len(e[0])==2][:8]}")

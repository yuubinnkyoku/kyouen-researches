#!/usr/bin/env python3
"""Full-range comparison: my independent scan vs published b2run_k5_1000.log.
- verdicts for all 249 boards (kill set + survive set equality)
- every published SURVIVE witness (189) passes my independent condition checker
"""
import sys, re, time
sys.path.insert(0, "/home/user/knowledge/kyouen-research/_b2-xcheck-0434z/scripts")
from b2xcheck import pass_check

# my results (Phase 1 brute-scan k=5..101 + Phase 2 fast solver k=105..1000)
MY_KILLS = [9, 13, 29, 45, 53, 77, 97] + [109, 141, 157, 173, 185, 205, 229, 237,
    269, 273, 285, 301, 317, 333, 361, 365, 397, 405, 413, 429, 449, 461, 477, 493,
    525, 537, 541, 557, 581, 589, 621, 625, 653, 669, 685, 713, 717, 749, 757, 781,
    797, 801, 813, 845, 877, 889, 909, 925, 933, 941, 973, 977, 989]

pub = open("/home/user/knowledge/kyouen-research/_b2-xcheck-0434z/output/b2run_k5_1000.ref.log").read()
surv_re = re.compile(r"SURVIVE k=(\d+) n=(\d+) witnesses=\[\((\d+), (-?\d+), (\d+), (-?\d+), (-?\d+)\)\]")
pub_surv = {}
for m in surv_re.finditer(pub):
    k = int(m.group(1)); n = int(m.group(2))
    S, w, j = int(m.group(3)), int(m.group(4)), int(m.group(5))
    u1, u2 = int(m.group(6)), int(m.group(7))
    pub_surv[k] = (n, S, w, j, u1, u2)
final = re.search(r"FINAL range=\(5,1000\] kills=(\d+)", pub)
pub_kill_count = int(final.group(1))
print(f"published: kill_count={pub_kill_count}, survive lines={len(pub_surv)}")

# 1) kill set equality
pub_surv_ks = set(pub_surv)
all_ks = set(range(5, 1001)) & set(range(5, 1001)) 
b2_ks = [k for k in range(5, 1001) if k % 4 == 1]
pub_kills = sorted(set(b2_ks) - pub_surv_ks)
my_kills = sorted(MY_KILLS)
print(f"my kills: {len(my_kills)}; published kills (derived): {len(pub_kills)}")
print("KILL SETS EQUAL:", my_kills == pub_kills)
if my_kills != pub_kills:
    print("  only mine:", sorted(set(my_kills)-set(pub_kills)))
    print("  only pub :", sorted(set(pub_kills)-set(my_kills)))
print("SURVIVE SETS EQUAL:", (set(b2_ks)-set(my_kills)) == pub_surv_ks)

# 2) every published witness passes my independent checker
t0 = time.time()
bad = 0
for k in sorted(pub_surv):
    n, S, w, j, u1, u2 = pub_surv[k]
    ok, errs = pass_check(k, S, w, j)
    # also cross-check u1,u2 consistency
    kk = k*(k-3); e1 = S*kk//2
    if (e1+w)//2 != u1 or (e1-w)//2 != u2:
        ok = False; errs = errs + [f"u mismatch: got {(e1+w)//2},{(e1-w)//2}"]
    if not ok:
        bad += 1
        print(f"WITNESS FAIL k={k}: {errs}")
print(f"published witnesses pass_check: {len(pub_surv)} checked, failures={bad} ({time.time()-t0:.1f}s)")

# 3) published n values match n0(k)-1
from b2xcheck import n0
nbad = sum(1 for k,(n,*_ ) in pub_surv.items() if n != n0(k)-1)
print(f"n value mismatches: {nbad}")

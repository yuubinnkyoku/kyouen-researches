"""Does W(3,5) admit a partition into (q+1)/2 = 3 disjoint 2-ovoids?

The pattern theorem of this experiment needs such a partition as a hypothesis.
At q=3 (r=2) it is automatic (a 2-ovoid plus its complement); at q=7 (r=4) the
stored partition exists.  At q=5 (r=3) existence is not known.

This probe fixes ONE 2-ovoid S1 (the stored witness, verified) and asks whether
the remaining 104 points split into two 2-ovoids of 52 points each.  That is a
strictly weaker question than global existence, and a failure here is NOT a
proof that no 3-partition exists.  Swaps between the 104-point complement of S1
are scored by sum_L (|S2 cap L| - 2)^2 over all 156 isotropic lines.

Run:  python q5_partition_probe.py
"""

import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches"
sys.path.insert(0, os.path.join(REPO, "research/experiments/w37-polarity-partition-20261204"))

from geom import W, is_m_ovoid  # noqa: E402

TIME_BUDGET = 110.0


def main():
    w = W(5)
    assert len(w.pts) == 156 and len(w.iso_idx) == 156
    with open(os.path.join(REPO, "research/experiments/w37-k53-20261202"
                               "/independent_audit109/ovoid_q5_m2.json")) as f:
        S1 = set(json.load(f)["points"])
    assert is_m_ovoid(w, S1, 2), "stored q=5 2-ovoid does not verify"
    U = sorted(set(range(156)) - S1)
    lines = list(w.iso_idx)

    def defect(S):
        return sum((len(L & S) - 2) ** 2 for L in lines)

    rng = random.Random(7)
    best, best_d = None, None
    t0 = time.time()
    restarts = 0
    while time.time() - t0 < TIME_BUDGET:
        restarts += 1
        cur = set(rng.sample(U, 52))
        d = defect(cur)
        for _ in range(4000):
            if d == 0:
                break
            a = rng.choice(tuple(cur))
            b = rng.choice(U)
            if b in cur:
                continue
            cur.discard(a)
            old = sum((len(L & cur) - 2) ** 2 for L in lines)
            cur.add(b)
            new = sum((len(L & cur) - 2) ** 2 for L in lines)
            if new <= old or rng.random() < 0.02:
                d = new
            else:
                cur.discard(b)
                cur.add(a)
        if d == 0:
            best = set(cur)
            break
        if best_d is None or d < best_d:
            best, best_d = set(cur), d

    out = {"q": 5, "r_expected": 3, "restarts": restarts,
           "best_defect": best_d, "found": best is not None and best_d == 0,
           "time_seconds": round(time.time() - t0, 1)}
    if out["found"]:
        S2 = best
        S3 = set(U) - S2
        out["S2_is_2ovoid"] = is_m_ovoid(w, S2, 2)
        out["S3_is_2ovoid"] = is_m_ovoid(w, S3, 2)
        out["partition"] = {"S1": sorted(S1), "S2": sorted(S2), "S3": sorted(S3)}
    out["caveat"] = ("the search is constrained to contain the fixed stored 2-ovoid S1; "
                     "a failure is not a proof that no 3-partition of W(3,5) exists")
    print(json.dumps({k: v for k, v in out.items() if k != "partition"}, indent=1))
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "q5_partition_probe.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()

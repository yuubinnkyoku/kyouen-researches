#!/usr/bin/env python3
"""CRT k-structure lemma: E3K (dim ker B = 2k, 3k | h) x mod-24 heuristic.

Self-contained: pure arithmetic, no data dependency.

Setting (both published, E3K = K3163 line, mod-24 = empirical dim>0 law):
  - E3K structure: for the 6 known dim>0 primes, dim ker B = 2k with
    3k | h, h = (q+1)/2, i.e. 6k | q+1.
  - mod-24 heuristic: dim > 0 only for q = 11 or 17 (mod 24)
    (exceptions {11,17,41,59,83,89}; all other q <= 89 have dim = 0).

Lemmas (elementary CRT arithmetic, proved here by finite check):
  A: k = 0 (mod 4)  =>  24 | 6k | q+1  =>  q = 23 (mod 24)
     => incompatible with BOTH positive classes. dim = 8, 16, 24, ...
     never occur under the mod-24 heuristic.
  B: q = 17 (mod 24)  =>  q+1 = 18 (mod 24); 6k | q+1 forces
     gcd(6k, 24) | 18 => k odd.
  C: q = 11 (mod 24)  =>  q+1 = 12 (mod 24); gcd(6k, 24) | 12
     => k odd or k = 2 (mod 4).

Corrections: the earlier note "k=4 is at q=107" was doubly wrong:
12 does not divide h=54, and k=4 forces q = 23 (mod 24) (Lemma A),
which the mod-24 heuristic excludes. q=107 admits k in {1,2,3,6,9,18}.

Outputs: crt_k_structure.json (structured) + stdout (human-readable).
"""

import json
from math import gcd

POS_CLASSES = (11, 17)


def crt_possible(qmod24, k):
    """Can a prime q with 6k | q+1 and q = qmod24 (mod 24) exist?"""
    # x = q+1 must satisfy x = 0 (mod 6k) and x = qmod24+1 (mod 24).
    g = gcd(6 * k, 24)
    return ((qmod24 + 1) % 24) % g == 0


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def main():
    results = {"lemmas": {}, "checks": []}

    # --- Lemma A: k = 0 (mod 4) impossible in both classes ---
    kA = [k for k in range(4, 41, 4)]
    okA = all(not crt_possible(c, k) for k in kA for c in POS_CLASSES)
    results["lemmas"]["A"] = {
        "statement": "k % 4 == 0 => q = 23 (mod 24), excluded by mod-24 heuristic",
        "k_checked": kA,
        "all_impossible": okA,
    }
    print(f"Lemma A (k % 4 == 0 impossible, k in {kA}): {'PASS' if okA else 'FAIL'}")

    # --- full k -> allowed-classes table, k = 1..30 ---
    kclass = {}
    for k in range(1, 31):
        kclass[k] = tuple(c for c in POS_CLASSES if crt_possible(c, k))
    results["k_allowed_classes"] = {
        str(k): list(v) for k, v in kclass.items()
    }
    # Lemma B/C as finite checks over the table
    okB = all(kclass[k] == (11, 17) if k % 2 else True for k in range(1, 31)) and all(
        17 not in kclass[k] for k in range(2, 31, 2)
    )
    okC = all(11 not in kclass[k] for k in range(4, 31, 4)) and all(
        11 in kclass[k] for k in list(range(1, 31, 2)) + list(range(2, 31, 4))
    )
    results["lemmas"]["B"] = {
        "statement": "q % 24 == 17 => k odd (even k only at q % 24 == 11)",
        "pass": okB,
    }
    results["lemmas"]["C"] = {
        "statement": "q % 24 == 11 => k odd or k % 4 == 2",
        "pass": okC,
    }
    print(f"Lemma B (q%24==17 => k odd): {'PASS' if okB else 'FAIL'}")
    print(f"Lemma C (q%24==11 => k odd or k%4==2): {'PASS' if okC else 'FAIL'}")

    # --- known exceptions consistency ---
    known = [(11, 1), (17, 1), (41, 1), (59, 2), (83, 1), (89, 3)]
    for q, k in known:
        allowed = crt_possible(q % 24, k)
        results["checks"].append(
            {"q": q, "k": k, "q_mod24": q % 24, "crt_allowed": allowed}
        )
        assert allowed, f"known exception q={q} k={k} violates CRT lemma"
    print(f"known 6 dim>0 exceptions: all CRT-consistent PASS")

    # --- correction of the k=4/q=107 note ---
    h107 = (107 + 1) // 2
    corr = {
        "q107_h": h107,
        "k4_divides": h107 % 12 == 0,
        "q107_allowed_k": [k for k in range(1, 19) if h107 % (3 * k) == 0],
        "q107_mod24": 107 % 24,
    }
    results["correction_k4_q107"] = corr
    print(f"correction: 12 | h(107)={h107}? {corr['k4_divides']} -> k=4 at q=107 impossible")
    print(f"  q=107 allowed k (3k|h): {corr['q107_allowed_k']}  (mod-24: {corr['q107_mod24']} POS)")

    # --- first candidate primes per new k (k not in {1,2,3}), q < 2000 ---
    cand = {}
    for k in range(4, 13):
        cls = kclass.get(k) or ()
        if not cls:
            cand[str(k)] = []
            continue
        c = []
        x = 6 * k  # x = q+1
        while x - 1 < 2000:
            q = x - 1
            if is_prime(q) and (q % 24) in cls:
                c.append(q)
            x += 6 * k
        cand[str(k)] = c[:6]
    results["first_candidates_per_new_k"] = cand
    print("first candidates per new k (q<2000):")
    for k, c in cand.items():
        print(f"  k={k:>2}: {c if c else 'none (Lemma A)'}")

    # --- refinement: next 3|h primes q <= 281 ---
    refine = []
    for q in [101, 107, 113, 131, 137, 149, 167, 173, 179, 191, 227, 233, 251, 257, 263, 281]:
        if not is_prime(q):
            continue
        h = (q + 1) // 2
        ks = [k for k in range(1, h // 3 + 1) if h % (3 * k) == 0]
        pos = (q % 24) in POS_CLASSES
        ks_pos = [k for k in ks if pos and kclass.get(k) and (q % 24) in kclass[k]]
        refine.append(
            {"q": q, "h": h, "q_mod24": q % 24, "mod24_positive": pos,
             "k_allowed_by_3k_h": ks, "k_crt_allowed": ks_pos}
        )
    results["next_3h_primes_refinement"] = refine
    print("next 3|h primes (q<=281): q, mod24 class, CRT-allowed k")
    for r in refine:
        tag = "POS" if r["mod24_positive"] else "neg"
        print(f"  q={r['q']:3d} {tag}: {r['k_crt_allowed']}")

    with open("crt_k_structure.json", "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
    print("\nALL CHECKS PASS" if okA and okB and okC else "\nFAILURE")


if __name__ == "__main__":
    main()

"""Targeted search for the three classes that no census sample produced.

A class fixes its whole point-count sequence, so the first count #X(F_2) is a cheap filter:
only about 1 in 15 of the 16 possible values can lead to a target, and counting points over
F_2 means testing 15 points.  Candidates that pass the filter get the full four-count test.

Targets (order, 27-line cycle type, trace) and their #X(F_2):
  (2, 2^12 1^3, -1)    -> t_1 = -1 -> #X(F_2) = 3
  (6, 6^4 3,   -1)     -> t_1 = -1 -> #X(F_2) = 3
  (4, 4^6 1^3,  3)     -> t_1 =  3 -> #X(F_2) = 11
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import cubic  # noqa: E402

TARGETS = {
    3: [(2, (2,) * 12 + (1,) * 3, -1), (6, (6, 6, 6, 6, 3), -1)],
    11: [(4, (4,) * 6 + (1,) * 3, 3)],
}
# (n2, n4) prefilter: (t1, t2) = (-1, 1) -> (3, 21); (-1, 7) -> (3, 45); (3, -1) -> (11, 13)
PREFILTER = {(3, 21), (3, 45), (11, 13)}


def full_vector(cs):
    seq = []
    for q in (2, 4, 8, 16):
        F, cc = census.coeffs_in(q, cs)
        n = census.count(F, cc)
        seq.append(census.t_of(q, n))
    return seq


def search(samples=40000, seed=11, max_hits=12):
    table = census.class_table()
    rng = random.Random(seed)
    F2 = census.field(2)
    F4 = census.field(4)
    hits = {}
    tried = 0
    for _ in range(samples):
        cs = census.sample_form(rng)
        if cs is None:
            continue
        tried += 1
        _, c2 = census.coeffs_in(2, cs)
        n2 = census.count(F2, c2)
        if n2 not in TARGETS:
            continue
        F4, c4 = census.coeffs_in(4, cs)
        n4 = census.count(F4, c4)
        if (n2, n4) not in PREFILTER:
            continue
        seq = full_vector(cs)
        cls = table.get(tuple(seq))
        if cls is None:
            continue
        key = (cls["order"], tuple(cls["cycle_type"]), cls["trace"])
        if key not in TARGETS[3] + TARGETS[11]:
            continue
        hits.setdefault(key, []).append({"coefficients": cs, "power_sums": seq,
                                         "counts_F2": n2})
        if len(hits) >= max_hits:
            break
    return {"tried": tried, "hits": {"%s" % (k,): v for k, v in hits.items()}}


if __name__ == "__main__":
    out = search()
    print("tried", out["tried"])
    for k, v in out["hits"].items():
        print("  HIT", k, "witnesses:", len(v), "power sums:", v[0]["power_sums"])
    if not out["hits"]:
        print("  no hit among the targets")

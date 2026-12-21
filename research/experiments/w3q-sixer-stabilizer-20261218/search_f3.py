"""Sampling search for the three non-S6 classes over F_3.

An exhaustive sweep at q=3 is out of reach (3^20 forms), but the target classes fix their
point-count sequences, and the first three counts are cheap:

    class                        #X(F3)  #X(F9)  #X(F27)  #X(F81)
    (2, 2^12 1^3, t=-1)             7     145      703     7129
    (6, 6^4 3,   t=-1)              7      91      703     6643
    (4, 4^6 1^3, t= 3)             19      73      811     7129

|PG(3,3)| = 40 and |PG(3,9)| = 820 are cheap, so only a tiny fraction of samples ever reaches
the F_27 count (20,440 points), and only a genuine candidate pays the F_81 count (538,000
points, about three minutes).
"""
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import cubic  # noqa: E402

# (n3, n9) -> (n27, n81, label)
TARGETS = {
    (7, 145): (703, 7129, "order 2, 2^12 1^3, t=-1"),
    (7, 91): (703, 6643, "order 6, 6^4 3, t=-1"),
    (19, 73): (811, 7129, "order 4, 4^6 1^3, t=3"),
}
# possible (n3, n9) prefixes are sparse: n3 must be 7 or 19 to be worth an F_9 count
N3 = {7, 19}


def sample_form3(rng):
    cs = [rng.randrange(3) for _ in census.MONO]
    return cs if any(cs) else None


def coeffs_in(q, cs):
    F = census.field(q)
    return F, {e: F.mul(F.one, c % 3) for e, c in zip(census.MONO, cs) if c % 3}


def counts(q, cs):
    F, cc = coeffs_in(q, cs)
    return cubic.count_points(F, cc)


def t_of(q, n):
    return (n - 1 - q * q) // q


def main(samples=20000, seed=99, max_f81=3):
    rng = random.Random(seed)
    hits = {}
    reached9 = reached27 = f81 = 0
    tried = 0
    t0 = time.time()
    for _ in range(samples):
        cs = sample_form3(rng)
        if cs is None:
            continue
        tried += 1
        n3 = counts(3, cs)
        if n3 not in N3:
            continue
        reached9 += 1
        n9 = counts(9, cs)
        if (n3, n9) not in TARGETS:
            continue
        reached27 += 1
        want27, want81, label = TARGETS[(n3, n9)]
        n27 = counts(27, cs)
        if n27 != want27:
            continue
        # check smoothness BEFORE the expensive F_81 count: a singular surface can share the
        # trace vector (seen at F_2 and in the F_3 probe), so smoothness is the discriminator.
        smooth = cubic.is_smooth(census.field(3), coeffs_in(3, cs)[1], extensions=3)
        if not smooth:
            print("candidate (singular, rejected): %s" % (TARGETS[(n3, n9)][2],), flush=True)
            continue
        if f81 >= max_f81:
            continue
        f81 += 1
        n81 = counts(81, cs)
        hit = {"label": label, "coefficients": cs, "counts": [n3, n9, n27, n81],
               "expected_last": want81, "match": n81 == want81, "smooth": smooth}
        hits.setdefault(label, []).append(hit)
        print("CANDIDATE %s counts=%s match=%s smooth=%s"
              % (label, hit["counts"], hit["match"], smooth), flush=True)
    return {"samples": samples, "tried": tried, "reached_f9": reached9,
            "reached_f27": reached27, "f81_counts": f81,
            "hits": hits, "seconds": round(time.time() - t0, 1)}


if __name__ == "__main__":
    out = main()
    print(json.dumps({k: v for k, v in out.items() if k != "hits"}, indent=1))
    print("hit labels:", list(out["hits"]))
    for label, hs in out["hits"].items():
        for h in hs:
            print("   ", label, h["counts"], "match", h["match"], "smooth", h["smooth"])
    with open(os.path.join(HERE, "output", "search_f3.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump({k: v for k, v in out.items() if k != "hits"}, fh, indent=1, sort_keys=True)

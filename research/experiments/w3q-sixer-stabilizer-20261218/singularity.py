"""How far must the partial-derivative scan go to detect every singular point?

For a cubic surface the singular locus is either a line or at most four points.  A
Galois-stable line is defined over F_q, and a Galois-stable set of at most four points has
orbit degrees summing to at most four, so every singular point is visible over one of
F_q, F_{q^2}, F_{q^3}, F_{q^4}: scanning those four levels is enough.  Scanning only F_q is
NOT enough, and this module measures how often that matters.
"""
import itertools
import json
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


def partial_terms(terms, k):
    out = []
    for e, c in terms:
        if e[k]:
            out.append(((tuple([e[i] - (1 if i == k else 0) for i in range(4)])), c * e[k]))
    return out


def eval_terms(F, terms, pt):
    acc = F.zero
    for e, c in terms:
        term = F.mul(F.one, c % F.p) if c % F.p else F.zero
        for coord, k in zip(pt, e):
            for _ in range(k):
                term = F.mul(term, coord)
        acc = F.add(acc, term)
    return acc


def singular_over(q, terms):
    F = census.field(q)
    ps = [partial_terms(terms, k) for k in range(4)]
    for v in itertools.product(range(F.q), repeat=4):
        if not any(v):
            continue
        for x in v:
            if x:
                inv = F.pow(x, F.q - 2)
                pt = tuple(F.mul(y, inv) for y in v)
                break
        if all(eval_terms(F, p, pt) == F.zero for p in ps):
            return list(pt)
    return None


def first_singular_level(q, cs, levels=4):
    """The smallest r with a singular point over F_{q^r}, or None."""
    terms = [(tuple(e), c) for e, c in zip(census.MONO, cs) if c]
    for r in range(1, levels + 1):
        pt = singular_over(q ** r, terms)
        if pt is not None:
            return r, pt
    return None


def measure(q=3, samples=120, seed=5):
    rng = random.Random(seed)
    hist = {}
    tried = 0
    for _ in range(samples):
        cs = [rng.randrange(q) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        if cubic.is_smooth(census.field(q),
                           {e: census.field(q).mul(census.field(q).one, c % q)
                            for e, c in zip(census.MONO, cs) if c % q},
                           extensions=2):
            continue
        lvl = first_singular_level(q, cs)
        key = lvl[0] if lvl else "not found within 4 levels"
        hist[str(key)] = hist.get(str(key), 0) + 1
    return {"q": q, "samples": samples, "tried": tried, "first_level": hist}


if __name__ == "__main__":
    out = measure()
    print(json.dumps(out, indent=1))
    with open(os.path.join(HERE, "output", "singularity_levels.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)

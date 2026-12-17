#!/usr/bin/env python3
"""xr66on65_orbit_check.py — independent D4-orbit validation on the PUBLISHED m=66-on-65
production run (K2562, run66on65.jsonl, 1,009 assignments).

Third-vantage check (Python, no code shared with the Node engine):
  1. group the published per-assignment records by D4 orbit of their pinned-extras
     configuration (k is D4-invariant and is part of the orbit key);
  2. machine-check that `closed` and `cyclic` are constant on every orbit
     (D4-equivariance of the closure geometry; the campaign verdict cyclic=0 must be
     reproducible from orbit representatives alone);
  3. report orbit count, size histogram, and which statistics vary within orbits
     (`leaves`/`nodes` measure the engine's traversal and need not be symmetric).

Usage: python3 xr66on65_orbit_check.py <run66on65.jsonl> [--out result.json]
"""
import json
import sys
from collections import Counter, defaultdict

D4 = [
    lambda a, b: (a, b),
    lambda a, b: (-b, a),
    lambda a, b: (-a, -b),
    lambda a, b: (b, -a),
    lambda a, b: (a, -b),
    lambda a, b: (-a, b),
    lambda a, b: (b, a),
    lambda a, b: (-b, -a),
]


def orbit_key(k, extras):
    """Canonical form of the pinned configuration under the 8-element dihedral group.

    extras: list of [c, a, b] (multiplier c, primitive direction (a, b)).
    The multiset of transformed triples is sorted and the lexicographic minimum
    over the group is the orbit key; k is prepended (norms, hence t-structures and
    k, are D4-invariant).
    """
    best = None
    for g in D4:
        t = sorted("%d,%d,%d" % (c, g(a, b)[0], g(a, b)[1]) for c, a, b in extras)
        s = "|".join(t)
        if best is None or s < best:
            best = s
    return "%d#%s" % (k, best)


def main():
    path = sys.argv[1]
    out_path = None
    if "--out" in sys.argv:
        out_path = sys.argv[sys.argv.index("--out") + 1]

    recs = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                recs.append(json.loads(line))

    orbits = defaultdict(list)
    for r in recs:
        orbits[orbit_key(r["k"], r["extras"])].append(r)

    bad_closed = []
    bad_cyclic = []
    bad_complete = []
    var_leaves = 0
    var_nodes = 0
    for key, mem in orbits.items():
        if len({m["closed"] for m in mem}) > 1:
            bad_closed.append(key)
        if len({m["cyclic"] for m in mem}) > 1:
            bad_cyclic.append(key)
        if len({m["complete"] for m in mem}) > 1:
            bad_complete.append(key)
        if len({m["leaves"] for m in mem}) > 1:
            var_leaves += 1
        if len({m["nodes"] for m in mem}) > 1:
            var_nodes += 1

    size_hist = dict(sorted(Counter(len(m) for m in orbits.values()).items()))
    result = {
        "mode": "xr66on65_orbit_check",
        "source": "run66on65.jsonl (published K2562 production run)",
        "records": len(recs),
        "orbits": len(orbits),
        "sizeHist": {str(k): v for k, v in size_hist.items()},
        "orbitsWithClosedVariation": len(bad_closed),
        "orbitsWithCyclicVariation": len(bad_cyclic),
        "orbitsWithCompleteVariation": len(bad_complete),
        "orbitsWithLeavesVariation": var_leaves,
        "orbitsWithNodesVariation": var_nodes,
        "sumClosed": sum(r["closed"] for r in recs),
        "sumCyclic": sum(r["cyclic"] for r in recs),
        "verdictFromRepresentativesAlone": "cyclic==0 on every orbit (campaign verdict "
        "reproducible from orbit representatives)" if not bad_cyclic else "BROKEN",
        "pass": len(bad_closed) == 0 and len(bad_cyclic) == 0 and len(bad_complete) == 0,
    }
    text = json.dumps(result, indent=1)
    print(text)
    if out_path:
        with open(out_path, "w") as f:
            f.write(text + "\n")
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())

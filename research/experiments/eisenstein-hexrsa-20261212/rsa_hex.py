"""RSA jamming on hexagonal Eisenstein patches H_R (R=1..3).

Reuses ../eisenstein-hexpatch-20261212/geom_hex.py (points + forbidden
quadruples via the sibling predicates).  Anchors from K2198 (now K2188
renumbered hexpatch item): R=1 K=4 s=4; R=2 K=8 s=5; R=3 K=11 s=6.
Writes output/rsa.json.  Deterministic given the fixed seed.
"""

import importlib.util
import json
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SIBLING = os.path.join(HERE, "..", "eisenstein-hexpatch-20261212", "geom_hex.py")


def _load():
    spec = importlib.util.spec_from_file_location("geom_hex_rsa", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["geom_hex_rsa"] = mod
    spec.loader.exec_module(mod)
    return mod


GH = _load()
SEED = 20261212
RS_TRIALS = {1: 3000, 2: 3000, 3: 2000}
ANCHORS = {1: (4, 4), 2: (8, 5), 3: (11, 6)}


def rsa_run(m, rng, quads_at):
    placed = []
    mask = 0
    while True:
        choices = []
        for p in range(m):
            if (mask >> p) & 1:
                continue
            if any(mask & t == t for t in quads_at[p]):
                continue
            choices.append(p)
        if not choices:
            return placed
        s = rng.choice(choices)
        placed.append(s)
        mask |= 1 << s


def main():
    rng = random.Random(SEED)
    results = {"seed": SEED, "boards": {}}
    for R, trials in RS_TRIALS.items():
        pts = GH.hex_points(R)
        m = len(pts)
        quads = GH.forbidden_quads(pts, GH.primary_forbidden)
        quads_at = [[] for _ in range(m)]
        for q in quads:
            full = 0
            for p in q:
                full |= 1 << p
            for p in q:
                quads_at[p].append(full & ~(1 << p))
        sizes = []
        for trial in range(trials):
            placed = rsa_run(m, rng, quads_at)
            if trial < 2:
                mask = 0
                for p in placed:
                    mask |= 1 << p
                for q in quads:
                    assert not set(q) <= set(placed)
                for p in range(m):
                    if not (mask >> p) & 1:
                        assert any(mask & t == t for t in quads_at[p]), p
            sizes.append(len(placed))
        ss = sorted(sizes)
        entry = {
            "R": R,
            "points": m,
            "forbidden": len(quads),
            "trials": trials,
            "mean": statistics.fmean(sizes),
            "stdev": statistics.pstdev(sizes),
            "min": ss[0],
            "p05": ss[int(0.05 * trials)],
            "median": ss[trials // 2],
            "p95": ss[int(0.95 * trials) - 1],
            "max": ss[-1],
            "K_known": ANCHORS[R][0],
            "s_known": ANCHORS[R][1],
        }
        results["boards"][f"R{R}"] = entry
        print(
            "R=%d pts=%d forb=%d mean=%.2f sd=%.2f min=%d med=%d max=%d (K=%d s=%d)"
            % (R, m, len(quads), entry["mean"], entry["stdev"], ss[0], entry["median"], ss[-1], ANCHORS[R][0], ANCHORS[R][1]),
            flush=True,
        )
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "rsa.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()

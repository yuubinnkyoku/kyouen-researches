"""Exhaustive geometry facts used for the trade lower bound a>=15.

For every triple of pairwise skew isotropic lines of W(3,7), count the
isotropic lines meeting all three.  Result (exhaustive): only 0 or 2.
Also records distribution for pairs and checks all skew pairs have exactly
8 isotropic common transversals, forming a partial spread.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import geom  # noqa: E402


def main():
    t0 = time.time()
    _, lines, through, meetmask = geom.geometry()
    skew = [[not ((meetmask[i] >> j) & 1) and i != j for j in range(400)] for i in range(400)]
    tri_hist = Counter()
    examples = []
    for i in range(400):
        Ni = meetmask[i]
        for j in range(i + 1, 400):
            if not skew[i][j]:
                continue
            Cij = Ni & meetmask[j]
            assert Cij.bit_count() == 8, (i, j, Cij.bit_count())
            for k in range(j + 1, 400):
                if skew[i][k] and skew[j][k]:
                    c = (Cij & meetmask[k]).bit_count()
                    tri_hist[c] += 1
                    if c and len(examples) < 2000:
                        examples.append((i, j, k, c))
    pair_common = Counter()
    for i in range(400):
        for j in range(i + 1, 400):
            if skew[i][j]:
                pair_common[(meetmask[i] & meetmask[j]).bit_count()] += 1
    out = {
        "skew_triples": sum(tri_hist.values()),
        "isotropic_common_transversals_hist": {str(k): v for k, v in sorted(tri_hist.items())},
        "pair_common_hist_skew_pairs": {str(k): v for k, v in sorted(pair_common.items())},
        "skew_pairs": sum(pair_common.values()),
        "wall_s": round(time.time() - t0, 2),
    }
    # For a partial spread R of a lines covering the same S, each R line meets
    # exactly 8 lines of A: triples count gives 56a <= 2*C(a,3) => a >= 15.
    print(json.dumps(out, indent=2))
    Path(HERE / "triples.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Materialize the 2400 symplectic transvection permutations on the 400
isotropic lines of W(3,7) into scratch/asym-random-round18/data/transvections.bin
(raw little-endian uint16[2400][400], the format read by spwalk.c).

Adapted copy of tracked w37-bfixed-census-round17-20261226/src/make_transvections.py;
uses only tracked w37-orbit-local2cover-20261226/orbit_search.py build_orbit_tools().
Writes only scratch/asym-random-round18.
"""
from __future__ import annotations
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE.parent / "data" / "transvections.bin"
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
import orbit_search  # noqa: E402


def main():
    t0 = time.time()
    lines, perms = orbit_search.build_orbit_tools()
    P = np.asarray(perms, dtype="<u2")
    assert P.shape == (2400, 400) and int(P.max()) == 399
    OUT.parent.mkdir(parents=True, exist_ok=True)
    P.tofile(OUT)
    for i in range(2400):
        assert np.unique(P[i]).size == 400, i
    sha = hashlib.sha256(OUT.read_bytes()).hexdigest()
    meta = dict(file="data/transvections.bin", bytes=OUT.stat().st_size, shape=[2400, 400],
                dtype="<u2", sha256=sha, wplane_lines=len(lines),
                note="tracked orbit_search.build_orbit_tools; wplane iso_lines index order; mask convention checked against known10080 by export_inputs.py",
                elapsed_s=round(time.time() - t0, 2))
    (HERE.parent / "out").mkdir(exist_ok=True)
    (HERE.parent / "out" / "transvections_meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta, indent=1), flush=True)


if __name__ == "__main__":
    main()

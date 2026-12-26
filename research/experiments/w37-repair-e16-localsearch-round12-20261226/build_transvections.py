"""Materialize the 2400 symplectic transvection permutations on 400 lines into
this scratch dir using tracked orbit_search.build_orbit_tools()."""
from __future__ import annotations
import sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
import orbit_search  # noqa: E402

t0 = time.time()
lines, perms = orbit_search.build_orbit_tools()
P = np.array(perms, dtype=np.uint16)
assert P.shape == (2400, 400) and P.max() == 399
assert all(np.unique(P[i]).size == 400 for i in (0, 1, 7, 2399))
np.save(HERE / "transvections_2400x400.npy", P)
print("saved transvections", P.shape, "elapsed", round(time.time() - t0, 2), flush=True)

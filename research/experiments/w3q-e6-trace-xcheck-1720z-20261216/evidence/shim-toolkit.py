"""Xcheck shim for round-130 toolkit.py (memory adaptation, NOT a fix of the kit).

The original toolkit.points(F, n) materialises ~q^n normalised tuples before
sorted(set(...)); at q=64, n=4 (the min4 base-change point count in the
maru-131 pipeline) that is 16.7M tuples / several GB and OOMs under a ~1 GB
sandbox cap.  This shim keeps only vectors that are already canonical (first
nonzero coordinate == F.one) — exactly the fixed points of normalise() — so
the returned list is identical (verified by exact list equality against the
original at q = 4, 5, 16, 25 for n = 3, 4; at q = 64 the count is
266,305 = (64^4-1)/63).  Everything else is re-exported unchanged from the
original file.

Usage: put this directory on sys.path (or PYTHONPATH, with the sitecustomize
trick below for subprocesses) BEFORE the sibling dir gets inserted, so that
`import toolkit` binds the shim.  The original path is set via the
KIT_SIBLING environment variable (default: the session layout).

For mutate.py's subprocesses (`python -m unittest discover` in temp copies),
a sitecustomize.py in the same directory preloads the shim at interpreter
startup, which survives the test file's sys.path reordering:

    # sitecustomize.py
    import sys
    if any("shim" in str(p) for p in sys.path):
        import toolkit  # noqa: F401
"""
import importlib.util
import os
from itertools import product

_ORIG_PATH = os.environ.get(
    "KIT_SIBLING",
    "/home/user/xcheck1720z/experiments/w3q-arithmetic-defect-20261217/toolkit.py")
_spec = importlib.util.spec_from_file_location("_toolkit_orig", _ORIG_PATH)
_orig = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_orig)

for _k in dir(_orig):
    if not _k.startswith("_") and _k != "points":
        globals()[_k] = getattr(_orig, _k)


def points(F, n=3):
    one = F.one
    zero = F.zero
    out = []
    for v in product(F.elements(), repeat=n):
        first = None
        for x in v:
            if x != zero:
                first = x
                break
        if first is None:
            continue
        if first == one:
            out.append(v)
    out.sort()
    return out

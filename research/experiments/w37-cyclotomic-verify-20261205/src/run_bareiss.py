"""Independent exact rank over Q by faithful (Bareiss) fraction-free elimination.

Reads .npy matrices, prints rank and timing.  Run in the background; this is the
slow-but-assumption-free cross-check of the modular certificates.
"""
import sys, time
import numpy as np

sys.path.insert(0, "src")
import exactrank as ER


def main(paths):
    for path in paths:
        A = np.load(path)
        t0 = time.time()
        r = ER.bareiss_rank(A)
        dt = time.time() - t0
        print(f"{path}: shape={A.shape} bareiss_rank={r} time={dt:.1f}s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])

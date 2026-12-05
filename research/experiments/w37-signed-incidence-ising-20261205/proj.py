"""Alternating-projection search for m-ovoids via the signed incidence system.

Restated from ising.py: with y = 2x - 1, an m-ovoid of the points of W(3,q) is
exactly a y in {+-1}^V with A y = c*1, c = 2m - q - 1.  So the feasible set is
the intersection of a cube with an affine subspace,

    C = {+-1}^n            and       A_c = { z in R^n : B z = c*1 }.

Alternating projection between a cube and an affine subspace is a classical and
much stronger heuristic than single-coordinate descent, because one step moves
*every* coordinate: it is the "reflection/projection + sign" (APSM) scheme.
One step is

    z <- y - B^+ (B y - c*1)     (orthogonal projection of y onto A_c)
    y <- sign(z)                 (nearest cube vertex)

and the fixed points are exactly the solutions.  The residual
||B y - c*1||_2^2 is the same energy as before, so the two methods are directly
comparable on the same instance.

Everything is batched over independent replicas, and the population is
re-seeded from the incumbent every few steps.  No claim is made that failing to
converge means anything: this is a heuristic, and only an exact exhaustive
search can prove a negative.
"""

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
sys.path.insert(0, HERE)

import ising  # noqa: E402


def run(q, m, side, replicas=256, steps=3000, seed=0, noise=0.0, fresh_every=200):
    t0 = time.time()
    pts, lines, n = ising.build(q)
    B, blocks = ising.incidence_blocks(q, lines, n, side)
    c = 2 * m - (q + 1)
    # pseudo-inverse once: projection onto the affine set {B z = c*1}
    Bpinv = np.linalg.pinv(B)
    rng = np.random.default_rng(seed)
    Y = rng.choice(np.array([-1.0, 1.0]), size=(n, replicas))
    rhs = c * np.ones((B.shape[0], 1))

    def energy(Z):
        D = B @ Z - rhs
        return np.einsum("ij,ij->j", D, D)

    best_y, best_e = Y[:, 0].copy(), float("inf")
    e = energy(Y)
    j = int(np.argmin(e))
    if e[j] < best_e:
        best_e, best_y = float(e[j]), Y[:, j].copy()
    for t in range(steps):
        Z = Y - Bpinv @ (B @ Y - rhs)
        if noise > 0.0:
            Z = Z + noise * rng.standard_normal(Z.shape) * (1.0 - t / steps)
        Yn = np.where(Z >= 0.0, 1.0, -1.0)
        # keep the incumbent's exact coordinates if a replica did not improve
        e = energy(Yn)
        j = int(np.argmin(e))
        if e[j] < best_e:
            best_e, best_y = float(e[j]), Yn[:, j].copy()
            if best_e == 0.0:
                break
        Y = Yn
        if (t + 1) % fresh_every == 0:
            keep = int(0.5 * replicas)
            others = rng.choice(np.array([-1.0, 1.0]), size=(n, replicas - keep))
            Y = np.concatenate([np.repeat(best_y.reshape(n, 1), keep, axis=1), others], axis=1)
    bad = ising.exact_check(B, blocks, c, best_y)
    rec = {
        "q": q, "m": m, "side": side, "c": c, "n": n,
        "hemisystem_value": (q + 1) / 2,
        "method": "alternating projection + sign",
        "replicas": replicas, "steps": steps, "seed": seed, "noise": noise,
        "energy": best_e, "exact_violations": len(bad),
        "found": not bad,
        "wall_s": round(time.time() - t0, 2),
    }
    if not bad:
        chosen = ising.decode(best_y)
        ok, hist, size = ising.verify_object(q, m, side, chosen, lines, n)
        rec["solution"] = {
            "size": size, "size_expected": m * (q * q + 1),
            "histogram": {str(k): v for k, v in sorted(hist.items())},
            "verified": bool(ok), "chosen": chosen,
        }
        rec["found"] = bool(ok)
    return rec


def main(argv):
    q, m, side = int(argv[1]), int(argv[2]), argv[3]
    replicas = int(argv[4]) if len(argv) > 4 else 256
    steps = int(argv[5]) if len(argv) > 5 else 3000
    noise = float(argv[6]) if len(argv) > 6 else 0.0
    rec = run(q, m, side, replicas=replicas, steps=steps, noise=noise)
    os.makedirs(OUT, exist_ok=True)
    tag = f"proj_q{q}_m{m}_{side}_n{noise}"
    with open(os.path.join(OUT, tag + ".json"), "w") as fh:
        json.dump(rec, fh, indent=1)
    short = {k: v for k, v in rec.items() if k != "solution"}
    if "solution" in rec:
        short["solution"] = {k: v for k, v in rec["solution"].items() if k != "chosen"}
    print(json.dumps(short, indent=1))
    return 0 if rec["found"] else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

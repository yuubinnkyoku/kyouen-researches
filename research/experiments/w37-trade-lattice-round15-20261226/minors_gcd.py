"""Exact determinantal-divisor test for [K_Z:L] via gcd of exact maximal minors.

D^T is 400x1620 rank 175 with column lattice L (= row lattice of D).  The gcd
of all 175x175 minors of D^T equals the product of the nonzero Smith invariant
factors of D^T, i.e. |tors(Z^400/L)| = [K_Z:L] (L subset K_Z, K_Z primitive).
Any two maximal minors with gcd 1 certify index 1.

Note: uniformly random 175 rows of D are usually dependent (~rank107 mod p);
we therefore select an explicit 175-row basis of the row space over F_p
(p=1000003), then random 175-column subsets giving nonsingular mod-p minors,
and compute those minors exactly with GMP Bareiss.  Scratch task-66.
"""
from __future__ import annotations
import math, os, subprocess, sys, time, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
D = np.load(HERE / "data/D.npy").astype(np.int64)  # 1620 x 400
TOOL = HERE / "det_tool.exe"
P = 1000003
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 20261226
rng = np.random.default_rng(SEED)


def rank_mod(M, p=P):
    a = np.array(M, dtype=np.int64) % p
    R, C = a.shape
    r = 0
    for c in range(C):
        piv = np.nonzero(a[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + int(piv[0])
        a[[r, i]] = a[[i, r]]
        inv = pow(int(a[r, c]), p - 2, p)
        a[r] = (a[r] * inv) % p
        col = a[r + 1:, c].copy()
        rows = np.nonzero(col)[0] + r + 1
        if len(rows):
            a[rows] = (a[rows] - np.outer(a[rows, c], a[r])) % p
        r += 1
        if r == R:
            break
    return r


def select_independent_rows(M, rng):
    """Greedy: scan shuffled rows, keep ones increasing mod-p rank. Return indices."""
    order = rng.permutation(M.shape[0])
    basis = []  # reduced echelon rows in M coords
    pivcols = []
    sel = []
    for idx in order:
        v = (M[idx] % P).astype(np.int64).copy()
        for bc, pc in zip(basis, pivcols):
            if v[pc]:
                v = (v - int(v[pc]) * bc) % P
        nz = np.nonzero(v)[0]
        if len(nz):
            pc = int(nz[0])
            inv = pow(int(v[pc]), P - 2, P)
            v = (v * inv) % P
            basis.append(v)
            pivcols.append(pc)
            sel.append(int(idx))
            if len(sel) >= 175:
                break
    return sel


def det_of(sub):
    p = HERE / "data/det_sub.txt"
    with open(p, "w") as f:
        for r in sub:
            f.write(" ".join(map(str, r.tolist())) + "\n")
    env = dict(os.environ)
    env["PATH"] = r"C:\msys64\ucrt64\bin;" + env.get("PATH", "")
    out = subprocess.run([str(TOOL), str(p)], capture_output=True, text=True, timeout=240, env=env)
    if out.returncode != 0:
        raise RuntimeError(out.stderr[-500:])
    return int(out.stdout.strip()), out.stderr.strip()


def main():
    t0 = time.time()
    rows = select_independent_rows(D, rng)
    rows = sorted(rows)
    rx = rank_mod(D[rows], P)
    print(f"selected {len(rows)} rows, mod-p rank={rx}, elapsed={time.time()-t0:.1f}", flush=True)
    assert len(rows) == 175 and rx == 175
    results = []
    cur_g = 0
    trial = 0
    while trial < 6 and cur_g != 1:
        # pick random 175 columns, require nonsingular mod P first
        ok = False
        for attempt in range(40):
            cols = np.sort(rng.choice(400, size=175, replace=False))
            sub = D[np.ix_(rows, cols)]
            if rank_mod(sub, P) == 175:
                ok = True
                break
        if not ok:
            print("could not find nonsingular col subset", flush=True)
            break
        det, log = det_of(sub.astype(np.int32))
        print(f"trial {trial}: det==0? {det==0} digits={len(str(abs(det)))} gcd_so_far={cur_g} elapsed={time.time()-t0:.1f}", flush=True)
        print("  tool log:", log.replace("\n", " | "), flush=True)
        trial += 1
        if det == 0:
            continue
        cur_g = abs(det) if cur_g == 0 else math.gcd(cur_g, abs(det))
        results.append(dict(trial=trial - 1, rows=[int(x) for x in rows], cols=[int(x) for x in cols],
                            det=str(abs(det)), sign=1 if det > 0 else -1))
        print(f"  gcd now = {cur_g} ({cur_g.bit_length()} bits)", flush=True)
    out = dict(seed=SEED, mod_prime=P, row_basis_mod_p=sorted(int(x) for x in rows),
               n_rows=D.shape[0], rank=175, minors=results,
               gcd=str(cur_g), index=str(cur_g), index_is_one=(cur_g == 1),
               note="gcd of subset of maximal minors divides gcd of all maximal minors = product of nonzero SNF invariants = [K_Z:L]",
               elapsed=time.time() - t0)
    (HERE / f"minors_gcd_seed{SEED}.json").write_text(json.dumps(out, indent=1))
    print("FINAL gcd-subset(index divisor) =", cur_g, "index==1 certified:", cur_g == 1, "elapsed", time.time() - t0, flush=True)


if __name__ == "__main__":
    main()

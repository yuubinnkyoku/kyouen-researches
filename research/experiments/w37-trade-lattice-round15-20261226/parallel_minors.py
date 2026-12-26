"""Parallel independent exact maximal minors of D^T; accumulate gcd.
Usage: python parallel_minors.py parent [seeds...] | python parallel_minors.py worker SEED
Scratch task-66."""
from __future__ import annotations
import json, math, os, subprocess, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
D = np.load(HERE / "data/D.npy").astype(np.int64)
TOOL = HERE / "det_tool.exe"
P = 1000003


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
    order = rng.permutation(M.shape[0])
    basis, pivcols, sel = [], [], []
    for idx in order:
        v = (M[int(idx)] % P).astype(np.int64).copy()
        for bc, pc in zip(basis, pivcols):
            if v[pc]:
                v = (v - int(v[pc]) * bc) % P
        nz = np.nonzero(v)[0]
        if len(nz):
            pc = int(nz[0])
            v = (v * pow(int(v[pc]), P - 2, P)) % P
            basis.append(v); pivcols.append(pc); sel.append(int(idx))
            if len(sel) >= 175:
                break
    return sel


def worker(seed):
    t0 = time.time()
    rng = np.random.default_rng(seed)
    rows = sorted(select_independent_rows(D, rng))
    if len(rows) != 175 or rank_mod(D[rows], P) != 175:
        print("row basis failed", flush=True); return 2
    cols = None
    for attempt in range(60):
        cand = np.sort(rng.choice(400, 175, replace=False))
        if rank_mod(D[np.ix_(rows, cand)], P) == 175:
            cols = cand; break
    if cols is None:
        print("col basis failed", flush=True); return 3
    sub = D[np.ix_(rows, cols)].astype(np.int32)
    mp = HERE / "data" / f"minor_sub_{seed}.txt"
    with open(mp, "w") as f:
        for rr in sub:
            f.write(" ".join(map(str, rr.tolist())) + "\n")
    env = dict(os.environ)
    env["PATH"] = r"C:\msys64\ucrt64\bin;" + env.get("PATH", "")
    out = subprocess.run([str(TOOL), str(mp)], capture_output=True, text=True, timeout=180, env=env)
    if out.returncode != 0:
        print("det failed", out.stderr[-300:], flush=True); return 4
    det = abs(int(out.stdout.strip()))
    rec = dict(seed=seed, det=str(det), digits=len(str(det)), nonzero=det != 0,
               rows=rows, cols=[int(x) for x in cols], elapsed=time.time() - t0)
    (HERE / "data" / f"minor_seed{seed}.json").write_text(json.dumps(rec))
    print(f"worker seed={seed} digits={rec['digits']} nonzero={rec['nonzero']} elapsed={rec['elapsed']:.1f}", flush=True)
    return 0


def parent(seeds):
    t0 = time.time()
    procs = []
    for s in seeds:
        procs.append(subprocess.Popen([sys.executable, str(HERE / "parallel_minors.py"), "worker", str(s)]))
    for p in procs:
        p.wait()
    g = 0
    recs = []
    for s in seeds:
        fp = HERE / "data" / f"minor_seed{s}.json"
        if not fp.exists():
            continue
        r = json.loads(fp.read_text())
        recs.append(r)
        d = int(r["det"])
        if d:
            g = d if g == 0 else math.gcd(g, d)
        print(f"seed {s}: digits={r['digits']} gcd={g}", flush=True)
    oldG = 11260921191492538648198114957579310560205790
    g_with = math.gcd(g, oldG) if g else oldG
    print("gcd_new_minors =", g, flush=True)
    print("gcd_with_previous_G =", g_with, "bits", g_with.bit_length(), "elapsed", time.time() - t0, flush=True)
    out = dict(oldG=str(oldG), new_minors=recs, gcd_new=str(g), gcd_all=str(g_with), is_one=(g_with == 1),
               elapsed=time.time() - t0)
    (HERE / "parallel_minors_result.json").write_text(json.dumps(out, indent=1))
    if g_with == 1:
        print("CERTIFIED INDEX = 1 (gcd of explicit maximal minors equals 1)", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "parent":
        parent([int(x) for x in sys.argv[2:]])
    else:
        worker(int(sys.argv[2]))

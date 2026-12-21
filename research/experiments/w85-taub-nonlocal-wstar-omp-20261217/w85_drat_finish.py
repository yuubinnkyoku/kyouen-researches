"""W85: finish DRAT verification for the LP_W* UNSAT side (k=10,11,12).

W85's first pass generated the CNF and proof in output/p2207-k{k}-W1081-lp-drat/,
but proof.drat could not be written to the workspace filesystem (ENOSYS).
This writes the raw proof to /tmp, runs drat-trim there, and records a receipt.
k=12 reuses the already saved proof.drat.gz; k=10,11 regenerate it.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w85_tau import build_cnf, prep, load_kept, P, EDGES  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
TMP = Path("/tmp/w85_drat")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def cnf_bytes(cnf):
    nv = max(max(abs(l) for l in cl) for cl in cnf)
    return (f"p cnf {nv} {len(cnf)}\n" + "".join(
        " ".join(map(str, cl)) + " 0\n" for cl in cnf)).encode("ascii"), nv


def write_retry(path: Path, data: bytes):
    err = None
    for _ in range(60):
        try:
            with open(path, "wb") as f:
                f.write(data)
            return
        except OSError as e:
            err = e
            time.sleep(0.5)
    raise OSError(f"write failed: {path}: {err!r}")


def save_gz(path: Path, raw: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    err = None
    for _ in range(60):
        try:
            with path.open("wb") as f, gzip.GzipFile(filename="", fileobj=f, mode="wb", mtime=0) as z:
                z.write(raw)
            return
        except OSError as e:
            err = e
            time.sleep(0.5)
    raise OSError(f"write failed: {path}: {err!r}")


def run_k(k: int, sub):
    W = 1081
    out = HERE / "output" / f"p{P}-k{k}-W{W}-lp-drat"
    out.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    cnf, n, vals, idx = build_cnf(k, W, sub)
    raw_cnf, nv = cnf_bytes(cnf)
    cnf_path = TMP / f"k{k}.cnf"
    proof_path = TMP / f"k{k}.drat"
    write_retry(cnf_path, raw_cnf)

    # always save the exact CNF the proof refers to
    write_retry(out / "input.cnf", raw_cnf)
    save_gz(out / "input.cnf.gz", raw_cnf)

    gz = out / "proof.drat.gz"
    solve_sec = None
    if proof_path.exists():
        raw_proof = proof_path.read_bytes()
        print(f"k={k}: reusing /tmp proof ({len(raw_proof)} bytes)", flush=True)
        if not gz.exists():
            save_gz(gz, raw_proof)
    elif gz.exists():
        raw_proof = gzip.decompress(gz.read_bytes())
        print(f"k={k}: reusing saved proof ({len(raw_proof)} bytes)", flush=True)
    else:
        t0 = time.time()
        s = Cadical195(bootstrap_with=cnf, with_proof=True)
        res = s.solve()
        solve_sec = round(time.time() - t0, 2)
        assert res is False, f"expected UNSAT k={k} W={W}, got {res}"
        raw_proof = ("".join(l + "\n" for l in s.get_proof())).encode("ascii")
        s.delete()
        write_retry(proof_path, raw_proof)
        print(f"k={k}: generated proof in {solve_sec}s ({len(raw_proof)} bytes)", flush=True)
        try:
            save_gz(gz, raw_proof)
        except OSError as e:
            print(f"k={k}: gz save failed ({e!r}), raw proof kept in {proof_path}", flush=True)
    write_retry(proof_path, raw_proof)

    t1 = time.time()
    run = subprocess.run([str(DRAT_TRIM), str(cnf_path), str(proof_path)],
                         capture_output=True, text=True, timeout=3600)
    verdict = "VERIFIED" if ("s VERIFIED" in run.stdout and run.returncode == 0) else "FAILED"
    tail = (run.stdout.strip().splitlines() or [""])[-1]
    check_sec = round(time.time() - t1, 2)
    log = f"VERDICT {verdict} rc={run.returncode}\n{tail}\n{run.stderr[-500:]}\n"
    write_retry(out / "drat-trim.log", log.encode())

    receipt = {
        "p": P, "k": k, "W": W, "tau_B_wstar": True,
        "encoding": "LP_W(d): V={h-W..h}\\{d}, labels L/H/N, #N<=3, kept quadruples in V",
        "clauses_in_cnf": len(cnf), "variables": nv, "pair_vars": n,
        "solver": "Cadical195", "proof_lines": raw_proof.count(b"\n"),
        "proof_bytes": len(raw_proof),
        "proof_sha256": sha(raw_proof), "cnf_sha256": sha(raw_cnf),
        "solve_seconds": solve_sec, "check_seconds": check_sec,
        "check": {"checker": "drat-trim", "verdict": verdict, "tail": tail},
    }
    write_retry(out / "receipt.json", (json.dumps(receipt, indent=2) + "\n").encode())
    proof_path.unlink(missing_ok=True)
    print("RECEIPT " + json.dumps({kk: receipt[kk] for kk in
          ("k", "W", "clauses_in_cnf", "proof_bytes", "proof_sha256", "solve_seconds", "check_seconds")})
          + " verdict=" + verdict, flush=True)
    return receipt


def main():
    ks = [int(x) for x in sys.argv[1:]] or [10, 11, 12]
    kept, _ = load_kept(EDGES, P)
    for k in ks:
        sub = prep(k, kept)
        run_k(k, sub)
    print("DONE")


if __name__ == "__main__":
    main()

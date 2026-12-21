"""W85: independent checks for tau_B boundary decisions.

For each k with finite tau_B in w85_tau_table.json:
  - SAT side: verify the saved LP model directly against all window clauses
    (labels in {L,H,N}, #N <= 3, every kept quadruple inside V satisfied).
  - UNSAT side: rebuild LP_{W*} CNF, solve with proof, save input.cnf and
    proof.drat.gz, verify with drat-trim, write receipt.json.
Also records which added clauses at W* the LP_{W*-1} model violates, and
whether removing the W* layer restores SAT (consistency of boundary).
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
W82_DIR = HERE.parent / "w76-c4-witness-island-omp-20261217"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(W82_DIR))

from w85_tau import build_cnf, solve, prep, load_kept, P, EDGES, H  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")


def write_retry(path: Path, data, mode="w"):
    for _ in range(40):
        try:
            with open(path, mode) as f:
                f.write(data)
            return
        except OSError:
            time.sleep(0.25)
    raise OSError(f"write failed after retries: {path}")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def save_gz(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(40):
        try:
            with path.open("wb") as f, gzip.GzipFile(filename="", fileobj=f, mode="wb", mtime=0) as z:
                z.write(raw)
            return
        except OSError:
            time.sleep(0.25)
    raise OSError(f"write failed after retries: {path}")


def verify_sat_model(row, sub):
    k, W = row["k"], row["max_sat_W"]
    wit_path = HERE / "witness" / f"w85_lp_k{k}_W{W}.json"
    rec = json.loads(wit_path.read_text())
    labels = {int(v): lab for v, lab in rec["labels"].items()}
    d = H - k
    expect = [v for v in range(H - W, H + 1) if v != d]
    assert sorted(labels) == expect, "label domain mismatch"
    n_empty = sum(1 for v in labels if labels[v] == "N")
    cnf, n, vals, idx = build_cnf(k, W, sub)
    # directly evaluate each kept quadruple in V
    bad = 0
    checked = 0
    for mn, req in sub:
        if mn < H - W:
            continue
        checked += 1
        # clause encoding: lits = (-idx[v] if sign else idx[v]) OR N
        # x_v = H. sign=True (high point) -> L or N; sign=False -> H or N.
        ok = any(labels[v] == "N" or (labels[v] == "L") == sign for v, sign in req)
        if not ok:
            bad += 1
    # cross-check via CNF literal evaluation (semantic clauses come first)
    pos = {}
    for v in vals:
        i = idx[v]
        pos[i] = labels[v] == "H"
        pos[n + i] = labels[v] == "N"
    n_sem = sum(1 for mn, req in sub if mn >= H - W)
    cnf_bad = sum(1 for cl in cnf[:n_sem]
                  if not any((l > 0) == pos[abs(l)] for l in cl))
    return {"k": k, "W": W, "empty_pairs": rec.get("empty_pairs"),
            "n_empty": n_empty, "clauses_checked": checked,
            "quad_clause_violations": bad, "cnf_clause_violations": cnf_bad,
            "model_sha": rec.get("model_sha"),
            "witness_path": str(wit_path.relative_to(HERE)),
            "ok": bad == 0 and cnf_bad == 0 and n_empty <= 3}


def verify_unsat_drat(k, W, sub):
    out = HERE / "output" / f"p{P}-k{k}-W{W}-lp-drat"
    out.mkdir(parents=True, exist_ok=True)
    cnf, n, vals, idx = build_cnf(k, W, sub)
    nv = max(max(abs(l) for l in cl) for cl in cnf)
    cnf_bytes = (f"p cnf {nv} {len(cnf)}\n" + "".join(
        " ".join(map(str, cl)) + " 0\n" for cl in cnf)).encode("ascii")
    cnf_path = out / "input.cnf"
    write_retry(cnf_path, cnf_bytes, "wb")
    save_gz(out / "input.cnf.gz", cnf_bytes)
    s = Cadical195(bootstrap_with=cnf, with_proof=True)
    t0 = time.time()
    res = s.solve()
    solve_sec = round(time.time() - t0, 2)
    assert res is False, f"expected UNSAT at k={k} W={W}, got {res}"
    proof = s.get_proof()
    s.delete()
    raw = ("".join(line + "\n" for line in proof)).encode("ascii")
    save_gz(out / "proof.drat.gz", raw)
    proof_path = out / "proof.drat"
    write_retry(proof_path, raw, "wb")
    t1 = time.time()
    run = subprocess.run([str(DRAT_TRIM), str(cnf_path), str(proof_path)],
                         capture_output=True, text=True, timeout=1800)
    verdict = "VERIFIED" if ("s VERIFIED" in run.stdout and run.returncode == 0) else "FAILED"
    tail = (run.stdout.strip().splitlines() or [""])[-1]
    check_sec = round(time.time() - t1, 2)
    write_retry(out / "drat-trim.log",
                f"VERDICT {verdict} rc={run.returncode}\n{tail}\n{run.stderr[-500:]}\n")
    receipt = {
        "p": P, "k": k, "W": W, "tau_B_wstar": True,
        "encoding": "LP_W(d): V={h-W..h}\\{d}, labels L/H/N, #N<=3, kept quadruples in V",
        "clauses_in_cnf": len(cnf), "variables": nv, "pair_vars": n,
        "solver": "Cadical195", "proof_lines": len(proof), "proof_bytes": len(raw),
        "proof_sha256": sha(raw), "cnf_sha256": sha(cnf_bytes),
        "solve_seconds": solve_sec, "check_seconds": check_sec,
        "check": {"checker": "drat-trim", "verdict": verdict, "tail": tail},
    }
    write_retry(out / "receipt.json", json.dumps(receipt, indent=2) + "\n")
    proof_path.unlink(missing_ok=True)
    return receipt


def boundary_delta(k, W, sub):
    """At W, list the clauses newly entering (min pair == H-W), and how many
    the LP_{W-1} witness violates; also which pairs appear in those clauses."""
    thresh = H - W
    added = [req for mn, req in sub if mn == thresh]
    wit_path = HERE / "witness" / f"w85_lp_k{k}_W{W-1}.json"
    if not wit_path.exists():
        return {"threshold_pair": thresh, "added_clauses": len(added)}
    rec = json.loads(wit_path.read_text())
    labels = {int(v): lab for v, lab in rec["labels"].items()}
    violated = []
    fully_old = 0
    for req in added:
        if any(v not in labels for v, _ in req):
            continue
        fully_old += 1
        ok = any(labels[v] == "N" or (labels[v] == "L") == sign for v, sign in req)
        if not ok:
            violated.append([[v, "high" if sign else "low"] for v, sign in req])
    pairs_in_added = sorted({v for req in added for v, _ in req})
    return {
        "threshold_pair": thresh,
        "added_clauses": len(added),
        "added_clauses_within_prev_domain": fully_old,
        "violated_by_prev_witness": len(violated),
        "sample_violations": violated[:10],
        "added_pairs_min": pairs_in_added[0] if pairs_in_added else None,
        "added_pairs_max": pairs_in_added[-1] if pairs_in_added else None,
        "added_pairs_count": len(pairs_in_added),
        "prev_witness_empty_pairs": rec.get("empty_pairs"),
    }


def load_tables():
    table = {}
    for path in sorted((HERE / "output").glob("w85_tau_table*.json")):
        try:
            d = json.loads(path.read_text())
        except Exception:
            continue
        for k, v in d.items():
            table[k] = v
    return table


def main():
    table = load_tables()
    kept, _ = load_kept(EDGES, P)
    want = set(int(x) for x in sys.argv[1:])
    for ks, row in sorted(table.items(), key=lambda kv: int(kv[0])):
        k = int(ks)
        if want and k not in want:
            continue
        if row.get("tau_B") is None:
            continue
        sub = prep(k, kept)
        W = row["tau_B"]
        out = {"sat_checks": [], "unsat_drat": [], "boundary": {}}
        outpath = HERE / "output" / f"w85_verify_k{k}.json"
        if outpath.exists():
            out = json.loads(outpath.read_text())
        sc = verify_sat_model(row, sub)
        if not any(x.get("k") == k for x in out["sat_checks"]):
            out["sat_checks"].append(sc)
        print("SAT_CHECK " + json.dumps(sc), flush=True)
        rc = verify_unsat_drat(k, W, sub)
        entry = {kk: rc.get(kk) for kk in
                 ("p", "k", "W", "clauses_in_cnf", "variables",
                  "proof_lines", "proof_bytes", "check")}
        out["unsat_drat"] = [x for x in out["unsat_drat"] if x.get("k") != k] + [entry]
        print("DRAT " + json.dumps(entry), flush=True)
        bd = boundary_delta(k, W, sub)
        out["boundary"][k] = bd
        print("BOUNDARY " + json.dumps(bd), flush=True)
        write_retry(outpath, json.dumps(out, indent=2) + "\n")
    print("DONE")


if __name__ == "__main__":
    main()

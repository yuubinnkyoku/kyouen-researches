"""W65 (final): one 1M-conflict run on the p=2207 candidate-B (1,1,3) size-1102 CNF.

CNF identity is re-checked against the W64 sha256 at every run:
  base class CNF  e49ea0cb...  (encoder imported from W64, not copied)
  edges list      d1eb1385...  (forbidden quadruples, 639,621 lines)

Protocols
  cadical195 : pysat Cadical195 over the class CNF, solve_limited(assumptions=[B_d]),
               with_proof=True.  Proof checked by drat-trim against CNF + unit B_d.
  kissat     : standalone kissat 4.0.0 over CNF + unit B_d, proof streamed to a file.
               Proof checked by drat-trim against that same CNF.
SAT witnesses are decoded to a point set, checked clause-by-clause against the
re-derived CNF, checked against edges_2207.txt, and written out for the exact
determinant verifier (verify_witness_det).

Usage:
  uv run --locked --with python-sat==1.9.dev21 python run_one.py \
      --solver kissat --k 42 --budget 1000000
"""
from __future__ import annotations
import argparse
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

OUT = HERE / "output"
SCRATCH = HERE / "scratch"
KISSAT = HERE.parent / "w65-c4-unknown-1m-omp-20261214/kissat"
DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
DRAT_SHA = "92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a"
KISSAT_SHA = "975ad864f9543bc675baee60a327fab3295ba09950426cd3d40c1a49aefe25ea"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def save(path: Path, obj) -> None:
    # temp-file creation (O_TMPFILE) is unimplemented on this mount (OSError 38),
    # so write straight through instead of rename-into-place.
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8", newline="\n")


def snapshot(raw: bytes, path: Path) -> str:
    """Write once and verify the bytes that landed on disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or sha(path.read_bytes()) != sha(raw):
        path.write_bytes(raw)
    assert sha(path.read_bytes()) == sha(raw)
    return sha(raw)


def build():
    assert sha(W.EDGES.read_bytes()) == EDGES_SHA, "edges sha256 mismatch"
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    raw = W.dimacs(clauses, nv)
    assert sha(raw) == CNF_SHA, "base CNF sha256 mismatch"
    return edges, clauses, nv, raw


def drat_trim(cnf: Path, proof: Path, timeout: float = 3600.0):
    t0 = time.time()
    try:
        run = subprocess.run([str(DRAT_TRIM), str(cnf), str(proof)],
                             capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "TIMEOUT", "timeout", round(time.time() - t0, 3)
    ok = "s VERIFIED" in run.stdout and run.returncode == 0
    tail = (run.stdout.strip().splitlines() or [""])[-1]
    return ("VERIFIED" if ok else "FAILED"), tail, round(time.time() - t0, 3)


def check_witness(points, edges, clauses, nv, x, b):
    """Two independent checks on a decoded point set."""
    chosen = set(points)
    cs = frozenset(chosen)
    both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
    neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
    edge_hits = sum(1 for q in edges if set(q) <= cs)
    # full assignment from the point set (B/N/L/H and a_t; cardinality aux are
    # existentially fixed by the point set and are not replayed here).
    val = {}
    for i in range(1, W.H + 1):
        bo = i in cs and (W.P - i) in cs
        no = i not in cs and (W.P - i) not in cs
        lo = i in cs and not bo
        hi = (W.P - i) in cs and not bo
        for kind, t in (("B", bo), ("N", no), ("L", lo), ("H", hi)):
            val[W.v(i, kind)] = t
    aux_base = nv - (W.P - 1)
    for t in range(1, W.P):
        pair = t if t <= W.H else W.P - t
        sv = W.v(pair, "L" if t <= W.H else "H")
        val[aux_base + t] = val[sv] and not val[W.v(pair, "B")]
    # clauses that only involve defined vars; cardinality aux are skipped
    checked = 0
    bad = 0
    for cl in clauses:
        if all(abs(lit) in val for lit in cl):
            checked += 1
            if not any(val[abs(lit)] == (lit > 0) for lit in cl):
                bad += 1
    return {"witness_size": len(chosen), "contains_0": 0 in cs,
            "both": both, "neither": neither,
            "forbidden_quadruples_in_edges": edge_hits,
            "clauses_checked": checked,
            "clauses_unsatisfied": bad,
            "safe_against_edges": edge_hits == 0,
            "B_d_true": b in chosen and (W.P - b) in chosen}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=["cadical195", "kissat"], required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--timeout", type=float, default=3600.0)
    a = ap.parse_args()

    edges, clauses, nv, base = build()
    d = W.H - a.k
    b = W.v(d, "B")
    dd = OUT / f"k{a.k}-d{d}-{a.solver}-b{a.budget}"
    dd.mkdir(parents=True, exist_ok=True)
    unit = W.cnf_plus_unit(base, b)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": a.solver,
           "cnf_sha256": CNF_SHA, "edges_sha256": EDGES_SHA,
           "vars": nv, "clauses": len(clauses), "kept_edges": len(edges),
           "assumption_unit": b}
    snapshot(unit, dd / "input_unit.cnf")
    rec["input_unit_sha256"] = sha(unit)

    t0 = time.time()
    if a.solver == "cadical195":
        from pysat.solvers import Cadical195
        s = Cadical195(bootstrap_with=clauses, with_proof=True)
        s.conf_budget(a.budget)
        try:
            r = s.solve_limited(assumptions=[b])
        except Exception as exc:
            s.delete()
            rec.update({"status": "UNKNOWN", "error": f"{type(exc).__name__}: {exc}",
                        "seconds": round(time.time() - t0, 3)})
            save(dd / "receipt.json", rec)
            print(json.dumps({k: rec[k] for k in ("k", "solver", "status")}), flush=True)
            return 0
        rec["seconds"] = round(time.time() - t0, 3)
        rec["conflicts"] = s.accum_stats().get("conflicts")
        rec["protocol"] = "assump"
        rec["status"] = {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r]
        model = s.get_model() if r else None
        proof = s.get_proof() if r is False else None
        s.delete()
        if proof is not None:
            raw = "".join(line + "\n" for line in proof).encode("ascii")
            prf = dd / "proof.drat"
            prf.write_bytes(raw)
            rec.update({"proof_lines": len(proof), "proof_bytes": len(raw),
                        "proof_sha256": sha(raw)})
            verdict, tail, secs = drat_trim(dd / "input_unit.cnf", prf)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": DRAT_SHA,
                            "verdict": verdict, "seconds": secs, "tail": tail}
            # do not keep a multi-hundred MB proof twice
            gz = dd / "proof.drat.gz"
            with gz.open("wb") as fh, gzip.GzipFile(filename="", fileobj=fh,
                                                    mode="wb", mtime=0) as z:
                z.write(raw)
            prf.unlink()
        if model is not None:
            chosen = W.decode(model, W.CLASS[0])
            rec.update(check_witness(chosen, edges, clauses, nv, W.CLASS[0], b))
            rec["points"] = chosen
            (dd / "witness_points.txt").write_text(
                "\n".join(map(str, chosen)) + "\n", encoding="ascii")
    else:
        assert sha(KISSAT.read_bytes()) == KISSAT_SHA, "kissat sha256 mismatch"
        rec.update({"protocol": "unit", "kissat_sha256": KISSAT_SHA})
        cnf = dd / "input_unit.cnf"
        prf = dd / "kissat.drat"
        t0 = time.time()
        run = subprocess.run([str(KISSAT), f"--conflicts={a.budget}", "--no-binary",
                              str(cnf), str(prf)],
                             capture_output=True, text=True, timeout=a.timeout)
        rec["seconds"] = round(time.time() - t0, 3)
        rec["exit_code"] = run.returncode
        m = re.search(r"^c conflicts:\s+(\d+)", run.stdout, re.M)
        rec["conflicts"] = int(m.group(1)) if m else None
        rec["status"] = {10: "SAT", 20: "SOLVER_UNSAT", 0: "UNKNOWN"}.get(
            run.returncode, f"EXIT{run.returncode}")
        (dd / "solver.stdout").write_text(run.stdout, encoding="ascii")
        if run.returncode == 20:
            rec["proof_bytes"] = prf.stat().st_size
            rec["proof_sha256"] = sha(prf.read_bytes())
            rec["proof_lines"] = sum(1 for _ in prf.open("rb"))
            verdict, tail, secs = drat_trim(dd / "input_unit.cnf", prf)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": DRAT_SHA,
                            "verdict": verdict, "seconds": secs, "tail": tail}
            with (dd / "proof.drat.gz").open("wb") as fh, gzip.GzipFile(
                    filename="", fileobj=fh, mode="wb", mtime=0) as z:
                z.write(prf.read_bytes())
            prf.unlink()
        elif run.returncode == 10:
            lits = [int(t) for line in run.stdout.splitlines() if line.startswith("v ")
                    for t in line[2:].split() if int(t)]
            chosen = W.decode(lits, W.CLASS[0])
            rec.update(check_witness(chosen, edges, clauses, nv, W.CLASS[0], b))
            rec["points"] = chosen
            (dd / "witness_points.txt").write_text(
                "\n".join(map(str, chosen)) + "\n", encoding="ascii")
        else:
            prf.unlink(missing_ok=True)

    rec["status_pass_seconds"] = rec["seconds"]
    save(dd / "receipt.json", rec)
    print(json.dumps({k: rec.get(k) for k in (
        "k", "d", "solver", "status", "conflicts", "seconds", "proof_lines",
        "witness_size", "safe_against_edges")}), flush=True)
    if rec["status"] == "SAT":
        print(f"!!! SAT k={a.k} d={d} size={rec.get('witness_size')} "
              f"safe={rec.get('safe_against_edges')} "
              f"bad_clauses={rec.get('clauses_unsatisfied')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

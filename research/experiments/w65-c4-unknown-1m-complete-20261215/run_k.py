"""W65: one (solver, k) point at a fixed conflict budget, with proofs.

CNF identity is re-checked against the W64 sha256 at every run:
  base class CNF  e49ea0cb...  (encoder imported from W64, not copied)
  edges list      d1eb1385...  (forbidden quadruples, 639,621 lines)

Protocols
  cadical195 : pysat Cadical195 over the class CNF, solve_limited(assumptions=[B_d])
               (W64 protocol).  Proof run = fresh instance over CNF + unit B_d.
  kissat     : standalone kissat 4.0.0 over CNF + unit B_d.
On SOLVER_UNSAT the proof is saved and checked with drat-trim against CNF + unit B_d.
On SAT the point set is written out and checked by verify_witness_det (exact integer
concyclic test, no edge list) in a separate step.

Usage:
  uv run --locked --with python-sat==1.9.dev21 python run_k.py \
      --solver cadical195 --k 42 --budget 1000000
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

OUT = HERE / "output"
KISSAT = HERE.parent / "w65-c4-unknown-1m-omp-20261214/kissat"
DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
DRAT_SHA = "92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a"
KISSAT_SHA = "975ad864f9543bc675baee60a327fab3295ba09950426cd3d40c1a49aefe25ea"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def save(path: Path, obj) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8", newline="\n")
    tmp.replace(path)


def build():
    assert sha(W.EDGES.read_bytes()) == EDGES_SHA, "edges sha256 mismatch"
    clauses, nv, kept = W.build(W.P, W.load_edges(), *W.CLASS)
    raw = W.dimacs(clauses, nv)
    assert sha(raw) == CNF_SHA, "base CNF sha256 mismatch"
    return raw, clauses, kept


def drat_trim(cnf: Path, proof: Path, timeout: float = 7200):
    t0 = time.time()
    r = subprocess.run([str(DRAT_TRIM), str(cnf), str(proof)],
                       capture_output=True, text=True, timeout=timeout)
    ok = "s VERIFIED" in r.stdout and r.returncode == 0
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    return ("VERIFIED" if ok else "FAILED"), tail, round(time.time() - t0, 3)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", choices=["cadical195", "kissat"], required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--proof", action="store_true", help="also run the proof pass")
    a = ap.parse_args()

    base, clauses, kept = build()
    d = W.H - a.k
    b = W.v(d, "B")
    dd = OUT / f"k{a.k}-d{d}-{a.solver}-b{a.budget}"
    dd.mkdir(parents=True, exist_ok=True)
    rec = {"k": a.k, "d": d, "budget": a.budget, "solver": a.solver,
           "cnf_sha256": CNF_SHA, "edges_sha256": EDGES_SHA,
           "vars": 4 * W.H + W.P - 1, "clauses": len(clauses),
           "kept_edges": kept, "assumption_var": b}
    unit_cnf = W.cnf_plus_unit(base, b)
    (dd / "input_unit.cnf").write_bytes(unit_cnf)
    rec["input_unit_sha256"] = sha(unit_cnf)
    t0 = time.time()

    if a.solver == "cadical195":
        from pysat.solvers import Cadical195
        s = Cadical195(bootstrap_with=clauses, with_proof=False)
        s.conf_budget(a.budget)
        r = s.solve_limited(assumptions=[b])
        st = s.accum_stats()
        s.delete()
        rec.update({"protocol": "assump", "status":
                    {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r],
                    "conflicts": st.get("conflicts"),
                    "seconds": round(time.time() - t0, 3)})
    else:
        assert sha(KISSAT.read_bytes()) == KISSAT_SHA, "kissat sha256 mismatch"
        rec["protocol"] = "unit"
        rec["kissat_sha256"] = KISSAT_SHA
        cnf = dd / "input_unit.cnf"
        t0 = time.time()
        r = subprocess.run([str(KISSAT), f"--conflicts={a.budget}", "--no-binary", str(cnf)],
                           capture_output=True, text=True, timeout=14400)
        rec["seconds"] = round(time.time() - t0, 3)
        rec["exit_code"] = r.returncode
        m = re.search(r"^c conflicts:\s+(\d+)", r.stdout, re.M)
        rec["conflicts"] = int(m.group(1)) if m else None
        rec["status"] = {10: "SAT", 20: "SOLVER_UNSAT", 0: "UNKNOWN"}.get(
            r.returncode, f"EXIT{r.returncode}")
        (dd / "status.stdout2").write_text(r.stdout, encoding="ascii")

    rec["status_pass_seconds"] = rec["seconds"]
    if rec["status"] == "SAT":
        if a.solver == "cadical195":
            from pysat.solvers import Cadical195
            s = Cadical195(bootstrap_with=clauses)
            s.solve_limited(assumptions=[b])
            model = s.get_model(); s.delete()
        else:
            model = [int(t) for line in (dd / "status.stdout2").read_text(encoding="ascii").splitlines()
                     if line.startswith("v ") for t in line[2:].split() if int(t)]
        chosen = sorted(W.decode(model, W.CLASS[0]))
        cs = set(chosen)
        both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
        neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
        rec.update({"witness_size": len(chosen), "contains_0": 0 in cs,
                    "complete_pairs": both, "empty_pairs": neither,
                    "class": list(W.CLASS), "points": chosen,
                    "forbidden_quadruples_in_edges": sum(
                        1 for q in W.load_edges() if set(q) <= cs)})
        (dd / "witness_points.txt").write_text("\n".join(map(str, chosen)) + "\n",
                                               encoding="ascii")

    if a.solver == "cadical195" and rec["status"] == "SOLVER_UNSAT" and a.proof:
        from pysat.solvers import Cadical195
        prf = dd / "cadical195.drat"
        t1 = time.time()
        s = Cadical195(bootstrap_with=clauses, with_proof=True)
        s.conf_budget(a.budget)
        r = s.solve_limited(assumptions=[b])
        if r is False:
            proof = s.get_proof()
            s.delete()
            prf.write_text("\n".join(proof) + "\n", encoding="ascii")
            rec["proof_lines"] = len(proof)
            rec["proof_bytes"] = prf.stat().st_size
            rec["proof_run_seconds"] = round(time.time() - t1, 3)
            verdict, tail, secs = drat_trim(dd / "input_unit.cnf", prf)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": DRAT_SHA,
                            "verdict": verdict, "seconds": secs, "tail": tail,
                            "proof_sha256": sha(prf.read_bytes())}
        else:
            s.delete()
            rec["proof_rerun_status"] = "NOT_REPRODUCED"

    if a.solver == "kissat" and rec["status"] == "SOLVER_UNSAT" and a.proof:
        prf = dd / "kissat.drat"
        t1 = time.time()
        # kissat streams the proof to a file argument; a second deterministic run
        # reproduces the same refutation (conflict count is re-checked).
        r = subprocess.run([str(KISSAT), f"--conflicts={a.budget}", "--no-binary",
                            str(dd / "input_unit.cnf"), str(prf)],
                           capture_output=True, text=True, timeout=14400)
        rec["proof_run_seconds"] = round(time.time() - t1, 3)
        m = re.search(r"^c conflicts:\s+(\d+)", r.stdout, re.M)
        rec["proof_run_conflicts"] = int(m.group(1)) if m else None
        if r.returncode == 20:
            rec["proof_lines"] = sum(1 for _ in prf.open("rb"))
            rec["proof_bytes"] = prf.stat().st_size
            verdict, tail, secs = drat_trim(dd / "input_unit.cnf", prf)
            rec["check"] = {"checker": "drat-trim", "checker_sha256": DRAT_SHA,
                            "verdict": verdict, "seconds": secs, "tail": tail,
                            "proof_sha256": sha(prf.read_bytes())}
        else:
            rec["proof_rerun_status"] = f"EXIT{r.returncode}"

    rec["wall_seconds"] = round(time.time() - t0, 3)
    save(dd / f"receipt_{a.solver}_budget{a.budget}.json", rec)
    print(json.dumps({k: rec[k] for k in ("k", "d", "solver", "status", "conflicts",
                                          "seconds", "proof_lines")}), flush=True)
    print(f"  drat={(rec.get('check') or {}).get('verdict')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""W65 clean follow-up runner: one (solver, k) run at 1M conflict budget.

CNF: W64 candidate-B (1,1,3) size-1102 class for p=2207, base CNF sha256
pinned to e49ea0cb...; unit/target B_d (d = h-k) is fixed by assumption
(cadical195) or appended as unit clause (kissat).
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa

OUT = HERE / "output"
KISSAT = HERE.parent / "w65-c4-unknown-1m-omp-20261214" / "kissat"
DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
DRAT_SHA = "92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a"
KISSAT_SHA = "975ad864f9543bc675baee60a327fab3295ba09950426cd3d40c1a49aefe25ea"
P, H = W.P, W.H
CLASS = W.CLASS


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def build_cnf():
    assert sha(W.EDGES.read_bytes()) == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(P, edges, *CLASS)
    base = W.dimacs(clauses, nv)
    assert sha(base) == CNF_SHA, sha(base)
    assert nv == 14320 and len(clauses) == 62713 and kept == 31868
    return edges, clauses, nv, base


def decode_verify(model_lits, clauses, nv, d, edges, x):
    val = {abs(l): l > 0 for l in model_lits}
    assert all(v in val for v in range(1, nv + 1)), "model incomplete"
    unsat = [cl for cl in clauses if not any(val[abs(l)] == (l > 0) for l in cl)]
    chosen = sorted(W.decode(model_lits[:], 1))
    chosen_set = set(chosen)
    both = [i for i in range(1, H + 1) if i in chosen_set and (P - i) in chosen_set]
    neither = [i for i in range(1, H + 1) if i not in chosen_set and (P - i) not in chosen_set]
    bad_edges = [q for q in edges if set(q) <= chosen_set]
    out = {
        "witness_size": len(chosen),
        "points": chosen,
        "class_check": {"x": 1 if 0 in chosen_set else 0, "c": len(both), "e": len(neither),
                        "both_pairs": both, "neither_pairs": neither},
        "unit_clause_satisfied": bool(val[W.v(d, "B")]),
        "clauses_checked": len(clauses),
        "clauses_unsatisfied": len(unsat),
        "forbidden_quadruples_contained": len(bad_edges),
        "witness_verified": (not unsat and not bad_edges and val[W.v(d, "B")]
                             and len(chosen) == 1102 and 0 in chosen_set
                             and len(both) == 1 and len(neither) == 3),
    }
    return out


def run_drat(cnf_path: Path, proof_path: Path):
    t0 = time.time()
    r = subprocess.run([str(DRAT_TRIM), str(cnf_path), str(proof_path)],
                       capture_output=True, text=True, timeout=7200)
    verdict = "VERIFIED" if "s VERIFIED" in r.stdout and r.returncode == 0 else "FAILED"
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    return {"checker": "drat-trim", "checker_sha256": DRAT_SHA, "verdict": verdict,
            "check_seconds": round(time.time() - t0, 3), "tail": tail}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True, choices=["cadical195", "kissat"])
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    args = ap.parse_args()
    k = args.k
    d = H - k
    bvar = W.v(d, "B")
    edges, clauses, nv, base = build_cnf()
    dd = OUT / args.solver / f"d{d}"
    rp = dd / f"receipt_budget{args.budget}.json"
    if rp.exists():
        print(f"exists {rp}", flush=True)
        return 0
    dd.mkdir(parents=True, exist_ok=True)
    rec = {"k": k, "d": d, "budget": args.budget, "solver": args.solver,
           "protocol": "assumption B_d" if args.solver == "cadical195" else "unit",
           "cnf_sha256": CNF_SHA, "unit_clause": f"{bvar} 0",
           "assumption_unit": bvar}
    t0 = time.time()
    if args.solver == "cadical195":
        from pysat.solvers import Cadical195
        solver = Cadical195(bootstrap_with=clauses, with_proof=True)
        solver.conf_budget(args.budget)
        res = solver.solve_limited(assumptions=[bvar])
        rec["seconds"] = round(time.time() - t0, 3)
        rec["conflicts"] = solver.accum_stats().get("conflicts")
        if res is True:
            model = solver.get_model()
            rec["status"] = "SAT"
            rec.update(decode_verify(model, clauses, nv, d, edges, 1))
        elif res is None:
            rec["status"] = "UNKNOWN"
        else:
            rec["status"] = "SOLVER_UNSAT"
            proof = solver.get_proof()
            raw = "".join(l + "\n" for l in proof).encode("ascii")
            proof_path = dd / "proof.drat"
            proof_path.write_bytes(raw)
            with gzip.open(str(dd / f"proof_budget{args.budget}.drat.gz"), "wb", compresslevel=6) as z:
                z.write(raw)
            cnfp = dd / "input_plus_unit.cnf"
            cnfp.write_bytes(W.cnf_plus_unit(base, bvar))
            rec["proof_lines"] = len(proof)
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = sha(raw)
            rec["check"] = run_drat(cnfp, proof_path)
            proof_path.unlink(missing_ok=True)
            (dd / f"input_budget{args.budget}.cnf.gz").write_bytes(
                gzip.compress(W.cnf_plus_unit(base, bvar), 6))
            cnfp.unlink(missing_ok=True)
        solver.delete()
    else:
        cnf = W.cnf_plus_unit(base, bvar)
        cnfp = dd / "input_unit.cnf"
        cnfp.write_bytes(cnf)
        cmd = [str(KISSAT), f"--conflicts={args.budget}", "--no-binary", str(cnfp)]
        # status pass without proof file (Kissat writes huge proof streams even
        # on UNKNOWN); on UNSAT rerun deterministically with a proof file.
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=7200)
        rec["seconds"] = round(time.time() - t0, 3)
        rec["exit_code"] = run.returncode
        m = re.search(r"^c conflicts:\s+(\d+)", run.stdout, re.M)
        rec["conflicts"] = int(m.group(1)) if m else None
        rec["command"] = " ".join(cmd[1:])
        rec["stdout_tail"] = run.stdout.strip().splitlines()[-5:]
        rec["stderr_tail"] = run.stderr.strip().splitlines()[-5:]
        prfp = None
        if run.returncode == 20:
            prfp = dd / "kissat.drat"
            cmd2 = cmd + [str(prfp)]
            t1 = time.time()
            run = subprocess.run(cmd2, capture_output=True, text=True, timeout=7200)
            rec["proof_rerun_seconds"] = round(time.time() - t1, 3)
            rec["command"] = " ".join(cmd2[1:])
            rec["stdout_tail"] = run.stdout.strip().splitlines()[-5:]
            rec["stderr_tail"] = run.stderr.strip().splitlines()[-5:]
        if run.returncode == 10:
            lits = []
            for line in run.stdout.splitlines():
                if line.startswith("v "):
                    lits += [int(t) for t in line[2:].split()]
            rec["status"] = "SAT"
            rec.update(decode_verify(lits, clauses, nv, d, edges, 1))
            (dd / "model.stdout").write_text(run.stdout, encoding="utf-8")
        elif run.returncode == 20:
            raw = prfp.read_bytes()
            rec["status"] = "SOLVER_UNSAT"
            rec["proof_lines"] = raw.count(b"\n")
            rec["proof_bytes"] = len(raw)
            rec["proof_sha256"] = sha(raw)
            rec["check"] = run_drat(cnfp, prfp)
            with gzip.open(str(dd / f"proof_budget{args.budget}.drat.gz"), "wb", compresslevel=6) as z:
                z.write(raw)
            rec["stdout_tail"] = run.stdout.strip().splitlines()[-5:]
        else:
            rec["status"] = "UNKNOWN"
            (dd / "solver.stdout.tail").write_text(
                "\n".join(run.stdout.strip().splitlines()[-60:]) + "\n", encoding="utf-8")
        if prfp is not None:
            prfp.unlink(missing_ok=True)
    write_json(rp, rec)
    print(json.dumps({kk: rec.get(kk) for kk in
                      ("k", "d", "solver", "status", "conflicts", "seconds")}), flush=True)
    if rec.get("status") == "SAT":
        print(f"!!! SAT k={k} d={d} verified={rec.get('witness_verified')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

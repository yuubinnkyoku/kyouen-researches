"""W76: replay a decided candidate-B UNSAT point with a DRAT proof.

Same class CNF + unit B_d protocol as w76_run.py, but with_proof=True and
drat-trim verification against the exact CNF+unit used by the solver.
"""
from __future__ import annotations
import argparse, array, gzip, hashlib, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SHAPE_DIR = ROOT / "research/experiments/parabola-p2207-no-equality-witness-20261107"
sys.path.insert(0, str(SHAPE_DIR))
from search_shape_class import build  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

DRAT_TRIM = Path("/home/hatch/workspace/kyouen-omp/tasks/drat-trim-src/drat-trim")


def var(pair: int, kind: str) -> int:
    return 4 * pair - 4 + {"B": 1, "N": 2, "L": 3, "H": 4}[kind]


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def load_edges(path: Path):
    arr = array.array("H")
    for tok in path.read_bytes().split():
        arr.append(int(tok))
    if len(arr) % 4:
        raise ValueError("edge file not multiple of 4")
    return arr


def edge_iter(arr):
    for i in range(0, len(arr), 4):
        yield (arr[i], arr[i + 1], arr[i + 2], arr[i + 3])


def save_gz(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as f, gzip.GzipFile(filename="", fileobj=f, mode="wb", mtime=0) as z:
        z.write(raw)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--edges", type=Path, required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=100000)
    ap.add_argument("--outdir", type=Path, required=True)
    ap.add_argument("--check-timeout", type=float, default=1800.0)
    args = ap.parse_args()

    p, k = args.p, args.k
    h = (p - 1) // 2
    d = h - k
    x, c, e = 1, 1, 3
    out = args.outdir / f"p{p}-k{k}-d{d}-b{args.budget}-drat"
    out.mkdir(parents=True, exist_ok=True)
    arr = load_edges(args.edges)
    edges_sha = sha(args.edges.read_bytes())
    t0 = time.monotonic()
    clauses, nv, kept = build(p, edge_iter(arr), x, c, e)
    build_sec = round(time.monotonic() - t0, 3)
    unit = var(d, "B")
    clauses_unit = clauses + [[unit]]
    cnf_bytes = (f"p cnf {nv} {len(clauses_unit)}\n" + "".join(
        " ".join(map(str, cl)) + " 0\n" for cl in clauses_unit)).encode("ascii")
    cnf_path = out / "input.cnf"
    cnf_path.write_bytes(cnf_bytes)
    save_gz(out / "input.cnf.gz", cnf_bytes)

    solver = Cadical195(bootstrap_with=clauses_unit, with_proof=True)
    solver.conf_budget(args.budget)
    t1 = time.monotonic()
    res = solver.solve_limited()
    solve_sec = round(time.monotonic() - t1, 3)
    stats = solver.accum_stats()
    rec = {
        "p": p, "h": h, "k": k, "d": d, "class": [x, c, e], "size": x + c + h - e,
        "solver": "Cadical195", "solver_version": "python-sat Cadical195 (unit B_d, with_proof)",
        "protocol": "class CNF + unit clause B_d (fresh solver, conf_budget, with_proof)",
        "budget": args.budget, "conflicts": stats.get("conflicts", 0),
        "build_seconds": build_sec, "solve_seconds": solve_sec,
        "variables": nv, "clauses": len(clauses), "kept_edge_clauses": kept,
        "edges_path": str(args.edges), "edges_sha256": edges_sha,
        "edges_count": len(arr) // 4, "cnf_sha256": sha(cnf_bytes),
        "assumption_unit": unit,
    }
    if res is False:
        proof = solver.get_proof()
        raw = ("".join(line + "\n" for line in proof)).encode("ascii")
        save_gz(out / "proof.drat.gz", raw)
        proof_path = out / "proof.drat"
        proof_path.write_bytes(raw)
        rec.update({
            "status": "UNSAT",
            "proof_lines": len(proof), "proof_bytes": len(raw),
            "proof_sha256": sha(raw),
        })
        st = time.monotonic()
        try:
            run = subprocess.run([str(DRAT_TRIM), str(cnf_path), str(proof_path)],
                                 capture_output=True, text=True, timeout=args.check_timeout)
            verdict = "VERIFIED" if ("s VERIFIED" in run.stdout and run.returncode == 0) else "FAILED"
            tail = (run.stdout.strip().splitlines() or [""])[-1]
            err = run.stderr[-500:]
        except subprocess.TimeoutExpired:
            verdict, tail, err = "TIMEOUT", "", ""
        check_sec = round(time.monotonic() - st, 3)
        (out / "drat-trim.log").write_text(
            f"VERDICT {verdict} rc={run.returncode if 'run' in dir() else None}\n{tail}\n{err}\n",
            encoding="utf-8")
        rec["check"] = {"checker": "drat-trim", "checker_sha256": sha(DRAT_TRIM.read_bytes()),
                        "verdict": verdict, "check_seconds": check_sec, "tail": tail}
        proof_path.unlink(missing_ok=True)
    else:
        rec["status"] = "SAT" if res is True else "UNKNOWN"
        if res is True:
            rec["witness_note"] = "SAT in proof replay; use w76_run.py for witness"
    solver.delete()
    (out / "receipt.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({kk: rec.get(kk) for kk in
                      ("p", "k", "d", "status", "conflicts", "proof_bytes",
                       "check", "solve_seconds", "build_seconds")}, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

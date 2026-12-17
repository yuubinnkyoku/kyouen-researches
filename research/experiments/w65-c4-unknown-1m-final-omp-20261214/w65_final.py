"""W65 final: audited 1M-conflict rerun of the UNKNOWN k for the p=2207
candidate-B (1,1,3) size-1102 class.

Reuses W64's encoder (build/dimacs/load_edges) so the CNF is identical to
W64 (cnf_sha256 pinned).  For each k:
  * build CNF, append the unit clause B_d = 4d-3 (d = H-k)
  * run kissat --conflicts=<budget> unit.cnf proof.drat
  * exit 20 -> UNSAT, verify proof with the pinned drat-trim
  * exit 10 -> SAT, decode model, independently check class size, exactly
    one side per pair, B_d satisfied, and no superimposed forbidden edge
  * exit 0  -> UNKNOWN (budget exhausted); this is NOT evidence of UNSAT

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_final.py \
      --ks 7,8,9,11,12,41,42,43,44 --budget 1000000
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

KISSAT = HERE / "kissat"
DRAT_TRIM = W.DRAT_TRIM
OUT = HERE / "output"
AGG = OUT / "w65_final.json"

W64_CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
W64_EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
DRAT_TRIM_SHA = "92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def save_json(path: Path, value) -> None:
    raw = json.dumps(value, indent=1) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(30):
        tmp = path.with_suffix(path.suffix + ".tmp")
        try:
            tmp.write_text(raw, encoding="utf-8")
            tmp.replace(path)
            return
        except OSError:
            try:
                tmp.unlink()
            except OSError:
                pass
            time.sleep(0.5)
    path.write_text(raw, encoding="utf-8")


def parse_model(text: str, nv: int) -> list[int]:
    lits: list[int] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] not in "vV":
            continue
        for tok in line[1:].split():
            if tok == "0":
                break
            lit = int(tok)
            if 1 <= abs(lit) <= nv:
                lits.append(lit)
    return lits


def decode(lits: list[int]) -> list[int]:
    """Map a full model to the selected point set; return [] if malformed."""
    pos = set(x for x in lits if x > 0)
    out: list[int] = []
    for i in range(1, W.H + 1):
        base = 4 * i - 4
        B = base + 1
        L = base + 3
        H = base + 4
        got_both = B in pos
        got_low = L in pos
        got_high = H in pos
        if got_both:
            out.extend([i, W.P - i])
        elif got_low and not got_high:
            out.append(i)
        elif got_high and not got_low:
            out.append(W.P - i)
        elif not got_high and not got_low:
            raise ValueError(f"pair {i} has no side in the model")
        else:
            raise ValueError(f"pair {i} has both sides in the model")
    return out


def check_witness(points: list[int], d: int, edges) -> dict:
    """Independent, exhaustive check of the returned point set."""
    pts = sorted(set(points))
    errors = []
    if len(pts) != W.SIZE:
        errors.append(f"size {len(pts)} != {W.SIZE}")
    if len(pts) != len(points):
        errors.append("duplicate points")
    s = set(pts)
    if not (d in s and W.P - d in s):
        errors.append(f"B_d not satisfied for d={d}")
    both = 0
    for i in range(1, W.H + 1):
        lo, hi = i in s, W.P - i in s
        if lo and hi:
            both += 1
    # disjointness dominates: no two points sum to p, so size p is impossible
    bad_super = []
    for q in edges:
        if all(t in s for t in q):
            bad_super.append(list(q))
            if len(bad_super) >= 5:
                break
    if bad_super:
        errors.append(f"superimposed forbidden edge(s): {bad_super[:5]}")
    return {
        "ok": not errors,
        "errors": errors,
        "size": len(pts),
        "both_pairs": both,
        "has_d_and_p-d": (d in s and W.P - d in s),
        "points_sha256": sha((",".join(map(str, pts))).encode()),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--ks", default="7,8,9,11,12,41,42,43,44")
    ap.add_argument("--timeout", type=int, default=7200)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--agg", default="", help="aggregate json override")
    args = ap.parse_args()

    global AGG
    if args.agg:
        AGG = OUT / args.agg
    edges = W.load_edges()
    if sha(W.EDGES.read_bytes()) != W64_EDGES_SHA:
        raise SystemExit("edges sha mismatch")
    x, c, e = W.CLASS
    clauses, nv, kept = W.build(W.P, edges, x, c, e)
    cnf_bytes = W.dimacs(clauses, nv)
    cnf_sha = sha(cnf_bytes)
    if cnf_sha != W64_CNF_SHA:
        raise SystemExit(f"CNF sha mismatch: {cnf_sha}")
    meta = {
        "p": W.P, "h": W.H, "size": W.SIZE, "class": list(W.CLASS),
        "vars": nv, "clauses": len(clauses), "kept_edges": kept,
        "edges": len(edges), "edges_sha256": W64_EDGES_SHA,
        "cnf_sha256": cnf_sha, "solver": "kissat 4.0.0",
        "kissat_sha256": sha(KISSAT.read_bytes()),
        "protocol": "unit", "budget": args.budget,
        "drat_trim_sha256": DRAT_TRIM_SHA,
    }
    agg = {"meta": meta, "records": []}
    if AGG.exists():
        old = json.loads(AGG.read_text(encoding="utf-8"))
        if old.get("meta") == meta:
            agg = old
    done = {r["k"] for r in agg["records"]}

    for k in [int(t) for t in args.ks.split(",") if t.strip()]:
        d = W.H - k
        dd = OUT / f"d{d}"
        dd.mkdir(parents=True, exist_ok=True)
        if k in done and not args.force:
            print(f"k={k} already recorded", flush=True)
            continue
        bvar = 4 * d - 3
        unit_bytes = W.cnf_plus_unit(cnf_bytes, bvar)
        cnfp = dd / "unit.cnf"
        cnfp.write_bytes(unit_bytes)
        prfp = dd / "kissat.drat"
        cmd = [str(KISSAT), f"--conflicts={args.budget}",
               "--no-binary", str(cnfp), str(prfp)]
        t0 = time.monotonic()
        try:
            run = subprocess.run(cmd, capture_output=True, text=True,
                                 timeout=args.timeout)
            timed_out = False
        except subprocess.TimeoutExpired as exc:
            run = None
            timed_out = True
            stdout = (exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        secs = time.monotonic() - t0
        rec = {"k": k, "d": d, "budget": args.budget,
               "solver": "kissat 4.0.0", "protocol": "unit",
               "cnf_sha256": cnf_sha, "unit_clause": f"{bvar} 0",
               "seconds": round(secs, 3)}
        # conflict count from the final statistics block
        text = "" if run is None else run.stdout
        conflicts = None
        for line in text.splitlines():
            if line.startswith("c conflicts:"):
                try:
                    conflicts = int(line.split()[2])
                except (IndexError, ValueError):
                    pass
        rec["conflicts"] = conflicts
        if timed_out:
            rec["status"] = "TIMEOUT"
            rec["timed_out"] = True
            rec["timeout_s"] = args.timeout
        else:
            rec["exit_code"] = run.returncode
            rec["stdout_tail"] = run.stdout.splitlines()[-8:]
            rec["stderr_tail"] = run.stderr.splitlines()[-4:]
            if run.returncode == 20:
                rec["status"] = "SOLVER_UNSAT"
                rec["proof_lines"] = sum(1 for _ in prfp.open("rb"))
                rec["proof_bytes"] = prfp.stat().st_size
                rec["proof_sha256"] = sha(prfp.read_bytes())
                v = subprocess.run([str(DRAT_TRIM), str(cnfp), str(prfp)],
                                   capture_output=True, text=True, timeout=args.timeout)
                rec["check"] = {
                    "checker": "drat-trim",
                    "checker_sha256": DRAT_TRIM_SHA,
                    "verdict": "VERIFIED" if ("s VERIFIED" in v.stdout and v.returncode == 0) else "FAILED",
                    "tail": (v.stdout.splitlines() or [""])[-1],
                }
            elif run.returncode == 10:
                rec["status"] = "SAT"
                lits = parse_model(run.stdout, nv)
                try:
                    pts = decode(lits)
                except ValueError as exc:
                    rec["status"] = "SAT_MALFORMED_MODEL"
                    rec["decode_error"] = str(exc)
                    pts = []
                chk = check_witness(pts, d, edges)
                rec["witness_size"] = chk["size"]
                rec["witness_check"] = chk
                save_json(dd / "witness.json", {"points": sorted(pts), "check": chk})
            else:
                rec["status"] = "UNKNOWN"
        if rec["status"] in ("SOLVER_UNSAT",):
            keep = True
        else:
            keep = False
        # compress proof only for UNSAT (keep raw for SAT/UNKNOWN debugging)
        if keep and prfp.exists():
            raw = prfp.read_bytes()
            with gzip.open(dd / "proof.drat.gz", "wb") as gh:
                gh.write(raw)
            prfp.unlink()
        elif prfp.exists():
            prfp.unlink()
        save_json(dd / "receipt_final_budget1000000.json", rec)
        agg["records"] = [r for r in agg["records"] if r["k"] != k] + [rec]
        agg["records"].sort(key=lambda r: r["k"])
        save_json(AGG, agg)
        extra = f" check={rec['check']['verdict']}" if "check" in rec else ""
        if rec["status"].startswith("SAT"):
            extra += f" witness_ok={rec['witness_check']['ok']} size={rec['witness_size']}"
        print(f"k={k} d={d} status={rec['status']} secs={rec['seconds']} "
              f"conflicts={rec['conflicts']}{extra}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

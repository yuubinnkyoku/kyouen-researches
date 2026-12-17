#!/usr/bin/env python3
"""W62 supplementary for the p=2371/3001/4001 run.

Two independent checks, neither of which loops back through the scan driver:

  boundary  take K1_contig from a scan receipt, re-solve k=K1, K1+1, K1+2
            with NO conflict budget (Cadical195.solve), validate the SAT model
            as an equality witness, and record the DRAT proof length of UNSAT.
            This establishes whether the contiguous UNSAT window really ends.

  template  stream the edge file once, extract the top window of the actual CNF
            at k=K1-1 .. K1+3 for W=m*(k), and compare it with the p-free
            template F(k,W) (W57 lib.window_model, re-imported).  The first k
            where the two clause sets differ is k*; K1_templ = k*-1.

Template and window clause encoding follow W57 section 1 exactly: height
coordinate w <-> variable w+1, high side negative, low side positive, the
fixed-pair literal d dropped.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))

from lib import base_clauses, cnf_for_d, window_model, _validate_model  # noqa: E402
from parabola_half_bound import clauses_for_pair  # noqa: E402
from w62_compact_scan import EDGES, load_edges_compact  # noqa: E402

OUT = HERE.parent / "cross-prime-k-window-20261118/output"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mstar(k: int, wmax: int = 40) -> tuple[int, set]:
    """Smallest W with F(k,W) UNSAT.  UNKNOWN is an error, never UNSAT."""
    from pysat.solvers import Cadical195
    for W in range(wmax + 1):
        cl = window_model(k, W)
        with Cadical195(bootstrap_with=[list(c) for c in cl]) as s:
            s.conf_budget = 10_000_000
            r = s.solve_limited()
        if r is False:
            return W, cl
        if r is None:
            raise RuntimeError(f"UNKNOWN at k={k} W={W}")
    raise RuntimeError(f"no m* for k={k}")


def actual_window(p: int, path: Path, k: int, W: int) -> set:
    """Top-window clause set of the actual CNF at d=h-k (heights 0..W)."""
    h = (p - 1) // 2
    d = h - k
    keep = (h - W, h)
    out = set()
    with open(path, encoding="ascii") as f:
        for line in f:
            if not line.strip():
                continue
            req: dict[int, bool] = {}
            ok = True
            for t in (int(x) for x in line.split()):
                if t == 0:
                    continue
                v = min(t, p - t)
                sign = t > p // 2
                if v in req and req[v] != sign:
                    ok = False
                    break
                req[v] = sign
            if not ok:
                continue
            red = [(v, sg) for v, sg in req.items() if v != d]
            if not red or any(v < keep[0] for v, _ in red):
                continue
            out.add(tuple(sorted(-(h - v + 1) if sg else (h - v + 1)
                                 for v, sg in red)))
    return out


def cmd_boundary(scan_path: str, out_path: str) -> int:
    from pysat.solvers import Cadical195
    scan = json.loads(Path(scan_path).read_text(encoding="utf-8"))
    out = {}
    for key, val in scan.items():
        if key.startswith("_"):
            continue
        p, h, k1 = val["p"], (val["p"] - 1) // 2, val["K1_contig"]
        edges = load_edges_compact(EDGES[p])          # small footprint
        base = base_clauses(p, edges)
        rows = []
        for k in (k1 - 1, k1, k1 + 1, k1 + 2):
            if not 0 <= k <= h - 1:
                continue
            d = h - k
            cls = cnf_for_d(base, d)
            t0 = time.time()
            with Cadical195(bootstrap_with=[list(c) for c in cls],
                            with_proof=True) as s:
                r = s.solve()
                conf = s.accum_stats().get("conflicts")
                model = s.get_model() if r else None
                pl = len(s.get_proof()) if r is False else None
            status = "UNSAT" if r is False else ("SAT" if r else "UNKNOWN")
            row = {"k": k, "d": d, "clauses": len(cls), "status": status,
                   "conflicts": conf, "proof_lines": pl,
                   "witness_ok": (_validate_model(p, d, edges, model)
                                  if status == "SAT" else None),
                   "seconds": round(time.time() - t0, 3)}
            # clause-set identity against the audited reduction
            row["clauses_identical_clauses_for_pair"] = (
                set(cls) == set(clauses_for_pair(p, edges, d)))
            rows.append(row)
            print(f"p={p} k={k} {status} conf={conf} pl={pl} "
                  f"witness_ok={row['witness_ok']} n={len(cls)} "
                  f"wall={row['seconds']}s", flush=True)
        by_k = {r["k"]: r for r in rows}
        out[str(p)] = {
            "K1_contig_from_scan": k1,
            "rows": rows,
            "window_top_confirmed": bool(
                by_k.get(k1, {}).get("status") == "UNSAT"
                and by_k.get(k1 + 1, {}).get("status") != "UNSAT"),
            "contig_start_status_k5": None,
            "solver": "Cadical195 complete solve, no conflict budget",
            "edges_sha256": sha256(EDGES[p]),
            "at_utc": datetime.now(timezone.utc).isoformat(),
        }
    Path(out_path).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {out_path}", flush=True)
    return 0


def cmd_template(primes_csv: str, out_path: str) -> int:
    res = json.loads(Path(out_path).read_text(encoding="utf-8")) \
        if Path(out_path).exists() else {}
    for p in (int(x) for x in primes_csv.split(",")):
        h = (p - 1) // 2
        t_all = time.time()
        rows = []
        first_mismatch = None
        for k in range(4, 61):
            if k > h - 1:
                break
            W, tpl = mstar(k)
            act = actual_window(p, EDGES[p], k, W)
            ok = act == tpl
            rows.append({"k": k, "W": W, "W_gt_k": W > k,
                         "actual": len(act), "template": len(tpl),
                         "equal": ok,
                         "only_actual": len(act - tpl),
                         "only_model": len(tpl - act)})
            print(f"p={p} k={k} W={W} act={len(act)} tpl={len(tpl)} "
                  f"equal={ok} -/+={len(act - tpl)}/{len(tpl - act)}",
                  flush=True)
            if not ok and first_mismatch is None:
                first_mismatch = k
                break
        res[str(p)] = {"h": h, "kstar": first_mismatch,
                       "K1_templ": (first_mismatch - 1
                                    if first_mismatch else None),
                       "rows": rows,
                       "edges_sha256": sha256(EDGES[p]),
                       "wall_seconds": round(time.time() - t_all, 2)}
        Path(out_path).write_text(json.dumps(res, indent=1) + "\n",
                                  encoding="utf-8")
    return 0


def cmd_repro(p: int, out_path: str) -> int:
    """Independent re-derivation of the scan row for one prime.

    Uses a different code path from the scan: W57 base_clauses/cnf_for_d, then
    compares the clause set with clauses_for_pair, and re-runs the k=4..K+2
    prefix at the same 10-conflict budget so that K1_contig can be checked
    without trusting the stored scan file.
    """
    from pysat.solvers import Cadical195
    h = (p - 1) // 2
    edges = load_edges_compact(EDGES[p])
    base = base_clauses(p, edges)
    rec = {"p": p, "h": h, "edges_sha256": sha256(EDGES[p]),
           "n_edges": len(edges), "n_base": len(base), "rows": []}
    t0 = time.time()
    k = 4
    while k <= min(120, h - 1):
        d = h - k
        cls = cnf_for_d(base, d)
        with Cadical195(bootstrap_with=[list(c) for c in cls],
                        with_proof=True) as s:
            s.conf_budget = 10
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        status = "UNSAT" if r is False else ("SAT" if r else "UNKNOWN")
        rec["rows"].append({"k": k, "d": d, "clauses": len(cls),
                            "status": status, "conflicts": conf,
                            "proof_lines": pl})
        if status != "UNSAT" and k > 40:
            break
        k += 1
    contig = 3
    by_k = {r["k"]: r for r in rec["rows"]}
    while by_k.get(contig + 1, {}).get("status") == "UNSAT":
        contig += 1
    rec["K1_contig"] = contig
    rec["K1_contig_over_sqrt"] = round(contig / p ** 0.5, 6)
    rec["contig_break_k"] = contig + 1
    rec["contig_break_status"] = by_k.get(contig + 1, {}).get("status")
    rec["clause_set_matches_clauses_for_pair"] = all(
        set(cnf_for_d(base, r["d"])) == set(clauses_for_pair(p, edges, r["d"]))
        for r in rec["rows"][:3])
    rec["budget_conflicts"] = 10
    rec["wall_seconds"] = round(time.time() - t0, 2)
    rec["solver"] = "Cadical195 solve_limited, conf_budget=10"
    Path(out_path).write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    print(f"p={p} K1_contig={contig} ratio={rec['K1_contig_over_sqrt']} "
          f"break={rec['contig_break_k']}({rec['contig_break_status']}) "
          f"wall={rec['wall_seconds']}s -> {out_path}", flush=True)
    return 0


def main() -> int:
    cmd = sys.argv[1]
    if cmd == "boundary":
        return cmd_boundary(sys.argv[2], sys.argv[3])
    if cmd == "template":
        return cmd_template(sys.argv[2], sys.argv[3])
    if cmd == "repro":
        return cmd_repro(int(sys.argv[2]), sys.argv[3])
    raise SystemExit(__doc__)


if __name__ == "__main__":
    raise SystemExit(main())

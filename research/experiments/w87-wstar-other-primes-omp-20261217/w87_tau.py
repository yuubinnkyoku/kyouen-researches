"""W87: W* scan of LP_W(d) for other primes (p=2531, 2647, 3251), k=10..13.

Window definition is identical to W85/W82:
  V = {h-W..h} \\ {d}, d=h-k, h=(p-1)//2;
  labels L/H/N with #N <= 3; every kept forbidden quadruple whose
  non-{0,d} points all lie in V gets "at least one is unselected";
  N satisfies the clause on both sides.
Monotone in W; W* = minimal W with LP_W(d) UNSAT.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W82_DIR = HERE.parent / "w76-c4-witness-island-omp-20261217"
sys.path.insert(0, str(W82_DIR))

from w82_tau_binary import prep  # noqa: E402
from lp_window import load_kept  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402


def build_cnf(p: int, k: int, W: int, sub):
    h = (p - 1) // 2
    d = h - k
    vals = [v for v in range(h - W, h + 1) if v != d]
    idx = {v: i + 1 for i, v in enumerate(vals)}
    n = len(vals)
    cnf = []
    for mn, req in sub:
        if mn < h - W:
            continue
        lits = []
        for v, sign in req:
            lits.append(-idx[v] if sign else idx[v])
            lits.append(n + idx[v])
        cnf.append(lits)
    if n:
        card = CardEnc.atmost(lits=[n + i + 1 for i in range(n)], bound=3,
                              top_id=2 * n, encoding=EncType.seqcounter)
        cnf.extend(card.clauses)
    return cnf, n, vals, idx


def solve(p, k, W, sub, timeout, want_model=False):
    cnf, n, vals, idx = build_cnf(p, k, W, sub)
    t0 = time.time()
    s = Cadical195(bootstrap_with=cnf)
    timer = None
    try:
        if timeout:
            timer = threading.Timer(timeout, s.interrupt)
            timer.start()
        res = s.solve_limited()
        stats = {}
        try:
            stats = s.accum_stats()
        except Exception:
            pass
        rec = {
            "p": p, "k": k, "W": W, "h": (p - 1) // 2,
            "h_minus_W": (p - 1) // 2 - W,
            "sat": bool(res) if res is not None else None,
            "timeout": res is None,
            "clauses": len(cnf), "pair_vars": n,
            "conflicts": stats.get("conflicts"),
            "seconds": round(time.time() - t0, 2),
        }
        if res is True and want_model:
            model = s.get_model()
            pos = {x for x in model if x > 0}
            labels = {}
            for v, i in idx.items():
                if n + i in pos:
                    labels[v] = "N"
                elif i in pos:
                    labels[v] = "H"
                else:
                    labels[v] = "L"
            rec["empty_pairs"] = sorted(v for v, lab in labels.items() if lab == "N")
            rec["h_minus_empty"] = [(p - 1) // 2 - v for v in rec["empty_pairs"]]
            rec["n_empty"] = len(rec["empty_pairs"])
            rec["labels"] = {str(v): labels[v] for v in sorted(labels)}
            rec["model_sha"] = hashlib.sha256(
                json.dumps([labels[v] for v in sorted(labels)]).encode()).hexdigest()
        return rec
    finally:
        if timer:
            timer.cancel()
        s.delete()


def verify_sat(p, k, W, sub, labels):
    h = (p - 1) // 2
    d = h - k
    expect = [v for v in range(h - W, h + 1) if v != d]
    if sorted(labels) != expect:
        return {"ok": False, "reason": "domain_mismatch"}
    if sum(1 for v in labels if labels[v] == "N") > 3:
        return {"ok": False, "reason": "too_many_N"}
    bad = 0
    checked = 0
    for mn, req in sub:
        if mn < h - W:
            continue
        checked += 1
        ok = any(labels[v] == "N" or (labels[v] == "L") == sign
                 for v, sign in req)
        if not ok:
            bad += 1
    return {"ok": bad == 0, "checked_clauses": checked, "violations": bad}


def write_retry(path: Path, text: str):
    for _ in range(60):
        try:
            path.write_text(text)
            return
        except OSError:
            time.sleep(0.5)
    raise OSError(f"write failed: {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--edges", required=True)
    ap.add_argument("--ks", default="10,11,12,13")
    ap.add_argument("--timeout", type=float, default=240.0,
                    help="per-probe wall timeout in seconds (0=none)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    p = args.p
    h = (p - 1) // 2
    ks = [int(x) for x in args.ks.split(",")]
    kept, nraw = load_kept(Path(args.edges), p)
    print(f"p={p} h={h} kept={len(kept)} raw={nraw}", flush=True)
    cache_path = HERE / "output" / "w87_probe_cache.jsonl"
    cache = {}
    if cache_path.exists():
        for line in cache_path.read_text().splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("timeout"):
                continue
            cache[(r["p"], r["k"], r["W"])] = r

    def append(rec):
        keep = {k: v for k, v in rec.items() if k != "labels"}
        for _ in range(20):
            try:
                with cache_path.open("a") as f:
                    f.write(json.dumps(keep) + "\n")
                return
            except OSError:
                time.sleep(0.5)

    def probe(k, W, sub, want_model=False):
        key = (p, k, W)
        if key in cache and not want_model:
            return cache[key]
        rec = solve(p, k, W, sub, args.timeout, want_model=want_model)
        if not rec["timeout"]:
            cache[key] = rec
        append(rec)
        print(json.dumps({kk: rec.get(kk) for kk in
                          ("p", "k", "W", "sat", "timeout", "clauses",
                           "conflicts", "seconds")}), flush=True)
        return rec

    outpath = Path(args.out)
    table = {}
    if outpath.exists():
        old = json.loads(outpath.read_text())
        for k, v in old.items():
            if isinstance(k, str) and k.isdigit():
                table[k] = v
    for k in ks:
        sub = prep(k, kept, p=p)
        t0 = time.time()
        # doubling then bisect, same shape as w85_tau.find_wstar
        r = probe(k, 0, sub)
        if r["timeout"]:
            row = {"k": k, "tau_B": None, "status": "UNKNOWN",
                   "reason": "timeout at W=0", "p": p}
            table[str(k)] = row
            write_retry(outpath, json.dumps(table, indent=2) + "\n")
            continue
        if not r["sat"]:
            row = {"k": k, "tau_B": 0, "max_sat_W": None,
                   "status": "UNSAT_at_W0", "p": p}
            table[str(k)] = row
            write_retry(outpath, json.dumps(table, indent=2) + "\n")
            continue
        lo = 0
        hi = 1
        status = None
        while hi <= h:
            r = probe(k, hi, sub)
            if r["timeout"]:
                status = "UNKNOWN"
                break
            if not r["sat"]:
                break
            lo = hi
            if hi == h:
                status = "FULL_WINDOW_SAT"
                hi = None
                break
            hi = min(h, hi * 2)
        if status is not None:
            row = {"k": k, "tau_B": None, "max_sat_W": lo,
                   "status": status, "p": p}
            table[str(k)] = row
            write_retry(outpath, json.dumps(table, indent=2) + "\n")
            continue
        if hi is None:
            continue
        # lo SAT, hi UNSAT; bisect
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            r = probe(k, mid, sub)
            if r["timeout"]:
                status = "UNKNOWN"
                break
            if r["sat"]:
                lo = mid
            else:
                hi = mid
        if status == "UNKNOWN":
            row = {"k": k, "tau_B": None, "bracket": [lo, hi],
                   "status": "UNKNOWN", "p": p,
                   "elapsed_seconds": round(time.time() - t0, 2)}
            table[str(k)] = row
            write_retry(outpath, json.dumps(table, indent=2) + "\n")
            print("ROW " + json.dumps(row), flush=True)
            continue
        wstar, maxsat = hi, lo
        lo_rec = probe(k, maxsat, sub, want_model=True)
        up_rec = probe(k, wstar, sub)
        labels = {int(v): lab for v, lab in lo_rec.get("labels", {}).items()}
        ver = verify_sat(p, k, maxsat, sub, labels)
        row = {
            "k": k, "p": p, "tau_B": wstar, "max_sat_W": maxsat,
            "threshold_pair": h - wstar,
            "h": h,
            "wstar_clauses": up_rec.get("clauses"),
            "new_at_wstar": {
                "threshold_pair": h - wstar,
                "added_clauses": sum(1 for mn, _ in sub if mn == h - wstar),
                "added_pairs": sorted({v for mn, req in sub
                                       if mn == h - wstar for v, _ in req}),
            },
            "sat_verify": ver,
            "sat_empty_pairs": lo_rec.get("empty_pairs"),
            "sat_h_minus_empty": lo_rec.get("h_minus_empty"),
            "status": "DECIDED",
            "elapsed_seconds": round(time.time() - t0, 2),
        }
        if ver.get("ok") and lo_rec.get("labels"):
            wpath = HERE / "witness" / f"w87_p{p}_k{k}_W{maxsat}.json"
            write_retry(wpath, json.dumps(lo_rec, indent=2) + "\n")
            row["witness"] = str(wpath)
        table[str(k)] = row
        write_retry(outpath, json.dumps(table, indent=2) + "\n")
        print("ROW " + json.dumps(row), flush=True)
    print("DONE " + args.out, flush=True)


if __name__ == "__main__":
    main()

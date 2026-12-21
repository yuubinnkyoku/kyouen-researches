"""W85: exact tau_B (minimal W with LP_W(d) UNSAT) for p=2207, k=9..13.

Reuses the W82 LP_W encoding (w82_tau_binary.prep/solve_W) but adds:
  - probe cache (JSONL) so reruns are cheap,
  - strict SAT/UNSAT boundary verification,
  - model capture (empty pairs / labels) for the SAT side,
  - CNF export + DRAT proof for the UNSAT side (w85_proof.py).

LP_W(d): V = {h-W..h} \\ {d}, each pair label in {L,H,N}, #N <= 3,
all kept forbidden quadruples whose non-{0,d} points lie inside V imposed.
Monotone in W, so the minimal UNSAT W is tau_B.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W82_DIR = HERE.parent / "w76-c4-witness-island-omp-20261217"
sys.path.insert(0, str(W82_DIR))

from w82_tau_binary import prep, P, EDGES  # noqa: E402
from lp_window import load_kept  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

H = (P - 1) // 2


def build_cnf(k: int, W: int, sub):
    """Return (cnf, n, vals, idx) for LP_W(d)."""
    d = H - k
    vals = [v for v in range(H - W, H + 1) if v != d]
    idx = {v: i + 1 for i, v in enumerate(vals)}
    n = len(vals)
    cnf = []
    for mn, req in sub:
        if mn < H - W:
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


def solve(k, W, sub, want_model=False, want_proof=False, budget=0):
    cnf, n, vals, idx = build_cnf(k, W, sub)
    t0 = time.time()
    s = Cadical195(bootstrap_with=cnf, with_proof=want_proof)
    if budget:
        s.conf_budget(budget)
        res = s.solve_limited()
    else:
        res = s.solve()
    sec = round(time.time() - t0, 2)
    stats = {}
    try:
        stats = s.accum_stats()
    except Exception:
        pass
    rec = {
        "k": k, "W": W, "sat": bool(res) if res is not None else None,
        "clauses": len(cnf), "pair_vars": n,
        "conflicts": stats.get("conflicts"), "seconds": sec,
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
        rec["h_minus_empty"] = [H - v for v in rec["empty_pairs"]]
        rec["n_empty"] = len(rec["empty_pairs"])
        rec["labels"] = {str(v): labels[v] for v in sorted(labels)}
        rec["model_sha"] = __import__("hashlib").sha256(
            json.dumps([labels[v] for v in sorted(labels)]).encode()).hexdigest()
    if want_proof:
        rec["_solver"] = s  # caller must delete
        return rec
    s.delete()
    return rec


CACHE_PATH = Path(__import__("os").environ.get(
    "W85_CACHE", str(HERE / "output" / "w85_probe_cache.jsonl")))


def load_tables_json():
    out = {}
    for p in sorted((HERE / "output").glob("w85_tau_table*.json")):
        if p.name == "w85_tau_table.json":
            continue
        try:
            out.update(json.loads(p.read_text()))
        except Exception:
            pass
    return out


def load_cache():
    cache = {}
    if CACHE_PATH.exists():
        for line in CACHE_PATH.read_text().splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            cache[(r["k"], r["W"])] = r
    return cache


def append_cache(rec):
    keep = {k: v for k, v in rec.items() if k != "labels"}
    for _ in range(20):
        try:
            with CACHE_PATH.open("a") as f:
                f.write(json.dumps(keep) + "\n")
            return
        except OSError:
            time.sleep(0.5)


def write_retry(path, text, mode="w"):
    for _ in range(40):
        try:
            with open(path, mode) as f:
                f.write(text)
            return
        except OSError:
            time.sleep(0.25)
    raise OSError(f"write failed after retries: {path}")


def probe(k, W, sub, cache, want_model=False):
    key = (k, W)
    if key in cache and not want_model:
        return cache[key]
    rec = solve(k, W, sub, want_model=want_model)
    cache[key] = rec
    append_cache(rec)
    print(json.dumps({kk: rec[kk] for kk in
                      ("k", "W", "sat", "clauses", "conflicts", "seconds")}), flush=True)
    return rec


def find_wstar(k, sub, cache, h=H):
    if not probe(k, 0, sub, cache)["sat"]:
        return 0, None
    lo = 0
    hi = 1
    while hi <= h:
        r = probe(k, hi, sub, cache)
        if not r["sat"]:
            break
        lo = hi
        if hi == h:
            return None, lo
        hi = min(h, hi * 2)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if probe(k, mid, sub, cache)["sat"]:
            lo = mid
        else:
            hi = mid
    return hi, lo


def new_clause_info(k, W, sub):
    """Clauses that appear exactly at W (min pair == H-W)."""
    thresh = H - W
    added = [req for mn, req in sub if mn == thresh]
    pairs = sorted({v for req in added for v, _ in req})
    return {"threshold_pair": thresh, "added_clauses": len(added),
            "added_pairs": pairs[:40]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="9,10,11,12,13")
    ap.add_argument("--out", default=str(HERE / "output" / "w85_tau_table.json"))
    args = ap.parse_args()
    ks = [int(x) for x in args.ks.split(",")]
    kept, nraw = load_kept(EDGES, P)
    cache = load_cache()
    table = {}
    for k in ks:
        sub = prep(k, kept)
        t0 = time.time()
        wstar, maxsat = find_wstar(k, sub, cache)
        row = {"k": k, "tau_B": wstar, "max_sat_W": maxsat,
               "elapsed_seconds": round(time.time() - t0, 2)}
        if wstar is not None:
            # strict verification + model/witness on the SAT side
            lo_rec = probe(k, maxsat, sub, cache, want_model=True)
            up_rec = probe(k, wstar, sub, cache)
            row["verify"] = {"max_sat": lo_rec["sat"], "min_unsat": (not up_rec["sat"]),
                             "sat_model_empty_pairs": lo_rec.get("empty_pairs")}
            row["wstar_clauses"] = up_rec["clauses"]
            row["new_at_wstar"] = new_clause_info(k, wstar, sub)
            if maxsat is not None:
                row["sat_witness"] = {kk: lo_rec.get(kk) for kk in
                                      ("k", "W", "labels", "empty_pairs",
                                       "h_minus_empty", "model_sha", "clauses")}
                wp = HERE / "witness" / f"w85_lp_k{k}_W{maxsat}.json"
                write_retry(wp, json.dumps(lo_rec, indent=2) + "\n")
        else:
            up_rec = probe(k, H, sub, cache, want_model=True)
            row["full_window_sat"] = up_rec["sat"]
            row["full_window_empty_pairs"] = up_rec.get("empty_pairs")
        table[k] = row
        write_retry(Path(args.out), json.dumps(table, indent=2) + "\n")
        write_retry(HERE / "output" / "w85_tau_table.json",
                    json.dumps({**load_tables_json(), **table}, indent=2) + "\n")
        print("ROW " + json.dumps(row), flush=True)
    print("DONE")


if __name__ == "__main__":
    main()

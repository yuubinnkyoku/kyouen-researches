"""W87: scan LP_W(d) W* for p=2531,2647,3251, k=10..13 (same window as W85).

LP_W(d): h=(p-1)/2, d=h-k, V={h-W..h}\\{d}, labels L/H/N, #N<=3,
all kept forbidden quadruples whose non-{0,d} pairs lie in V imposed.
Monotone in W; W* = min W with UNSAT (None if full window SAT).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W76_DIR = HERE.parent / "w76-c4-witness-island-omp-20261217"
sys.path.insert(0, str(W76_DIR))

from lp_window import load_kept  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
EDGE_PATHS = {
    2531: Path("/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt"),
    2647: ROOT / "research/experiments/w47-conjectures-omp-20261119/edges_2647.txt",
    3251: Path("/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt"),
}


def prep(k, kept, p):
    h = (p - 1) // 2
    d = h - k
    sub = []
    for q in kept:
        req = {}
        ok = True
        for t in q:
            if t == 0 or min(t, p - t) == d:
                continue
            v = min(t, p - t)
            sign = t > h
            if v in req and req[v] != sign:
                ok = False
                break
            req[v] = sign
        if ok and req:
            sub.append((min(req), tuple(req.items())))
    return sub


def build_cnf(p, k, W, sub):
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


def solve(p, k, W, sub, want_model=False):
    cnf, n, vals, idx = build_cnf(p, k, W, sub)
    t0 = time.time()
    s = Cadical195(bootstrap_with=cnf)
    res = s.solve()
    sec = round(time.time() - t0, 2)
    stats = {}
    try:
        stats = s.accum_stats()
    except Exception:
        pass
    rec = {
        "p": p, "k": k, "W": W, "sat": bool(res),
        "clauses": len(cnf), "pair_vars": n,
        "conflicts": stats.get("conflicts"), "seconds": sec,
    }
    if res and want_model:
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
    s.delete()
    return rec


def _write_once(path: Path, text, mode):
    with open(path, mode) as f:
        f.write(text)


def write_retry(path: Path, text, mode="w"):
    path.parent.mkdir(parents=True, exist_ok=True)
    last = None
    for _ in range(120):
        try:
            _write_once(path, text, mode)
            return
        except OSError as e:
            last = e
            time.sleep(0.25)
    # fallback: write to /tmp then copy (filesystem occasionally returns ENOSYS)
    import shutil
    tmp = Path("/tmp") / f"w87_fallback_{os.getpid()}_{path.name}"
    for _ in range(120):
        try:
            _write_once(tmp, text, "w")
            break
        except OSError as e:
            last = e
            time.sleep(0.25)
    else:
        raise OSError(f"write failed after retries: {path}: {last!r}")
    for _ in range(120):
        try:
            shutil.copyfile(tmp, path)
            tmp.unlink(missing_ok=True)
            return
        except OSError as e:
            last = e
            time.sleep(0.25)
    raise OSError(f"write failed after retries: {path}: {last!r}")


class Runner:
    def __init__(self, p, kept, tag):
        self.p = p
        self.kept = kept
        self.h = (p - 1) // 2
        self.subs = {}
        self.cache_path = HERE / "output" / f"w87_cache_p{p}_{tag}.jsonl"
        self.cache = {}
        if self.cache_path.exists():
            for line in self.cache_path.read_text().splitlines():
                if line.strip():
                    r = json.loads(line)
                    self.cache[(r["k"], r["W"])] = r

    def sub(self, k):
        if k not in self.subs:
            self.subs[k] = prep(k, self.kept, self.p)
        return self.subs[k]

    def probe(self, k, W, want_model=False):
        key = (k, W)
        if key in self.cache and not want_model:
            return self.cache[key]
        rec = solve(self.p, k, W, self.sub(k), want_model=want_model)
        keep = {kk: vv for kk, vv in rec.items() if kk != "labels"}
        self.cache[key] = rec
        lines = []
        for r in self.cache.values():
            keep_r = {kk: vv for kk, vv in r.items() if kk != "labels"}
            lines.append(json.dumps(keep_r))
        try:
            write_retry(self.cache_path, "\n".join(lines) + "\n", "w")
        except OSError as e:
            print(f"CACHE_WRITE_FAIL {e!r}", flush=True)
        print(json.dumps({kk: rec.get(kk) for kk in
                          ("p", "k", "W", "sat", "clauses", "pair_vars",
                           "conflicts", "seconds")}), flush=True)
        return rec

    def bounds(self, k):
        sat = [W for (kk, W), r in self.cache.items() if kk == k and r["sat"]]
        uns = [W for (kk, W), r in self.cache.items() if kk == k and not r["sat"]]
        lo = max(sat) if sat else None
        hi = min(uns) if uns else None
        return lo, hi

    def find_wstar(self, k, hint=None):
        lo, hi = self.bounds(k)
        if lo is not None and hi is not None and lo + 1 == hi:
            return hi, lo
        # Optional hint check (previous k boundary): bracket around hint.
        if hint is not None:
            self.probe(k, hint)
            lo, hi = self.bounds(k)
            if lo is not None and hi is not None and lo + 1 == hi:
                return hi, lo
            if hi is None or (lo is not None and lo >= hint):
                # need UNSAT above: step up from hint
                w = max(hint, lo if lo is not None else hint)
                while hi is None:
                    if w >= self.h:
                        r = self.probe(k, self.h)
                        if r["sat"]:
                            return None, self.h
                        break
                    w = min(self.h, w + max(1, (self.h - w) // 2 if w > hint and w < self.h - 1 else 1))
                    self.probe(k, w)
                    lo, hi = self.bounds(k)
            if lo is None:
                # need SAT below: step down from hi
                w = hi - 1
                while w > 0 and lo is None:
                    self.probe(k, w)
                    lo, hi = self.bounds(k)
                    if lo is None:
                        w = w // 2 if w > 60 else w - 1
                if lo is None:
                    self.probe(k, 0)
                    lo, hi = self.bounds(k)
            lo = lo if lo is not None else -1
            if hi is not None:
                while lo + 1 < hi:
                    mid = (lo + hi) // 2
                    r = self.probe(k, mid)
                    if r["sat"]:
                        lo = mid
                    else:
                        hi = mid
                return hi, lo
        # Establish a SAT lower bound and UNSAT upper bound.
        if lo is None:
            r = self.probe(k, min(60, self.h))
            lo, hi = self.bounds(k)
            if lo is None:
                # W=60 UNSAT -> bisect [ -1 sentinel, hi ]
                lo = -1
        # If no UNSAT yet, exponential search upward from max(lo,1).
        if hi is None:
            w = max(lo, 1)
            while hi is None:
                if w >= self.h:
                    r = self.probe(k, self.h)
                    if r["sat"]:
                        return None, self.h
                    break
                w = min(self.h, max(w * 2, w + 1))
                r = self.probe(k, w)
            lo, hi = self.bounds(k)
            if lo is None:
                lo = -1
        # Bisect between lo (SAT, or -1) and hi (UNSAT)
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            r = self.probe(k, mid)
            if r["sat"]:
                lo = mid
            else:
                hi = mid
        return hi, lo


def verify_sat(p, k, W, rec, sub):
    h = (p - 1) // 2
    d = h - k
    labels = {int(v): lab for v, lab in rec["labels"].items()}
    expect = [v for v in range(h - W, h + 1) if v != d]
    assert sorted(labels) == expect, "label domain mismatch"
    n_empty = sum(1 for lab in labels.values() if lab == "N")
    cnf, n, vals, idx = build_cnf(p, k, W, sub)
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
    pos = {}
    for v in vals:
        i = idx[v]
        pos[i] = labels[v] == "H"
        pos[n + i] = labels[v] == "N"
    n_sem = sum(1 for mn, req in sub if mn >= h - W)
    cnf_bad = sum(1 for cl in cnf[:n_sem]
                  if not any((l > 0) == pos[abs(l)] for l in cl))
    return {"k": k, "W": W, "empty_pairs": rec.get("empty_pairs"),
            "n_empty": n_empty, "clauses_checked": checked,
            "quad_clause_violations": bad, "cnf_clause_violations": cnf_bad,
            "model_sha": rec.get("model_sha"),
            "ok": bad == 0 and cnf_bad == 0 and n_empty <= 3}


def new_clause_info(p, k, W, sub):
    h = (p - 1) // 2
    thresh = h - W
    added = [req for mn, req in sub if mn == thresh]
    pairs = sorted({v for req in added for v, _ in req})
    all_have_thresh = all(any(v == thresh for v, _ in req) for req in added) if added else False
    return {"threshold_pair": thresh, "added_clauses": len(added),
            "all_added_contain_threshold_pair": all_have_thresh,
            "added_pairs_count": len(pairs),
            "added_pairs": pairs[:60]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--ks", default="10,11,12,13")
    ap.add_argument("--tag", default="main")
    ap.add_argument("--hint-plateau", action="store_true")
    ap.add_argument("--max-seconds", type=float, default=0)
    args = ap.parse_args()
    p = args.p
    ks = [int(x) for x in args.ks.split(",")]
    edges = EDGE_PATHS[p]
    kept, nraw = load_kept(edges, p)
    print(f"p={p} edges={nraw} kept={len(kept)} h={(p-1)//2}", flush=True)
    runner = Runner(p, kept, args.tag)
    table_path = HERE / "output" / f"w87_tau_p{p}_{args.tag}.json"
    table = json.loads(table_path.read_text()) if table_path.exists() else {}
    t_start = time.time()
    first_wstar = None
    for i, k in enumerate(ks):
        if args.max_seconds and time.time() - t_start > args.max_seconds:
            print(f"TIME_LIMIT before k={k}", flush=True)
            break
        hint = None
        if args.hint_plateau and k in (11, 12) and first_wstar is not None and first_wstar > 100:
            hint = first_wstar
        t0 = time.time()
        wstar, maxsat = runner.find_wstar(k, hint=hint)
        row = {"p": p, "k": k, "h": runner.h, "tau_B": wstar,
               "max_sat_W": maxsat,
               "elapsed_seconds": round(time.time() - t0, 2)}
        if wstar is not None:
            lo_rec = runner.probe(k, maxsat, want_model=True)
            up_rec = runner.probe(k, wstar)
            ver = verify_sat(p, k, maxsat, lo_rec, runner.sub(k))
            wp = HERE / "witness" / f"w87_lp_p{p}_k{k}_W{maxsat}.json"
            write_retry(wp, json.dumps(lo_rec, indent=2) + "\n")
            row["verify"] = {
                "max_sat": lo_rec["sat"], "min_unsat": (not up_rec["sat"]),
                "sat_check": ver, "witness_path": str(wp.relative_to(HERE)),
            }
            row["wstar_clauses"] = up_rec["clauses"]
            row["wstar_pair_vars"] = up_rec["pair_vars"]
            row["wstar_conflicts"] = up_rec.get("conflicts")
            row["new_at_wstar"] = new_clause_info(p, k, wstar, runner.sub(k))
            if first_wstar is None:
                first_wstar = wstar
        else:
            up_rec = runner.probe(k, runner.h, want_model=True)
            row["full_window_sat"] = up_rec["sat"]
        table[str(k)] = row
        write_retry(table_path, json.dumps(table, indent=2) + "\n")
        print("ROW " + json.dumps(row), flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()

"""Round10 direct CaDiCaL195 split test for every second-generation new m4 mask.

For a 200-line m4 cover C, variables x_L (one per selected line) and for each
of the 400 points p with its four C-lines a,b,c,d, add the 8 length-3 clauses
expressing "exactly two of a,b,c,d are true":
  at least 2: (a|b|c),(a|b|d),(a|c|d),(b|c|d)
  at most 2 : (~a|~b|~c),(~a|~b|~d),(~a|~c|~d),(~b|~c|~d)
=> 200 vars, 3200 clauses. SAT means C splits into two 100-line 2-covers
(X = true vars, Y = false vars); each positive is checked geometrically.
UNSAT means C is unsplittable. All masks (both complement members) are tested.
"""
from __future__ import annotations
import argparse, gzip, json, time
from pathlib import Path
from pysat.solvers import Cadical195

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"

G_PT_LINES = None
G_LINES = None


def init_worker():
    global G_PT_LINES, G_LINES
    geo = json.load(open(GEOM))
    G_LINES = [tuple(L) for L in geo["lines"]]
    G_PT_LINES = [[] for _ in range(400)]
    for l, L in enumerate(G_LINES):
        for p in L:
            G_PT_LINES[p].append(l)


def build_cnf(mask):
    lines = [i for i in range(400) if (mask >> i) & 1]
    assert len(lines) == 200, len(lines)
    var = {l: i + 1 for i, l in enumerate(lines)}
    clauses = []
    for p in range(400):
        inc = [l for l in G_PT_LINES[p] if (mask >> l) & 1]
        assert len(inc) == 4, (p, inc)
        a, b, c, d = [var[l] for l in inc]
        clauses += [[a, b, c], [a, b, d], [a, c, d], [b, c, d],
                    [-a, -b, -c], [-a, -b, -d], [-a, -c, -d], [-b, -c, -d]]
    assert len(clauses) == 3200
    return lines, clauses


def check_split(mask, var_true_line_set):
    """Verify true-var lines X and complement Y=C\\X are 100-line 2-covers."""
    X = var_true_line_set
    C = {i for i in range(400) if (mask >> i) & 1}
    Y = C - X
    if len(X) != 100 or len(Y) != 100:
        return False, f"bad sizes {len(X)} {len(Y)}"
    for p in range(400):
        cx = sum(1 for l in G_PT_LINES[p] if l in X)
        cy = sum(1 for l in G_PT_LINES[p] if l in Y)
        if cx != 2 or cy != 2:
            return False, f"point {p} loads X={cx} Y={cy}"
    return True, "valid"


def solve_one(mask):
    lines, clauses = build_cnf(mask)
    with Cadical195(bootstrap_with=clauses) as solver:
        sat = solver.solve()
        if not sat:
            return dict(mask=hex(mask), sat=False)
        model = solver.get_model()
    true_vars = {v for v in model if v > 0}
    X = {lines[i - 1] for i in true_vars if 1 <= i <= 200}
    ok, why = check_split(mask, X)
    if not ok:
        return dict(mask=hex(mask), sat=True, witness_valid=False, error=why)
    comp = ((1 << 400) - 1) ^ mask
    return dict(mask=hex(mask), sat=True, witness_valid=True, X_lines=sorted(X),
                Y_lines=sorted(({i for i in range(400) if (mask >> i) & 1}) - X),
                X_mask=hex(sum(1 << l for l in X)), Y_mask=hex(sum(1 << l for l in (({i for i in range(400) if (mask >> i) & 1}) - X))),
                complement_mask=hex(comp))


def work(items):
    return [solve_one(m) for m in items]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--masks", default="new_gen2_all_unique_masks.txt")
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--out", default="split_gen2_result.json")
    args = ap.parse_args()
    t0 = time.time()
    with open(HERE / args.masks) as f:
        masks = [int(line.strip(), 16) for line in f if line.strip()]
    print(f"split test masks {len(masks)} solver pysat Cadical195 procs={args.procs}", flush=True)
    results = []
    if args.procs > 1:
        import multiprocessing as mp
        chunks = [masks[i:i + 100] for i in range(0, len(masks), 100)]
        with mp.Pool(args.procs, initializer=init_worker) as pool:
            for ri, res in enumerate(pool.imap(work, chunks)):
                results.extend(res)
                nsat = sum(1 for r in results if r["sat"])
                print(f"tested {len(results)}/{len(masks)} sat={nsat} elapsed={time.time()-t0:.1f}s", flush=True)
                # save incrementally so any positive is durable immediately
                if nsat:
                    (HERE / "split_gen2_POSITIVE.json").write_text(json.dumps([r for r in results if r["sat"]], indent=1))
    else:
        init_worker()
        for i, m in enumerate(masks):
            results.append(solve_one(m))
            if (i + 1) % 250 == 0:
                print(f"tested {i+1}/{len(masks)} sat={sum(1 for r in results if r['sat'])} elapsed={time.time()-t0:.1f}s", flush=True)
            if results[-1]["sat"]:
                (HERE / "split_gen2_POSITIVE.json").write_text(json.dumps([r for r in results if r["sat"]], indent=1))
    sat = [r for r in results if r["sat"]]
    unsat = [r for r in results if not r["sat"]]
    out = dict(tested=len(results), sat=len(sat), unsat=len(unsat),
               witness_valid_true=sum(1 for r in sat if r.get("witness_valid")),
               unsat_mask_hex=sorted(r["mask"] for r in unsat),
               splits=sat, elapsed_s=round(time.time() - t0, 2),
               solver="pysat Cadical195", encoding="direct exactly-2-of-4 8 length-3 clauses per point, 200 vars 3200 clauses")
    (HERE / args.out).write_text(json.dumps(out, indent=1))
    print("DONE", json.dumps({k: out[k] for k in ("tested", "sat", "unsat", "witness_valid_true", "elapsed_s")}), flush=True)


if __name__ == "__main__":
    main()

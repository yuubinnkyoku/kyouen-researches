"""Round11 task-46 direct CaDiCaL195 split test for every round11 new m4 target
(outside known27480 U round9new1670 U gen2new11524 U base162 U extra12).
Encoding identical to tracked round10 split_round10.py:

For a 200-line m4 cover C: variable x_L for each selected line L; for each of
the 400 points p with its four C-lines a,b,c,d add 8 length-3 clauses:
  at least 2: (a|b|c),(a|b|d),(a|c|d),(b|c|d)
  at most 2 : (~a|~b|~c),(~a|~b|~d),(~a|~c|~d),(~b|~c|~d)
=> 200 variables, 3200 clauses.  SAT <=> C partitions into two 100-line
2-covers X (true vars) and Y=C\\X; any SAT model is checked geometrically on
the point loads of X and Y (each must be 2 at all 400 points).  UNSAT means C
is unsplittable.  All new masks (both complement members) are tested.
Any SAT is written immediately to output/split_new_POSITIVE.json.
"""
from __future__ import annotations
import argparse, gzip, json, time
from pathlib import Path
from pysat.solvers import Cadical195

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
G_PT_LINES = None
G_LINES = None
G_PT_MASK = None


def init_worker():
    global G_PT_LINES, G_LINES, G_PT_MASK
    geo = json.load(open(GEOM))
    G_LINES = [tuple(L) for L in geo["lines"]]
    G_PT_LINES = [[] for _ in range(400)]
    for l, L in enumerate(G_LINES):
        for p in L:
            G_PT_LINES[p].append(l)
    G_PT_MASK = [0] * 400
    for l, L in enumerate(G_LINES):
        for p in L:
            G_PT_MASK[p] |= 1 << l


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


def check_split(mask, X):
    """Independent geometric check: X and Y=C\\X are disjoint 100-line 2-covers."""
    C = {i for i in range(400) if (mask >> i) & 1}
    Y = C - X
    if len(X) != 100 or len(Y) != 100 or len(X & Y):
        return False, f"bad sizes {len(X)} {len(Y)}"
    xm = sum(1 << l for l in X)
    ym = sum(1 << l for l in Y)
    for p in range(400):
        cx = (xm & G_PT_MASK[p]).bit_count()
        cy = (ym & G_PT_MASK[p]).bit_count()
        if cx != 2 or cy != 2:
            return False, f"point {p} loads X={cx} Y={cy}"
    # also via explicit point-line membership loops (second independent route)
    for p in range(400):
        cx = sum(1 for l in G_PT_LINES[p] if l in X)
        cy = sum(1 for l in G_PT_LINES[p] if l in Y)
        if cx != 2 or cy != 2:
            return False, f"loop point {p} loads X={cx} Y={cy}"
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
    Cmask = mask
    comp = ((1 << 400) - 1) ^ Cmask
    if not ok:
        return dict(mask=hex(mask), sat=True, witness_valid=False, error=why)
    Y = {i for i in range(400) if (Cmask >> i) & 1} - X
    Xmask = sum(1 << l for l in X)
    Ymask = sum(1 << l for l in Y)
    return dict(mask=hex(mask), sat=True, witness_valid=True,
                X_lines=sorted(X), Y_lines=sorted(Y),
                X_mask_hex=f"{Xmask:x}", Y_mask_hex=f"{Ymask:x}",
                complement_hex=hex(comp),
                X_loads_all_2=all((Xmask & G_PT_MASK[p]).bit_count() == 2 for p in range(400)),
                Y_loads_all_2=all((Ymask & G_PT_MASK[p]).bit_count() == 2 for p in range(400)),
                X_size=len(X), Y_size=len(Y), X_disjoint_Y=not (X & Y))


def work(items):
    return [solve_one(m) for m in items]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--masks", default=str(OUT / "outside_masks.txt.gz"))
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--out", default="split_new_result.json")
    ap.add_argument("--log", default=str(OUT / "split_new.log"))
    args = ap.parse_args()
    t0 = time.time()
    masks = []
    with gzip.open(args.masks, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                masks.append(int(s, 16))
    assert len(masks) == len(set(masks)) and all(m.bit_count() == 200 for m in masks)

    def log(msg):
        print(msg, flush=True)
        with open(args.log, "a", encoding="utf-8") as lf:
            lf.write(msg + "\n")

    try:
        Path(args.log).write_text("", encoding="utf-8")
    except OSError:
        pass
    log(f"split test masks {len(masks)} solver pysat Cadical195 procs={args.procs} direct exactly-2-of-4")
    results = []
    positive_path = OUT / "split_new_POSITIVE.json"

    def save_positives():
        pos = [r for r in results if r.get("sat")]
        if pos:
            positive_path.write_text(json.dumps(pos, indent=1))

    if args.procs > 1:
        import multiprocessing as mp
        chunks = [masks[i:i + 100] for i in range(0, len(masks), 100)]
        with mp.Pool(args.procs, initializer=init_worker) as pool:
            for ri, res in enumerate(pool.imap(work, chunks)):
                results.extend(res)
                for r in res:
                    if r.get("sat"):
                        log(f"!!! SAT POSITIVE {json.dumps(r)[:800]}")
                nsat = sum(1 for r in results if r["sat"])
                save_positives()
                if (ri + 1) % max(1, len(chunks) // 10) == 0 or ri + 1 == len(chunks):
                    log(f"tested {len(results)}/{len(masks)} sat={nsat} elapsed={time.time()-t0:.1f}s")
    else:
        init_worker()
        for i, m in enumerate(masks):
            results.append(solve_one(m))
            if results[-1].get("sat"):
                log(f"!!! SAT POSITIVE {json.dumps(results[-1])[:800]}")
                save_positives()
            if (i + 1) % 250 == 0 or i + 1 == len(masks):
                log(f"tested {i+1}/{len(masks)} sat={sum(1 for r in results if r['sat'])} elapsed={time.time()-t0:.1f}s")
    sat = [r for r in results if r["sat"]]
    unsat = [r for r in results if not r["sat"]]
    out = dict(tested=len(results), sat=len(sat), unsat=len(unsat),
               witness_valid_true=sum(1 for r in sat if r.get("witness_valid")),
               witness_invalid=[r for r in sat if not r.get("witness_valid")],
               unsat_mask_hex=sorted(r["mask"] for r in unsat),
               splits=sat, elapsed_s=round(time.time() - t0, 2),
               solver="pysat Cadical195",
               encoding="direct exactly-2-of-4 8 length-3 clauses per point, 200 vars 3200 clauses")
    (OUT / args.out).write_text(json.dumps(out, indent=1))
    if sat:
        log(f"!!! SPLITS FOUND sat={len(sat)} valid={sum(1 for r in sat if r.get('witness_valid'))}")
    else:
        if positive_path.exists():
            positive_path.unlink()
    log("DONE " + json.dumps({k: out[k] for k in ("tested", "sat", "unsat", "witness_valid_true", "elapsed_s")}))


if __name__ == "__main__":
    main()

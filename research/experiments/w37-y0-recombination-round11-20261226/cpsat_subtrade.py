"""Independent CP-SAT check of generalized forced-Y0 balanced sub-trade
inside each of the 73 OR-full non-complement pairs.  Same model as
sub_trade_milp.py: binary x on left lines P\\Q (removed), binary y on right
lines Q\\P (added), incidence equality at every point, x=0 on Y0 lines in
P\\Q, y=1 on Y0 lines in Q\\P.  Returns status (INFEASIBLE / OPTIMAL /
FEASIBLE / UNKNOWN) and verifies any witness exactly.

Writes only scratch/y0-recomb-round11.
"""
from __future__ import annotations
import gzip, json, time, sys
from pathlib import Path
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
Y0P = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def loads_of(mask, lines):
    ld = [0] * 400
    x = mask
    while x:
        b = x & -x
        l = b.bit_length() - 1
        for p in lines[l]:
            ld[p] += 1
        x ^= b
    return ld


def lines_of(mask):
    out = []
    x = mask
    while x:
        b = x & -x
        out.append(b.bit_length() - 1)
        x ^= b
    return out


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    y0_lines = json.load(open(Y0P))["solution"]
    y0 = 0
    for l in y0_lines:
        y0 |= 1 << l
    tags, masks = [], []
    with gzip.open(OUT / "all_masks_hex.txt.gz", "rt") as f:
        for line in f:
            tag, ov, hx = line.split()
            tags.append(tag)
            masks.append(int(hx, 16))
    allset = set(masks)
    pairs = [json.loads(x) for x in gzip.open(OUT / "or_full_noncomp_pairs.jsonl.gz", "rt")]
    tl = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    records = []
    for idx, pr in enumerate(pairs):
        i, j = pr["i"], pr["j"]
        P, Q = masks[i], masks[j]
        left = lines_of(P & ~Q)
        right = lines_of(Q & ~P)
        nL, nR = len(left), len(right)
        model = cp_model.CpModel()
        x = [model.NewBoolVar(f"x{c}") for c in range(nL)]
        y = [model.NewBoolVar(f"y{c}") for c in range(nR)]
        for c, l in enumerate(left):
            if (y0 >> l) & 1:
                model.Add(x[c] == 0)
        for c, l in enumerate(right):
            if (y0 >> l) & 1:
                model.Add(y[c] == 1)
        for p in range(400):
            lx = [x[c] for c, l in enumerate(left) if p in lines[l]]
            ry = [y[c] for c, l in enumerate(right) if p in lines[l]]
            model.Add(sum(lx) == sum(ry))
        model.Minimize(sum(x) + sum(y))
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = tl
        solver.parameters.num_search_workers = workers
        tm = time.time()
        status = solver.Solve(model)
        st = solver.StatusName(status)
        rec = dict(pair_index=idx, ti=pr["ti"], tj=pr["tj"], i=i, j=j, n_left=nL, n_right=nR,
                   status=st, wall=round(time.time() - tm, 3),
                   obj=(solver.ObjectiveValue() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None))
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            A_rem = sum(1 << l for c, l in enumerate(left) if solver.Value(x[c]))
            B_add = sum(1 << l for c, l in enumerate(right) if solver.Value(y[c]))
            H = (P & ~A_rem) | B_add
            ld = loads_of(H, lines)
            contains = (H & y0) == y0
            R = H & ~y0 if contains else 0
            rld = loads_of(R, lines) if contains else []
            ok = A_rem.bit_count() == B_add.bit_count() and H.bit_count() == 200 and set(ld) == {4} and \
                 ld.count(4) == 400 and contains and R.bit_count() == 100 and set(rld) == {2} and rld.count(2) == 400
            rec.update(A_size=A_rem.bit_count(), B_size=B_add.bit_count(), hybrid_valid=bool(ok),
                       H_hex=f"{H:x}", H_in_catalog=(H in allset), residual_lines=R.bit_count())
            assert ok
            if ok:
                witness = dict(pair_index=idx, ti=pr["ti"], tj=pr["tj"], i=i, j=j,
                               A_removed_mask_hex=f"{A_rem:x}", B_added_mask_hex=f"{B_add:x}",
                               A_size=A_rem.bit_count(), B_size=B_add.bit_count(),
                               H_hex=f"{H:x}", H_in_catalog=(H in allset),
                               residual_hex=f"{R:x}", residual_lines=R.bit_count())
                with open(OUT / "WITNESS_fixed_y0_solution.json", "w") as f:
                    json.dump(dict(kind="fixed_Y0_m4_subtrade_hybrid_witness",
                                   method="CP-SAT balanced sub-trade forced-Y0",
                                   pair=dict(tags=[pr["ti"], pr["tj"]], indices=[i, j], masks=[f"{P:x}", f"{Q:x}"]),
                                   **witness,
                                   hybrid_lines200=True, loads4=True, contains_Y0=True,
                                   residual_every_point_load2=True,
                                   residual_lines_list=[l for l in range(400) if (R >> l) & 1],
                                   note="H is an m4 line cover containing Y0; R=H\\Y0 is a 100-line m2 cover disjoint from Y0."), f, indent=1)
        records.append(rec)
        with gzip.open(OUT / "cpsat_subtrade_results.jsonl.gz", "wt") as f:
            for r in records:
                f.write(json.dumps(r) + "\n")
        print(f"[{idx:2d}] {pr['ti']}-{pr['tj']} i={i} j={j} n=({nL},{nR}) {st} obj={rec['obj']} wall={rec['wall']}s", flush=True)
    from collections import Counter
    sc = Counter(r["status"] for r in records)
    nvalid = sum(1 for r in records if r.get("hybrid_valid"))
    print("CPSAT SUMMARY", dict(sc), "witnesses", nvalid, "wall", round(time.time() - t0, 2), flush=True)
    summary = dict(experiment="round11 y0-recomb CP-SAT independent check of forced-Y0 balanced sub-trade on all73 OR-full noncomplement pairs",
                   pairs=len(records), status_counts=dict(sc), feasible_witnesses=nvalid, records=records,
                   seconds=round(time.time() - t0, 2))
    (OUT / "cpsat_subtrade_summary.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

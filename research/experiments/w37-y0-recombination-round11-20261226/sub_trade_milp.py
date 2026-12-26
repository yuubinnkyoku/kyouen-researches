"""Generalized forced-Y0 hybrid inside one OR-full pair P,Q: search for ANY
balanced sub-trade (A subset P\\Q removed, B subset Q\\P added) with
incidence(A)=incidence(B) over all 400 points, subject to forced Y0 lines:
  - Y0 lines in Q\\P must be in B (added),
  - Y0 lines in P\\Q must NOT be in A (kept).
Then H = (P \\ A) U B is automatically a 200-line m4 cover containing Y0;
R = H \\ Y0 is a 100-line disjoint m2 cover = exact fixed-Y0 solution.
This strictly generalizes full-component toggling (which only picks unions of
connected components of P xor Q).  Solved as binary MILP via scipy.optimize.milp
(HiGHS); every feasible solution is verified exactly by point loads.

Read-only tracked files; writes only this scratch dir.
"""
from __future__ import annotations
import gzip, json, time, sys
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csc_matrix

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
    records = []
    witnesses = []
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(pairs)
    time_limit = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    for idx, pr in enumerate(pairs[:limit]):
        i, j = pr["i"], pr["j"]
        P, Q = masks[i], masks[j]
        left = lines_of(P & ~Q)   # candidates to remove
        right = lines_of(Q & ~P)  # candidates to add
        nL, nR = len(left), len(right)
        assert nL == nR == pr["sym"] // 2
        n = nL + nR
        rows, cols, vals = [], [], []
        for c, l in enumerate(left):
            for p in lines[l]:
                rows.append(p); cols.append(c); vals.append(1.0)
        for c, l in enumerate(right):
            for p in lines[l]:
                rows.append(p); cols.append(nL + c); vals.append(-1.0)
        A = csc_matrix((vals, (rows, cols)), shape=(400, n))
        lb = np.zeros(n)
        ub = np.ones(n)
        for c, l in enumerate(left):
            if (y0 >> l) & 1:
                ub[c] = 0.0       # must NOT remove Y0 line in P\Q
        for c, l in enumerate(right):
            if (y0 >> l) & 1:
                lb[nL + c] = 1.0  # must ADD Y0 line in Q\P
        assert lb.sum() > 0, "no Y0 line on Q\\P"
        integrality = np.ones(n)
        cobj = np.ones(n)
        cons = LinearConstraint(A, np.zeros(400), np.zeros(400))
        tm = time.time()
        res = milp(c=cobj, integrality=integrality, bounds=Bounds(lb, ub), constraints=cons,
                   options=dict(time_limit=time_limit, mip_rel_gap=0.0, presolve=True))
        rec = dict(pair_index=idx, ti=pr["ti"], tj=pr["tj"], i=i, j=j, ov_i=pr["ov_i"], ov_j=pr["ov_j"],
                   n_left=nL, n_right=nR, status=int(res.status), message=str(res.message),
                   wall=round(time.time() - tm, 3), fun=(float(res.fun) if res.fun is not None else None),
                   forced_add_Y0=int(sum(1 for l in right if (y0 >> l) & 1)),
                   forbidden_remove_Y0=int(sum(1 for l in left if (y0 >> l) & 1)))
        if res.x is not None:
            x = np.rint(res.x).astype(int)
            A_rem = sum(1 << l for c, l in enumerate(left) if x[c] == 1)
            B_add = sum(1 << l for c, l in enumerate(right) if x[nL + c] == 1)
            H = (P & ~A_rem) | B_add
            ld = loads_of(H, lines)
            contains = (H & y0) == y0
            R = H & ~y0 if contains else 0
            rld = loads_of(R, lines) if contains else []
            ok = (A_rem & ~P) == 0 and (B_add & ~Q) == 0 and A_rem.bit_count() == B_add.bit_count() and \
                 H.bit_count() == 200 and set(ld) == {4} and ld.count(4) == 400 and contains and \
                 R.bit_count() == 100 and set(rld) == {2} and rld.count(2) == 400
            rec.update(A_size=A_rem.bit_count(), B_size=B_add.bit_count(), hybrid_valid=bool(ok),
                       H_hex=f"{H:x}", H_in_catalog=(H in allset),
                       contains_Y0=contains, residual_lines=R.bit_count())
            assert ok, "MILP returned infeasible hybrid?!" if res.status == 0 else "unexpected x"
            rec["trivial_full_trade"] = bool(A_rem == (P & ~Q))
            witnesses.append(dict(pair_index=idx, ti=pr["ti"], tj=pr["tj"], i=i, j=j,
                                  A_size=A_rem.bit_count(), B_size=B_add.bit_count(),
                                  H_hex=f"{H:x}", H_in_catalog=(H in allset),
                                  residual_hex=f"{R:x}", residual_lines=R.bit_count(),
                                  A_removed_mask_hex=f"{A_rem:x}", B_added_mask_hex=f"{B_add:x}"))
            with open(OUT / "WITNESS_fixed_y0_solution.json", "w") as f:
                json.dump(dict(kind="fixed_Y0_m4_subtrade_hybrid_witness",
                               method="binary MILP balanced sub-trade forced-Y0, scipy HiGHS",
                               pair=dict(tags=[pr["ti"], pr["tj"]], indices=[i, j], masks=[f"{P:x}", f"{Q:x}"]),
                               A_removed_mask_hex=f"{A_rem:x}", B_added_mask_hex=f"{B_add:x}",
                               A_size=A_rem.bit_count(), B_size=B_add.bit_count(),
                               hybrid_mask_hex=f"{H:x}", hybrid_lines200=True, loads4=True,
                               contains_Y0=True, H_in_catalog=(H in allset),
                               residual_2cover_mask_hex=f"{R:x}", residual_lines=R.bit_count(),
                               residual_every_point_load2=True,
                               residual_lines_list=[l for l in range(400) if (R >> l) & 1],
                               note="H is an m4 line cover containing Y0; R=H\\Y0 is a 100-line m2 cover disjoint from Y0."), f, indent=1)
        records.append(rec)
        print(f"[{idx:2d}] {pr['ti']}-{pr['tj']} i={i} j={j} n=({nL},{nR}) status={res.status} {res.message} "
              f"fun={rec['fun']} wall={rec['wall']}s"
              + (f" A={rec['A_size']} valid={rec['hybrid_valid']} full={rec['trivial_full_trade']}" if res.x is not None else ""), flush=True)
        with gzip.open(OUT / "sub_trade_milp_results.jsonl.gz", "wt") as f:
            for r in records:
                f.write(json.dumps(r) + "\n")
    nvalid = sum(1 for r in records if r.get("hybrid_valid"))
    print(f"MILP DONE tested={len(records)} feasible={nvalid} infeasible={sum(1 for r in records if r['status']==2)} "
          f"other={sum(1 for r in records if r['status'] not in (0,2))} wall={time.time()-t0:.2f}", flush=True)
    summary = dict(experiment="round11 y0-recomb generalized forced-Y0 balanced sub-trade MILP on all73 OR-full noncomplement pairs",
                   pairs_tested=len(records), feasible_witnesses=nvalid,
                   infeasible=sum(1 for r in records if r["status"] == 2),
                   other_status={str(r["status"]): sum(1 for q in records if q["status"] == r["status"]) for r in records},
                   status_counts={str(s): sum(1 for r in records if r["status"] == s) for s in sorted(set(r["status"] for r in records))},
                   records=records, witnesses=witnesses, seconds=round(time.time() - t0, 2))
    (OUT / "sub_trade_milp_summary.json").write_text(json.dumps(summary, indent=1))
    print("milp script DONE", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()

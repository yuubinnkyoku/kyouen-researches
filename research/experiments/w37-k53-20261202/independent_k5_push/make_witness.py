"""Build the consolidated deliverable witness_k5_249.json (and the 3-fold blocking complements)."""
import json
import numpy as np

import k5core as K
from verify import raw_board, verify

BOARD = K.BOARD
OUT = "witness_k5_249.json"


def main():
    rows = raw_board(BOARD)
    L, INC = K.load_board()
    entries = []
    for tag, f in (("seed1", "tabu_n249_seed1.json"), ("seed2", "tabu_n249_seed2.json")):
        with open(f, "r", encoding="utf-8") as fh:
            pts = sorted(int(x) for x in json.load(fh)["points"])
        rep = verify(rows, pts)                    # independent raw-text verification
        assert rep["is_5_safe"] and rep["size"] == 249, rep
        c = K.counts(pts, INC)
        defl = np.flatnonzero(c == 4)
        inter = set(L[defl[0]].tolist())
        for l in defl[1:]:
            inter &= set(L[l].tolist())
        comp = sorted(set(range(400)) - set(pts))
        cb = K.counts(comp, INC)
        assert cb.min() >= 3, cb.min()
        entries.append(dict(
            tag=tag,
            source_file=f,
            n=249,
            points=pts,
            line_hist={str(k): int(v) for k, v in rep["line_hist"].items()},
            min_line_count=rep["min_line_count"],
            max_line_count=rep["max_line_count"],
            is_5_safe=rep["is_5_safe"],
            is_maximal=rep["is_maximal"],
            deficient_lines=[int(x) for x in defl],
            deficient_lines_concurrency=sorted(int(x) for x in inter),
            concurrency_inside_S=bool(inter & set(pts)),
            sum_rule_2000_minus_8n=2000 - 8 * 249,
            deficit_total=rep["deficit_from_5"],
            verification=rep,
            complement_3fold_blocking_set=comp,
            complement_line_hist={str(k): int(v)
                                  for k, v in zip(*[a.tolist() for a in np.unique(cb, return_counts=True)])},
            complement_min_line=int(cb.min()),
        ))
        print(tag, "ok", entries[-1]["line_hist"], entries[-1]["complement_line_hist"])
    out = dict(
        board=BOARD,
        problem="W(3,7): K(5) = max |S| with |S cap L| <= 5 for all 400 lines",
        claim="K(5) >= 249",
        best_size=max(e["n"] for e in entries),
        ceiling=250,
        ceiling_reached=False,
        counting_rule="c_L = |S cap L| = bincount(INC[S]) with INC = inverted point->lines table",
        sum_rule="sum_L (5 - c_L) = 2000 - 8|S|",
        dual="complement of a 5-safe set is a 3-fold blocking set; K(5) = 400 - tau_3; 150 <= tau_3 <= 151",
        witnesses=entries,
        starting_witness=dict(file=K.WITNESSES, key="s5_set_run", n=243,
                              line_hist={"4": 56, "5": 344}),
        status=dict(
            lower_bound_249="VERIFIED (explicit point sets, three independent count methods)",
            no_250="NOT PROVED - heuristic search only",
            note="a failure to find 250 is not a proof of non-existence",
        ),
    )
    # n = 250 best near-miss (not 5-safe): 250 points, 7 six-lines and 7 four-lines
    try:
        with open("tabu_n250_seed6.json", "r", encoding="utf-8") as fh:
            nm = json.load(fh)
        nmpts = sorted(int(x) for x in nm["points"])
        cn = K.counts(nmpts, INC)
        comp = sorted(set(range(400)) - set(nmpts))
        cc = K.counts(comp, INC)
        out["best_250_nearmiss"] = dict(
            source_file="tabu_n250_seed6.json", size=len(nmpts),
            line_hist={str(k): int(v) for k, v in zip(*[a.tolist() for a in np.unique(cn, return_counts=True)])},
            is_5_safe=bool((cn <= 5).all()),
            energy_sum_abs_c_minus_5=int(np.abs(cn - 5).sum()),
            complement_size=len(comp),
            complement_line_hist={str(k): int(v) for k, v in zip(*[a.tolist() for a in np.unique(cc, return_counts=True)])},
            note="complement is the 150-point 3-ovoid near-miss (7 lines with 2, 7 with 4)",
            points=nmpts,
        )
    except FileNotFoundError:
        pass
    # concurrency statistics over all harvested 249-sets
    import glob
    harvested = []
    for f in sorted(glob.glob("harvest249_*.json")):
        with open(f, "r", encoding="utf-8") as fh:
            harvested.extend(json.load(fh))
    out["harvest_249_concurrency"] = dict(
        n_solutions=len(harvested),
        n_with_concurrent_deficient_lines=sum(1 for r in harvested if len(r["concurrency"]) == 1),
        n_extendable_to_250=sum(1 for r in harvested if r["extends_to_250"]),
        centres=[[r["seed"], r["concurrency"]] for r in harvested],
    )
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

"""Regenerate results_table.md from the case JSONs (single source of numbers)."""
from __future__ import annotations

import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

ORDER = ["collinear", "noncollinear"]


def load(name):
    p = HERE / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main():
    rows = []
    for f in sorted(glob.glob(str(HERE / "case_*_k*_cap*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        cap = d.get("cap", 3 if d.get("cap3") else None)
        rows.append({
            "family": d["family"], "pair": tuple(d["pair"]), "k": d.get("k"),
            "cap": cap, "cap_valid": (cap is not None and cap == d.get("k", -99) - 25),
            "pencil": d["pencil_size"],
            "status": d["status"], "secs": d["seconds"],
            "sol": d.get("solution_size"),
            "blocks": d.get("solution_blocks_all_lines"),
            "maxline": d.get("solution_max_line"),
        })
    rows.sort(key=lambda r: (r["k"], r["family"], r["cap"] is not None, r["cap"] or 0))

    mins = load("cases_min.json") or []
    reps = load("verify_min_reps.json") or {}
    cen = load("verify_min_census.json") or {}
    rnd = load("random_pairs_k28.json") or {}
    st1 = load("stage1_pencil_facts.json") or {}

    out = []
    out.append("### Board and pencil facts\n")
    out.append(f"* points/lines = {st1['nv']}/{st1['nl']}, 6 per line, 6 lines per point, "
               f"{st1['collinear_pairs_total']} collinear pairs")
    out.append(f"* `perp(x)` size = {st1['perp_size']} for every point")
    out.append(f"* rep collinear pair {tuple(st1['pair_xy'])}: "
               f"|perp(x) cap perp(y)| = {st1['perp_intersection']}, "
               f"|pencil| = {st1['pencil_union_size']}")
    out.append(f"* rep non-collinear pair {tuple(st1['noncollinear_rep'])}: "
               f"|perp(x) cap perp(y)| = {st1['nc_perp_intersection']}, "
               f"|pencil| = {st1['nc_pencil_union_size']}")
    out.append(f"* line/pencil intersection profile (collinear): "
               f"{st1['pencil_line_intersection_profile']}")
    out.append(f"* W29 inside the pencil of {tuple(st1['pair_xy'])}: "
               f"{st1['witness29_inside_pencil']}; blocks: {st1['witness29_blocks']}; "
               f"histogram {st1['witness29_hist']}")
    out.append(f"* lines disjoint from a two-pencil: collinear "
               f"{st1['pair_census']['collinear']['pairs'] - st1['pair_census']['collinear']['covering']}"
               f"/{st1['pair_census']['collinear']['pairs']}, non-collinear "
               f"{st1['pair_census']['noncollinear']['pairs'] - st1['pair_census']['noncollinear']['covering']}"
               f"/{st1['pair_census']['noncollinear']['pairs']}  (all pairs are covering)")
    out.append("")
    out.append("### MILP feasibility in the two-pencil (cap = None = headline model)\n")
    out.append("| family | pair | k | cap | cap valid? | status | s | |C| | max line | blocks |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        capv = "—" if r["cap"] is None else (
            f"{r['cap']} (valid, = k-25)" if r["cap_valid"] else f"{r['cap']} (NOT valid here)")
        out.append(f"| {r['family']} | {r['pair']} | {r['k']} | {capv} | "
                   f"{'—' if r['cap'] is None else ('yes' if r['cap_valid'] else 'no')} | "
                   f"**{r['status']}** | {r['secs']} | {r['sol']} | {r['maxline']} | "
                   f"{r['blocks']} |")
    out.append("")
    out.append("### Scoped cap lemma (proof, via the spread identity)\n")
    cb = load("fact_cap_bounds.json")
    sp = load("spreads.json")
    if sp:
        out.append(f"* {sp['n_spreads_enumerated']} spreads enumerated completely "
                   f"({sp['enumeration_nodes']} nodes); each of the 156 lines lies in "
                   f"{sp['line_incidence_values']} of them, so **every** line lies in a spread")
    if cb:
        out.append(f"* identity: {cb['identity']}")
        out.append(f"* k=28 -> cap {cb['k28']['cap']} ({cb['k28']['statement']}); "
                   f"k=29 -> cap {cb['k29']['cap']} ({cb['k29']['statement']}); "
                   f"cap 3 at k=29 is false, W29 has "
                   f"{cb['k29']['cap3_counterexample']['count']} points on line "
                   f"{cb['k29']['cap3_counterexample']['line']}")
        out.append(f"* a 29-set saturates the k=29 bound: predicted max "
                   f"{cb['verification']['predicted_max_at_k29']} = observed "
                   f"{cb['verification']['observed_max_at_k29']}")
    out.append("")
    out.append("### Minimum blocking set inside the two-pencil (MILP minimisation)\n")
    out.append("| family | pair | min size | seconds |")
    out.append("|---|---|---|---|")
    for d in mins:
        out.append(f"| {d['family']} | {tuple(d['pair'])} | **{d.get('solution_size')}** | "
                   f"{d['seconds']} |")
    out.append("")
    out.append("### Independent exact check (hitting-set branch and bound, no solver)\n")
    for kind in ORDER:
        if kind in reps:
            d = reps[kind]
            out.append(f"* {kind} {tuple(d['pair'])}: min = **{d['min_blocking_size']}**, "
                       f"forced points {d['forced']}, residual hyperedges "
                       f"{d['residual_sizes']}, nodes {d['nodes']}, "
                       f"witness verified {d['witness_verified']}, "
                       f"agrees with HiGHS: {d.get('agrees_with_highs')}")
    if cen:
        out.append(f"* census over {cen['pairs_tested']} pairs "
                   f"({cen['seconds']} s): {cen['min_size_histogram']}")
    if rnd:
        rs = rnd["runs"]
        out.append(f"* random pairs at k = {rnd['k']} (seed {rnd['seed']}): "
                   f"{len(rs)} runs, statuses {sorted({r['status'] for r in rs})}")
    out.append("")
    txt = "\n".join(out) + "\n"
    (HERE / "results_table.md").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()

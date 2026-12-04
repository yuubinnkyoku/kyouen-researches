"""Build the machine-readable summary + the markdown tables used in README.md.

Reads every JSON in ../outputs, harvests every witness (including ones derived by
complementation), re-verifies each witness from the raw incidence matrix, and
compares the results with the expectations stated in the task.

Outputs: outputs/summary.json, outputs/summary.md
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from w37lib import W3, verify_line_side, verify_point_side

OUT = Path(__file__).resolve().parent.parent / "outputs"


def load(name):
    p = OUT / name
    if not p.exists():
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


_geom: dict[int, W3] = {}


def geom(q: int) -> W3:
    if q not in _geom:
        _geom[q] = W3(q)
    return _geom[q]


def _plain(o):
    """Make the summary strictly JSON serialisable (numpy -> python)."""
    if isinstance(o, dict):
        return {str(k): _plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_plain(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


def main() -> dict:
    geo = load("geometry_sanity.json")
    census = load("milp_census.json")
    second = load("second_method.json")
    spreads = load("spreads.json")
    q4q = load("q4q_ovoids.json")
    supp = load("supplementary_milp.json")
    symr = load("symmetry_restricted.json")
    selftest = load("selftest.json")
    hunt = load("q7_point_hunt.json")
    minviol = load("minviolation_hunt.json")
    q7enum = load("q7_spread_enumeration.json")

    summary = {
        "experiment": "w37-lineside-independent-20261205",
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "geometry": geo["rows"] if geo else None,
        "census": census,
        "second_method": second,
        "spreads": spreads,
        "q4q": q4q,
        "supplementary": {
            "milp_with_weight": supp,
            "symmetry_restricted": symr,
            "minviolation": minviol,
            "q7_point_hunt": hunt,
            "q7_spread_enumeration": q7enum,
        },
        "selftest": selftest,
    }

    # ------------------------------------------------------------------ #
    # harvest witnesses
    # ------------------------------------------------------------------ #
    witnesses = []

    def add(q, side, m, support, source):
        if support is None:
            return
        witnesses.append({"q": q, "side": side, "m": int(m),
                          "support": sorted(int(i) for i in support),
                          "source": source})

    def verify_witness(w) -> bool:
        G = geom(w["q"])
        n = G.n_points if w["side"] == "point" else G.n_lines
        vec = np.zeros(n, dtype=np.int64)
        vec[w["support"]] = 1
        ver = (verify_point_side(G.A, vec, w["m"], w["q"]) if w["side"] == "point"
               else verify_line_side(G.A, vec, w["m"], w["q"]))
        w["verification"] = ver
        return bool(ver["valid"])

    if census:
        for r in census["runs"]:
            if (r.get("verification") or {}).get("valid"):
                add(r["q"], r["side"], r["m"], r["solution_support"], "census (HiGHS)")
    if symr:
        for r in symr["runs"]:
            if (r.get("verification") or {}).get("valid"):
                add(r["q"], r["side"], r["m"], r["solution_support"],
                    "symmetry-restricted MILP")
    if supp:
        for r in supp["runs"]:
            if (r.get("verification") or {}).get("valid"):
                add(r["q"], r["side"], r["m"], r["solution_support"],
                    "MILP + implied weight equation")
    if second:
        for r in second["q3_full_census"]["runs"]:
            if r["solutions"]:
                add(3, r["side"], r["m"], r["solutions"][0], "exact-cover engine 1")
        for r in second["q5"]["runs"]:
            if r.get("solution"):
                add(5, r["side"], r["m"], r["solution"], "exact-cover engine 1")
    if hunt:
        for r in hunt["runs"]:
            if r.get("solution"):
                add(7, "point", r["m"], r["solution"], "exact-cover engine 2 + pins")
    if spreads:
        res = spreads["results"]
        for q in ("3", "5", "7"):
            s = res.get(q, {}).get("spread_by_search", {}).get("spread")
            if s:
                add(int(q), "line", 1, s, "spread found by exact-cover search")

    bad = [w for w in witnesses if not verify_witness(w)]
    assert not bad, bad[:2]

    # complements: an m-solution gives a (q+1-m)-solution
    derived = []
    for w in list(witnesses):
        q = w["q"]
        G = geom(q)
        n = G.n_points if w["side"] == "point" else G.n_lines
        vec = np.zeros(n, dtype=np.int64)
        vec[w["support"]] = 1
        comp = list(np.nonzero(1 - vec)[0])
        mp = q + 1 - w["m"]
        d = {"q": q, "side": w["side"], "m": mp, "support": comp,
             "source": f"complement of the m={w['m']} solution"}
        if verify_witness(d):
            derived.append(d)
    witnesses.extend(derived)

    # trivial: everything (m = q+1) for both sides, for all three q
    for q in (3, 5, 7):
        G = geom(q)
        for side, n in (("point", G.n_points), ("line", G.n_lines)):
            d = {"q": q, "side": side, "m": q + 1,
                 "support": list(range(n)), "source": "all objects (trivial)"}
            if verify_witness(d):
                witnesses.append(d)

    feasible_set: dict = {}
    for w in witnesses:
        feasible_set.setdefault((w["q"], w["side"], w["m"]), []).append(w["source"])

    # ------------------------------------------------------------------ #
    # UNSAT certificates
    # ------------------------------------------------------------------ #
    unsat: dict = {}
    if census:
        for r in census["runs"]:
            if r["status"] == "infeasible":
                unsat.setdefault((r["q"], r["side"], r["m"]), []).append(
                    "HiGHS returned infeasible")
    if second:
        for r in second["q3_full_census"]["runs"]:
            if r["search_complete_exhaustive"] and r["count"] == 0:
                unsat.setdefault((3, r["side"], r["m"]), []).append(
                    f"exhaustive exact-cover search, {r['nodes']} nodes")
        for r in second["q5"]["runs"]:
            if r.get("certified_unsat"):
                unsat.setdefault((5, r["side"], r["m"]), []).append(
                    f"exhaustive exact-cover search, {r['nodes']} nodes")
        for r in second["q7_supplementary"]["runs"]:
            if r.get("certified_unsat"):
                unsat.setdefault((7, r["side"], r["m"]), []).append(
                    f"exhaustive exact-cover search, {r['nodes']} nodes")
    st_c = (selftest or {}).get("q3_spread_transversal") or {}
    st_src = (second or {}).get("q3_unpruned_transversals") or {}
    for src in (st_c, st_src):
        for key, m in (("m1_enumeration", 1), ("m1", 1),
                       ("m3_enumeration", 3), ("m3", 3)):
            blk = src.get(key)
            if blk and blk.get("enumerated") and blk.get("found") == 0:
                unsat.setdefault((3, "point", m), []).append(
                    f"unpruned enumeration of all {blk['n_candidates']} "
                    "spread transversals")

    # ------------------------------------------------------------------ #
    # expectation checks
    # ------------------------------------------------------------------ #
    expectations = [
        (3, "point", 1, False, "(i)"),
        (3, "point", 2, True, "(i)"),
        (3, "point", 3, False, "(i)"),
        (3, "line", 1, True, "(ii)"),
        (3, "line", 2, True, "(ii)"),
        (3, "line", 3, True, "(ii)"),
        (5, "point", 3, True, "(iii)"),
        (7, "line", 1, True, "(iv)"),
        (7, "line", 2, True, "(iv)"),
        (7, "line", 3, True, "(iv)"),
        (7, "line", 4, True, "(iv)"),
        (7, "line", 5, True, "(iv)"),
        (7, "line", 6, True, "(iv)"),
        (7, "line", 7, True, "(iv)"),
        (7, "line", 8, True, "(iv)"),
    ]
    checks = []
    for q, side, m, expect, tag in expectations:
        r = None
        if census:
            for rr in census["runs"]:
                if rr["q"] == q and rr["side"] == side and rr["m"] == m:
                    r = rr
        has_w = (q, side, m) in feasible_set
        has_u = (q, side, m) in unsat
        if expect and has_w:
            verdict = "confirmed"
        elif (not expect) and has_u:
            verdict = "confirmed"
        elif expect and has_u:
            verdict = "CONTRADICTED"
        elif (not expect) and has_w:
            verdict = "CONTRADICTED"
        else:
            verdict = "unresolved"
        checks.append({
            "expectation": tag, "q": q, "side": side, "m": m,
            "expected_feasible": expect,
            "census_status": (r or {}).get("status"),
            "census_seconds": (r or {}).get("seconds"),
            "census_nodes": (r or {}).get("mip_node_count"),
            "census_weight": (((r or {}).get("verification") or {}).get("weight")),
            "witness_sources": sorted(set(feasible_set.get((q, side, m), []))),
            "unsat_sources": sorted(set(unsat.get((q, side, m), []))),
            "verdict": verdict,
        })
    summary["expectation_checks"] = checks
    summary["contradictions"] = [c for c in checks if c["verdict"] == "CONTRADICTED"]
    summary["unresolved"] = [c for c in checks if c["verdict"] == "unresolved"]
    summary["witnesses"] = witnesses
    summary["feasibility_map"] = {
        f"q{q}_{side}_m{m}": sorted(set(v))
        for (q, side, m), v in sorted(feasible_set.items())
    }
    summary["infeasibility_map"] = {
        f"q{q}_{side}_m{m}": sorted(set(v))
        for (q, side, m), v in sorted(unsat.items())
    }

    with open(OUT / "summary.json", "w", encoding="utf-8") as fh:
        json.dump(_plain(summary), fh, indent=2)

    # ------------------------------------------------------------------ #
    # markdown
    # ------------------------------------------------------------------ #
    md = []
    md.append("### Geometry sanity table\n")
    md.append("| q | #points | #lines | (q+1)(q^2+1) | points/line | lines/point | incidences | build s | checks s |")
    md.append("|---|---------|--------|--------------|-------------|-------------|------------|---------|----------|")
    for r in (geo["rows"] if geo else []):
        md.append(f"| {r['q']} | {r['n_points']} | {r['n_lines']} | "
                  f"{r['expected_(q+1)(q^2+1)']} | {r['points_per_line']} | "
                  f"{r['lines_per_point']} | {r['total_incidences']} | "
                  f"{r['build_seconds']} | {r['sanity_seconds']} |")

    if census:
        for side, title in (("point", "POINT side: A x = m*1 (m-ovoid of W(3,q))"),
                            ("line", "LINE side: A^T y = m*1 (m-cover = m-ovoid of Q(4,q))")):
            md.append(f"\n### Census, {title}\n")
            md.append("| q | m | status | seconds | MIP nodes | weight | recheck | LP relaxation |")
            md.append("|---|---|--------|---------|-----------|--------|---------|---------------|")
            for r in census["runs"]:
                if r["side"] != side:
                    continue
                v = r.get("verification") or {}
                md.append(f"| {r['q']} | {r['m']} | {r['status']} | {r['seconds']} | "
                          f"{r['mip_node_count']} | {v.get('weight', '-')} | "
                          f"{'PASS' if v.get('valid') else ('-' if not v else 'FAIL')} | "
                          f"{r['lp_relaxation']['status']} |")

    if spreads:
        md.append("\n### Spreads and pairwise disjoint spreads\n")
        md.append("| q | #spreads | how | disjoint pairs | max pairwise disjoint | line resolution |")
        md.append("|---|----------|-----|----------------|-----------------------|-----------------|")
        for q in ("3", "5", "7"):
            r = spreads["results"].get(q, {})
            n = r.get("all_spreads", {}).get("count")
            how = ("exhaustive enumeration" if r.get("all_spreads", {}).get("complete")
                   else "random pool")
            if n is None:
                n = r.get("random_pool", {}).get("pool_size")
            dp = r.get("pairwise_disjoint_pairs") or r.get("random_pool") or {}
            md.append(f"| {q} | {n} | {how} | {dp.get('n_disjoint_pairs')} | "
                      f"{r.get('max_disjoint_spreads')} | none exists |")

    if q4q:
        md.append("\n### Klein dual check: hyperplane sections of Q(4,q)\n")
        md.append("| q | #points of Q(4,q) | section-size histogram | #ovoids (elliptic sections) | disjoint ovoid pairs |")
        md.append("|---|-------------------|------------------------|-----------------------------|----------------------|")
        for r in q4q["results"]:
            md.append(f"| {r['q']} | {r['points_of_Q4q']} | {r['section_size_histogram']} | "
                      f"{r['n_elliptic_sections_equals_n_ovoids']} | {r['disjoint_ovoid_pairs']} |")

    md.append("\n### Expectation checks\n")
    md.append("| exp | q | side | m | expected feasible | census status | weight | independent evidence | verdict |")
    md.append("|-----|---|------|---|-------------------|---------------|--------|----------------------|---------|")
    for c in checks:
        ev = []
        if c["witness_sources"]:
            ev.append("witness: " + "; ".join(c["witness_sources"]))
        if c["unsat_sources"]:
            ev.append("UNSAT: " + "; ".join(c["unsat_sources"]))
        md.append(f"| {c['expectation']} | {c['q']} | {c['side']} | {c['m']} | "
                  f"{c['expected_feasible']} | {c['census_status']} | "
                  f"{c['census_weight'] or '-'} | "
                  f"{' / '.join(ev) if ev else 'none'} | **{c['verdict']}** |")

    with open(OUT / "summary.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))
    print("\nwrote", OUT / "summary.json", "and", OUT / "summary.md")
    return summary


if __name__ == "__main__":
    main()

"""For each high-order cover whose whole graph Aut H is realized in PGSp(4,7),
compute H-orbits on all 400 isotropic lines and decide/sample H-invariant
line-side 2-covers by CP-SAT on orbit indicators.  Any valid cover is verified
directly from geometry and its skew common-neighbour profile compared with the
three previously known 2-cover profiles.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"
sys.path.insert(0, str(HERE))
import common  # noqa: E402

ROOT = HERE.parents[1]
Y0_JSON = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"

KNOWN_2COVER_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0-type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


class DSU:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[rb] = ra


def analyze_cover2(sel_lines, lines, pt_lines):
    """Directly verify selected lines form a 2-cover and return profile."""
    assert len(sel_lines) == 100 and len(set(sel_lines)) == 100
    loads = [0] * 400
    for l in sel_lines:
        for p in lines[l]:
            loads[p] += 1
    if set(loads) != {2}:
        return False, {"load_hist": dict(Counter(loads))}
    pos = [-1] * 400
    for i, l in enumerate(sel_lines):
        pos[l] = i
    adj = [0] * 100
    edges = 0
    for p in range(400):
        mem = [pos[l] for l in pt_lines[p] if pos[l] >= 0]
        assert len(mem) == 2, (p, mem)
        a, b = mem
        assert not ((adj[a] >> b) & 1)
        adj[a] |= 1 << b
        adj[b] |= 1 << a
        edges += 1
    assert edges == 400 and all(v.bit_count() == 8 for v in adj)
    hist = Counter()
    for i in range(100):
        ai = adj[i]
        for j in range(i + 1, 100):
            if (ai >> j) & 1:
                continue
            hist[(ai & adj[j]).bit_count()] += 1
    assert sum(hist.values()) == 4550
    prof = {int(k): int(v) for k, v in sorted(hist.items())}
    names = [name for name, ref in KNOWN_2COVER_PROFILES.items() if ref == prof]
    return True, {"profile": prof, "known_profile_matches": names, "edges": edges}


def make_model(orbits, lines, pt_lines, norb):
    model = cp_model.CpModel()
    y = [model.NewBoolVar(f"y_{o}") for o in range(norb)]
    # cnt[o][p] = number of lines in orbit o through p
    # Build point equations sparsely.
    coeffs = defaultdict(int)
    for o, orb in enumerate(orbits):
        for l in orb:
            for p in lines[l]:
                coeffs[(o, p)] += 1
    for p in range(400):
        terms = [(y[o], c) for o in range(norb) if (c := coeffs.get((o, p), 0))]
        model.Add(sum(c * var for var, c in terms) == 2)
    return model, y, coeffs


def main():
    data = []
    for fn in ("high_order_geometry.json", "high_order_geometry_new236.json"):
        p = WORK / fn
        if p.exists():
            data += json.load(open(p, encoding="utf-8"))
    lines, pt_lines = common.geometry()
    line_dict = {tuple(sorted(L)): i for i, L in enumerate(lines)}
    assert len(line_dict) == 400
    y0 = None
    if Y0_JSON.exists():
        y0j = json.load(open(Y0_JSON))
        assert y0j["side"] == "line" and len(y0j["solution"]) == 100
        y0 = sorted(y0j["solution"])
    # sanity: Y0 profile
    if y0 is not None:
        ok, info = analyze_cover2(y0, lines, pt_lines)
        assert ok and info["known_profile_matches"] == ["Y0-type"], info
        print("Y0 sanity profile:", info["profile"], flush=True)

    out = []
    for rec in data:
        idx = rec["idx"]
        n = len(rec["elements"])
        pgl = sum(e["pgl_realized"] for e in rec["elements"])
        gsp = sum(any(m["in_GSp"] for m in e["matrices"]) for e in rec["elements"])
        psp = sum(any(m["in_PSp_up_to_scalar"] for m in e["matrices"]) for e in rec["elements"])
        solcounts = Counter(e["pgl_solution_count"] for e in rec["elements"])
        if gsp != n:
            print(f"idx {idx}: NOT fully geometric (PGL {pgl}/{n}, GSp {gsp}/{n}, PSp* {psp}/{n}, solcounts {dict(solcounts)}) -> skip orbit 2cover", flush=True)
            out.append({"idx": idx, "geometric": False, "pgl": pgl, "gsp": gsp, "psp": psp, "solcounts": dict(solcounts)})
            continue
        # full line permutations induced by H from point permutations
        pt_perms = [tuple(e["point_perm"]) for e in rec["elements"]]
        line_perms = []
        for e, ptp in zip(rec["elements"], pt_perms):
            lm = [0] * 400
            for l, L in enumerate(lines):
                img = tuple(sorted(ptp[p] for p in L))
                li = line_dict.get(img)
                assert li is not None, (idx, e["h_index"], l, img)
                lm[l] = li
            assert len(set(lm)) == 400
            line_perms.append(lm)
            # consistency with bip-aut line permutation on the 200 selected lines
            # selected ls[i] maps to selected ls[line_perm_selected[i]]
            # Need order of selected lines in census: ascending line index 0..399
            # (common.mask_lines ascending); verify via reconstructed mask order later.
        # build orbits on 400 lines
        dsu = DSU(400)
        for lm in line_perms:
            for l in range(400):
                dsu.union(l, lm[l])
        groups = defaultdict(list)
        for l in range(400):
            groups[dsu.find(l)].append(l)
        orbits = sorted([sorted(v) for v in groups.values()], key=lambda x: x[0])
        norb = len(orbits)
        sizes = Counter(len(o) for o in orbits)
        # sanity: H action stabilizes orbit partition; check orbit sizes divide |H|
        assert all(n % len(o) == 0 for o in orbits)
        # selected cover lines from mask should be union of orbits
        mask = int(rec["mask_hex"], 16)
        ls = common.mask_lines(mask)
        assert len(ls) == 200
        orb_of = {}
        for oi, o in enumerate(orbits):
            for l in o:
                orb_of[l] = oi
        cov_orbs = set(orb_of[l] for l in ls)
        assert all(set(o) <= set(ls) for oi, o in enumerate(orbits) if oi in cov_orbs)
        # consistency of line action with saved selected-line permutation ordering
        ls_pos = {l: i for i, l in enumerate(ls)}
        for e, lm in zip(rec["elements"], line_perms):
            for i, l in enumerate(ls):
                j = ls_pos[lm[l]]
                assert j == e["line_perm_selected"][i], (idx, e["h_index"], i)
        print(f"\nidx {idx} pair {rec['pair_id']} {rec['member']} origin {rec['origin']}: H order {n}, all PGL={pgl}/{n} GSp={gsp}/{n} PSp*={psp}/{n}, solcounts={dict(solcounts)}, orbits on 400 lines={norb} sizes={dict(sorted(sizes.items()))}", flush=True)
        print("  orbit sizes list:", [len(o) for o in orbits], "| C occupies", len(cov_orbs), "orbits", flush=True)
        model, y, coeffs = make_model(orbits, lines, pt_lines, norb)
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = 60.0
        solver.parameters.num_search_workers = 1
        solver.parameters.random_seed = 1
        # enumerate solutions by no-good cuts
        sols = []
        t0 = time.time()
        status_counts = []
        max_enum = 500
        exhausted = False
        while len(sols) < max_enum:
            st = solver.Solve(model)
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                chosen = tuple(o for o in range(norb) if solver.Value(y[o]))
                sols.append(chosen)
                model.Add(sum(y[o] for o in chosen) - sum(y[o] for o in range(norb) if o not in chosen) <= len(chosen) - 1)
            elif st == cp_model.INFEASIBLE:
                exhausted = True
                break
            else:
                status_counts.append(solver.StatusName(st))
                break
        enum_seconds = time.time() - t0
        print(f"  CP-SAT orbit 2cover: found {len(sols)} solution(s), exhausted={exhausted}, other_status={status_counts}, elapsed={enum_seconds:.3f}s", flush=True)
        sol_records = []
        newhits = []
        for si, chosen in enumerate(sols):
            sel = sorted(l for oi in chosen for l in orbits[oi])
            ok, info = analyze_cover2(sel, lines, pt_lines)
            assert ok, (idx, si, info)
            ov = len(set(sel) & set(y0)) if y0 is not None else None
            sol_records.append({"orbit_indices": list(chosen), "lines": sel, "lines_hex": format(sum(1 << l for l in sel), "0100x"), **info, "overlap_Y0": ov})
            if not info["known_profile_matches"]:
                newhits.append(si)
            print(f"    sol{si}: orbits={chosen} profile={info['profile']} known={info['known_profile_matches']} overlapY0={ov}", flush=True)
        # minimum defect over H-invariant line subsets (how far from an H-invariant 2cover)
        m2 = cp_model.CpModel()
        z = [m2.NewBoolVar(f"z_{o}") for o in range(norb)]
        dev = [m2.NewIntVar(0, 8, f"dev_{p}") for p in range(400)]
        for p in range(400):
            expr = sum(coeffs.get((o, p), 0) * z[o] for o in range(norb) if coeffs.get((o, p), 0))
            m2.Add(expr - 2 <= dev[p])
            m2.Add(2 - expr <= dev[p])
        m2.Minimize(sum(dev))
        s2 = cp_model.CpSolver()
        s2.parameters.max_time_in_seconds = 30.0
        s2.parameters.num_search_workers = 4
        st2 = s2.Solve(m2)
        defect_info = {"status": s2.StatusName(st2)}
        if st2 in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            defect_info.update({"min_defect": int(s2.ObjectiveValue()), "best_bound": int(s2.BestObjectiveBound()),
                                "chosen_orbits": [o for o in range(norb) if s2.Value(z[o])]})
            print(f"  H-invariant min defect (sum_p |load_p-2|): {defect_info['min_defect']} status={defect_info['status']} bound={defect_info['best_bound']}", flush=True)
        outrow = {"idx": idx, "geometric": True, "group_order": n, "proj_order_histogram": rec["proj_order_histogram"],
                  "pgl": pgl, "gsp": gsp, "psp": psp, "solcounts": dict(solcounts), "orbit_count": norb,
                  "orbit_sizes": [len(o) for o in orbits], "orbits": orbits, "cover_orbits": sorted(cov_orbs),
                  "cp_sat_2cover": {"solutions_found": len(sols), "exhausted": exhausted, "statuses": status_counts,
                                    "elapsed_s": round(enum_seconds, 3), "solutions": sol_records,
                                    "new_profile_hits": newhits},
                  "min_defect": defect_info, "all_realized": True}
        out.append(outrow)
        with open(WORK / "orbit_2cover_results.json", "w", encoding="utf-8") as f:
            json.dump(out, f)
        if sols:
            with open(WORK / "orbit_2cover_positive.json", "w", encoding="utf-8") as f:
                json.dump(outrow, f, indent=1)
            print("  *** POSITIVE H-INVARIANT 2-COVER(S) FOUND; saved work/orbit_2cover_positive.json ***", flush=True)
    with open(WORK / "orbit_2cover_results.json", "w", encoding="utf-8") as f:
        json.dump(out, f)
    print("\nDONE; summary:", [(r["idx"], r.get("geometric"), r.get("cp_sat_2cover", {}).get("solutions_found"), r.get("min_defect")) for r in out], flush=True)


if __name__ == "__main__":
    main()

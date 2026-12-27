#!/usr/bin/env python3
"""Reconstruct and validate every feasible a=42 witness in tracked W(3,7) geometry.

Reads only scratch/a42-restricted-round31/certificate.json (produced by the
corrected direct 0-1 model), maps selected graphs phi_{a,s}=a x+s x^7 and
R-lines L_t to the tracked 400-line geometry, and runs the shared
common.verify equal-incidence/partial-spread/decomposability checks.

Writes:
  witness_validation.json   all feasible witnesses x both engines, geometry checks
  witness.json              canonical CP-SAT k6 all-one restricted trade
  witness_lines.json        A/R tracked line index lists
  witness_hex.json/.txt     400-bit line-set bitmasks in hex
  common_verify_cpsat.json  shared verifier output for the canonical witness
  common_verify_highs.json  shared verifier output for the HiGHS witness
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import itertools, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P = 7
sys.path.insert(0, str(HERE))
import certificate as C  # noqa: E402
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
import common  # noqa: E402

def add(x, y): return C.add(x, y)
def neg(x): return C.neg(x)
def sub(x, y): return C.sub(x, y)
def mul(x, y): return C.mul(x, y)
def pw(x, e): return C.pw(x, e)
ZERO, ONE, W = (0, 0), (1, 0), (0, 1)
F, FN, MU8, VALID = C.F, C.FN, C.MU8, C.VALID

def Tmap(x, y):
    """Symplectic-similitude coordinate map from trace model to tracked W(3,7)."""
    return ((2 * x[0]) % P, (6 * x[1]) % P, y[0] % P, y[1] % P)

def canon(v):
    v = [c % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((a * inv) % P for a in v)
    raise ValueError("zero vector")

def projectify(gens):
    return frozenset(canon([(s * gens[0][k] + t * gens[1][k]) % P for k in range(4)])
                     for s, t in itertools.product(range(P), repeat=2) if s or t)

def phi(a, b, x):
    return add(mul(a, x), mul((b, 0), pw(x, 7)))

def main():
    t0 = time.time()
    geo = wplane.build(7)
    pts = geo["pts"]
    idx_pt = {p: i for i, p in enumerate(pts)}
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    by_idx = {tuple(sorted(L)): i for i, L in enumerate(geo["iso_lines"])}
    cpts, clines, cthrough, cpop = common.get_geom()
    assert len(lines) == len(clines) == 400 and all(len(L) == 8 for L in lines)
    assert lines == clines, "tracked geometry order mismatch between wplane and common"

    def li_from_gens(gens):
        pset = projectify(gens)
        return by_idx[tuple(sorted(idx_pt[p] for p in pset))]

    def a_line(a, s):
        im1 = phi(a, s, ONE); imw = phi(a, s, W)
        return li_from_gens([Tmap(ONE, im1), Tmap(W, imw)])

    def s0_line(t):
        return li_from_gens([Tmap(ONE, mul(t, ONE)), Tmap(W, mul(t, W))])

    t_param = {t: s0_line(t) for t in F}
    L_inf = li_from_gens([(0, 0, 1, 0), (0, 0, 0, 1)])
    S0 = set(t_param.values()) | {L_inf}
    L0 = t_param[ZERO]
    assert len(S0) == 50 and len(t_param) == 49 and L_inf not in t_param.values()
    assert all(len(set(lines[i]) & set(lines[j])) == 0 for i, j in itertools.combinations(sorted(S0), 2))
    assert len({p for i in S0 for p in lines[i]}) == 400
    print(f"geometry built in {time.time()-t0:.2f}s: 400 points, 400 isotropic lines, S0 size 50, L0={L0}, Linf={L_inf}", flush=True)

    def geometry_check(m, xsol, ysol):
        pairs = [(int(s), (int(a[0]) % P, int(a[1]) % P)) for s, a in xsol]
        Tv = [(int(t[0]) % P, int(t[1]) % P) for t in ysol]
        B = sorted(m)
        counts = Counter(s for s, a in pairs)
        assert len(pairs) == len(set(pairs)) == 42 and len(Tv) == len(set(Tv)) == 42
        assert counts == Counter({s: 7 * m[s] for s in B})
        assert all(a in VALID[s] for s, a in pairs)
        assert all(t in FN for t in Tv)
        # Direct multiset identity (R) for all 8 u, independent recheck.
        model_validation = C.validate_multiset(m, pairs, Tv, MU8)
        assert model_validation["ok"]
        # Explicit line reconstruction.
        A_map = []
        for s, a in pairs:
            li = a_line(a, s)
            assert projectify([Tmap(ONE, phi(a, s, ONE)), Tmap(W, phi(a, s, W))]) == set(pts[p] for p in lines[li])
            A_map.append({"s": s, "a": [a[0], a[1]], "line": li})
        R_map = []
        for t in Tv:
            li = t_param[t]
            R_map.append({"t": [t[0], t[1]], "line": li})
        A = sorted(x["line"] for x in A_map); R = sorted(x["line"] for x in R_map)
        assert len(set(A)) == len(set(R)) == 42
        assert set(R) <= S0 and L_inf not in R and L0 not in R
        assert not (set(A) & set(R))
        assert len(set(A) & S0) == 0
        incA = [0] * 400; incR = [0] * 400
        for li in A:
            for p in lines[li]: incA[p] += 1
        for li in R:
            for p in lines[li]: incR[p] += 1
        supportA = {p for p in range(400) if incA[p]}; supportR = {p for p in range(400) if incR[p]}
        cv = common.verify(A, R, lines, cthrough)
        assert cv["ok"] and cv["equal_incidence"] and cv["partial_spread"] and cv["disjoint"] and cv["distinct_each"]
        assert cv["incidence_hist"] == {"0": 64, "1": 336}, cv["incidence_hist"]
        assert incA == incR and max(incA) == max(incR) == 1
        assert len(supportA) == len(supportR) == 336 and supportA == supportR
        # Pairwise skewness checked directly from point sets (both sides).
        assert all(not (set(lines[A[i]]) & set(lines[A[j]])) for i in range(42) for j in range(i + 1, 42))
        assert all(not (set(lines[R[i]]) & set(lines[R[j]])) for i in range(42) for j in range(i + 1, 42))
        # Bipartite A-R intersection graph: each A line meets exactly 8 R lines at its 8 points.
        cross_edges = sum(1 for p in supportA if incR[p] == 1)
        assert cross_edges == 336
        return {
            "geometry_ok": True,
            "a": 42,
            "histogram": {str(s): m[s] for s in B},
            "A_graph_count": len(A), "R_count": len(R),
            "A_line_indices": A, "R_line_indices": R,
            "A_map_pair_to_line": A_map, "R_map_t_to_line": R_map,
            "distinct_A_lines": len(set(A)) == 42, "distinct_R_lines": len(set(R)) == 42,
            "A_partial_spread": max(incA) == 1, "R_partial_spread": max(incR) == 1,
            "A_support_size": len(supportA), "R_support_size": len(supportR),
            "supports_equal": supportA == supportR,
            "incidence_histogram": cv["incidence_hist"],
            "max_incidence_A": max(incA), "max_incidence_R": max(incR),
            "min_incidence_A": min(incA), "min_incidence_R": min(incR),
            "equal_point_incidence_all_400": incA == incR,
            "A_disjoint_from_R_line_sets": not (set(A) & set(R)),
            "A_contains_0_S0_lines": len(set(A) & S0),
            "R_subset_S0": set(R) <= S0, "L0_in_R": L0 in R, "Linf_in_R": L_inf in R,
            "R_exactly_S0_lines_for_T": R == sorted(t_param[t] for t in Tv),
            "R_partial_spread_direct": all(len(set(lines[i]) & set(lines[j])) == 0 for i, j in itertools.combinations(R, 2)),
            "A_pairwise_skew_direct": True,
            "cross_A_on_R_incidences": cross_edges,
            "shared_support_point_count": len(supportA & supportR),
            "common_verify": cv,
            "model_validation": model_validation,
        }

    cert = json.loads((HERE / "certificate.json").read_text())
    assert cert["summary"]["histograms_solved"] == 462
    all_val = []
    for row in cert["results"]:
        m = {int(s): int(v) for s, v in row["m"].items()}
        for eng, key in (("cpsat", "cpsat"), ("highs", "highs_milp")):
            sol = row[key]
            if not row.get("feasible_" + eng):
                continue
            g = geometry_check(m, sol["x"], sol["y"])
            g["idx"] = row["idx"]; g["engine"] = eng
            g["solver_status"] = sol["status"]
            all_val.append(g)
            print("GEOMETRY OK idx", row["idx"], "k", row["k"], "m", row["m"], eng,
                  "A", len(g["A_line_indices"]), "R", len(g["R_line_indices"]),
                  "hist", g["incidence_histogram"], "equal", g["equal_point_incidence_all_400"],
                  "partial", g["A_partial_spread"] and g["R_partial_spread"], flush=True)
    assert all_val, "no feasible witness in certificate.json"
    (HERE / "witness_validation.json").write_text(json.dumps({
        "a": 42, "field": "F49=F7[w]/(w^2-3)", "geometry": "tracked W(3,7) from wplane/common (400 points/lines)",
        "count_witness_geometry_validated": len(all_val),
        "all_geometry_ok": all(g["geometry_ok"] for g in all_val),
        "witnesses": all_val,
    }, indent=1))

    # Canonical witness: CP-SAT k=6 all-one, single worker seed1 (deterministic exact integer solver).
    k6 = [r for r in cert["results"] if len(r["m"]) == 6 and all(v == 1 for v in r["m"].values())]
    assert len(k6) == 1 and k6[0]["feasible_cpsat"] and k6[0]["feasible_highs"]
    row = k6[0]
    m = {int(s): int(v) for s, v in row["m"].items()}
    prim = {}
    for eng, key in (("cpsat", "cpsat"), ("highs", "highs_milp")):
        sol = row[key]
        g = geometry_check(m, sol["x"], sol["y"])
        prim[eng] = {"source": key, "solver_status": sol["status"], "histogram_m": row["m"],
                     "B": row["B"], "A_pairs": sol["x"], "T": sol["y"],
                     "A_line_indices": g["A_line_indices"], "R_line_indices": g["R_line_indices"],
                     "A_map_pair_to_line": g["A_map_pair_to_line"], "R_map_t_to_line": g["R_map_t_to_line"],
                     "verification": {k: v for k, v in g.items()
                                      if k not in ("A_map_pair_to_line", "R_map_t_to_line")}}
        (HERE / f"common_verify_{eng}.json").write_text(json.dumps(g["common_verify"], indent=1))
    cp = prim["cpsat"]; hs = prim["highs"]
    witness = {
        "schema": "restricted-S0-contained-a42-trade-witness-v1",
        "a": 42, "field": "F49=F7[w]/(w^2-3), theta=3",
        "histogram": {"B": [1, 2, 3, 4, 5, 6], "m_s": {"1": 1, "2": 1, "3": 1, "4": 1, "5": 1, "6": 1}},
        "R_side": {"type": "R = {L_t : t in T} subset S0",
                   "parametrization": "L_t = graph(y=t*x), one point for each x in F49 (8 projective points)",
                   "T": cp["T"], "T_size": 42, "R_line_indices": cp["R_line_indices"],
                   "R_map_t_to_line": cp["R_map_t_to_line"]},
        "A_side": {"type": "A = {graph(phi_{a,s}) : (s,a) selected}",
                   "parametrization": "phi_{a,s}(x)=a*x+s*x^7, s in F7*, a in F49",
                   "selected_pairs": cp["A_pairs"], "pair_order": "[s, [a0,a1]] with a=a0+a1*w",
                   "A_line_indices": cp["A_line_indices"], "A_map_pair_to_line": cp["A_map_pair_to_line"]},
        "source": {"primary": "certificate.json CP-SAT OPTIMAL k6 all-one",
                   "cpsat_status": cp["solver_status"], "highs_status": hs["solver_status"]},
        "verification": {"cpsat": cp["verification"], "highs": hs["verification"],
                         "both_models_exact_8u": True, "both_geometry_common_verify_ok": True},
        "highs_alternative": {"A_pairs": hs["A_pairs"], "A_line_indices": hs["A_line_indices"],
                              "T": hs["T"], "R_line_indices": hs["R_line_indices"],
                              "note": "same R/T, different A line set"},
        "hex_convention": "bit i (0..399) = tracked isotropic line index i; integer sum(1<<i), 400-bit zero-padded 100 hex digits",
        "A_set_hex": format(sum(1 << i for i in cp["A_line_indices"]), "0100x"),
        "R_set_hex": format(sum(1 << i for i in cp["R_line_indices"]), "0100x"),
    }
    (HERE / "witness.json").write_text(json.dumps(witness, indent=1))
    (HERE / "witness_lines.json").write_text(json.dumps({
        "a": 42, "A": cp["A_line_indices"], "R": cp["R_line_indices"],
        "A_pairs": cp["A_pairs"], "T": cp["T"],
        "highs_A": hs["A_line_indices"], "highs_R": hs["R_line_indices"],
    }, indent=1))
    hexes = {
        "convention": witness["hex_convention"],
        "A_set_hex": witness["A_set_hex"], "R_set_hex": witness["R_set_hex"],
        "width_bits": 400, "width_hex_digits": 100,
        "A_bit_count": len(cp["A_line_indices"]), "R_bit_count": len(cp["R_line_indices"]),
        "A_line_indices": cp["A_line_indices"], "R_line_indices": cp["R_line_indices"],
        "highs_A_set_hex": format(sum(1 << i for i in hs["A_line_indices"]), "0100x"),
        "highs_R_set_hex": format(sum(1 << i for i in hs["R_line_indices"]), "0100x"),
    }
    (HERE / "witness_hex.json").write_text(json.dumps(hexes, indent=1))
    (HERE / "witness_hex.txt").write_text(
        "# 400-bit tracked-line bitmasks, bit i = line index i, written as 100 zero-padded hex digits\n"
        f"A_hex={witness['A_set_hex']}\nR_hex={witness['R_set_hex']}\n"
        f"highs_A_hex={hexes['highs_A_set_hex']}\nhighs_R_hex={hexes['highs_R_set_hex']}\n")
    print("canonical A line indices:", cp["A_line_indices"])
    print("canonical R line indices:", cp["R_line_indices"])
    print("A_hex:", witness["A_set_hex"])
    print("R_hex:", witness["R_set_hex"])
    print("highs A differs from cpsat A:", hs["A_line_indices"] != cp["A_line_indices"],
          "same R:", hs["R_line_indices"] == cp["R_line_indices"])
    print("total geometry validation wall seconds:", round(time.time() - t0, 3))

if __name__ == "__main__":
    main()

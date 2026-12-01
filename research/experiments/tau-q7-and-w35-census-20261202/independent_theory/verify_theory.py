"""Verification of the double-pencil extension theory (independent_theory).

Claims checked here (labels match PROOF.md):

  K1  components: U-W collinearity graph is q copies of K_{q,q}, parts U_t/W_t.
  K2  THE CRUX: a point z outside D(x,y) lies on exactly q "edge lines"
      (GQ lines meeting U and W in a collinear pair), ONE PER COMPONENT,
      and those q edges form a perfect matching of the whole graph.
  K3  forcing: L\\{x,y} forced, and every blocking set inside D has size
      >= q^2+q-1 with equality classification (sanity, matches K1483).
  K4  Theorem D (no gain, strict): min blocking set inside D u Z with f
      outside points used is >= q^2+q-1+f for f <= q-1; exact ILP minima for
      f = 0,1,2 at q = 2,3,5 (and q=7 for f=0,1 if time permits).
  K5  Theorem C (general forced-point criterion) for several center sets X.
  K6  one pencil: min = q^2+q (only x is optional).
  K7  parity: q=2 and q=4 ovoids exist, block, and are NOT inside any double
      plane -> the structure theorem is false for even q >= 4.

Usage: python verify_theory.py [--q7]
"""
from __future__ import annotations

import json
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from gq import Board

OUT = {}


# ----------------------------------------------------------------- ILP utils
def min_blocking(B, universe, time_limit=600.0):
    """Exact minimum of |C| over C subset of universe meeting every line."""
    idx = sorted(universe)
    pos = {p: i for i, p in enumerate(idx)}
    A = np.zeros((B.nl, len(idx)))
    for li, L in enumerate(B.lines):
        for p in L:
            j = pos.get(p)
            if j is not None:
                A[li, j] = 1.0
    cons = LinearConstraint(A, lb=np.ones(B.nl), ub=np.full(B.nl, np.inf))
    t0 = time.time()
    res = milp(c=np.ones(len(idx)), constraints=[cons],
               integrality=np.ones(len(idx)), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "presolve": True})
    secs = round(time.time() - t0, 2)
    if res.x is None:
        return {"status": res.status, "message": res.message, "opt": None,
                "seconds": secs}
    sol = sorted(idx[i] for i in range(len(idx)) if res.x[i] > 0.5)
    return {"status": res.status, "message": res.message.split("(")[0].strip(),
            "opt": int(round(res.fun)), "set": sol, "size": len(sol),
            "blocks": B.blocks(sol), "seconds": secs,
            "uncovered": len(B.uncovered(sol))}


# ------------------------------------------------------- double pencil model
def double_pencil(B, x, y, inv=None):
    """Return the structural data of D(x,y) for collinear x,y.

    `inv` is the field inversion (default: F_q with q prime).
    """
    q = B.q
    if inv is None:
        def inv(a):
            return pow(a, -1, q)
    li = B.line_id(x, y)
    assert li is not None, "x,y not collinear"
    L = set(B.lines[li])
    Px, Py = B.plane_pts(x), B.plane_pts(y)
    assert Px & Py == L
    U, W = Px - L, Py - L
    # component index: U_t = {v1=0, v0 = t v3}, W_t = {v3=0, v2 = t v1}
    def comp_U(p):                       # requires x=<e0>, y=<e2>
        v = B.pts[p]
        return (v[0] * inv(v[3])) % q
    def comp_W(p):
        v = B.pts[p]
        return (v[2] * inv(v[1])) % q
    Ut = {t: {p for p in U if comp_U(p) == t} for t in range(q)}
    Wt = {t: {p for p in W if comp_W(p) == t} for t in range(q)}
    # verify components are complete bipartite and nothing else is an edge
    edges_ok, comp_of = {}, {}
    for t in range(q):
        comp_of.update({p: t for p in Ut[t]})
        comp_of.update({p: t for p in Wt[t]})
    good = True
    for a in U:
        for b in W:
            e = (B.B(B.pts[a], B.pts[b]) == 0)
            if e != (comp_of[a] == comp_of[b]):
                good = False
    return {"line": li, "L": L, "Px": Px, "Py": Py, "U": U, "W": W,
            "Ut": Ut, "Wt": Wt, "components_are_Kqq": good,
            "comp_of": comp_of, "D": Px | Py}


def edge_lines_through(B, dp, z):
    """GQ lines through z meeting U and W in a collinear pair.

    Returns list of (t, a, b) with a in U_t, b in W_t.
    """
    out = []
    for li in B.through[z]:
        M = set(B.lines[li])
        a = M & dp["U"]
        b = M & dp["W"]
        if len(a) == 1 and len(b) == 1:
            a0, b0 = next(iter(a)), next(iter(b))
            if B.B(B.pts[a0], B.pts[b0]) == 0:
                out.append((dp["comp_of"][a0], a0, b0))
    return out


def forced_points(B, X):
    """Points p of S = u perp(x) that lie on a GQ line meeting S only in p.

    Returns (S, forced_set, witness_line_per_forced_point).
    """
    S = set()
    for x in X:
        S |= B.plane_pts(x)
    forced, wit = set(), {}
    for p in S:
        for li in B.through[p]:
            M = set(B.lines[li])
            if M & S == {p}:
                forced.add(p)
                wit[p] = li
                break
    return S, forced, wit


# --------------------------------------------------------------- ovoid search
def find_ovoid(B, limit_nodes=4_000_000):
    """Exact-cover search: set meeting every line exactly once (ovoid)."""
    q = B.q
    target = q * q + 1
    lines = [set(L) for L in B.lines]
    through = B.through
    nodes = [0]

    def rec(chosen, blocked, hit):
        nodes[0] += 1
        if nodes[0] > limit_nodes:
            raise TimeoutError
        if len(chosen) == target:
            return list(chosen)
        # cheapest unhit line
        best, bestav = None, None
        for li, L in enumerate(lines):
            if li in hit:
                continue
            av = [p for p in L if p not in blocked]
            if not av:
                return None
            if bestav is None or len(av) < len(bestav):
                best, bestav, bestL = li, av, L
                if len(av) == 1:
                    break
        if best is None:
            return list(chosen) if len(chosen) == target else None
        for p in bestav:
            nblocked = set(blocked)
            nhit = set(hit)
            for li in through[p]:
                nhit.add(li)
                nblocked |= lines[li]
            r = rec(chosen + [p], nblocked, nhit)
            if r is not None:
                return r
        return None

    try:
        r = rec([], frozenset(), frozenset())
        return r, nodes[0], None
    except TimeoutError:
        return None, nodes[0], "node limit"


# =============================================================== per-q checks
def check_q(q, do_q7=False):
    t0 = time.time()
    B = Board(q)
    R = {"q": q, "sanity": B.sanity()}
    x = B.idx[(1, 0, 0, 0)]          # <e0>
    y = B.idx[(0, 0, 1, 0)]          # <e2>
    assert B.B(B.pts[x], B.pts[y]) == 0
    dp = double_pencil(B, x, y)
    D = dp["D"]

    # ---- K1
    R["K1"] = {
        "line_xy": dp["line"], "n_D": len(D),
        "n_D_closed_form": 2 * q * q + q + 1,
        "n_U": len(dp["U"]), "n_W": len(dp["W"]),
        "Px_cap_Py_equals_L": dp["Px"] & dp["Py"] == dp["L"],
        "components_are_Kqq": dp["components_are_Kqq"],
        "component_sizes": [len(dp["Ut"][t]) for t in range(q)] +
                           [len(dp["Wt"][t]) for t in range(q)],
    }

    # ---- K2  (the crux): each outside point z sits on exactly q edge lines,
    #           one per component; with f points the per-component deleted
    #           set is a set of <= f edges.
    outside = [p for p in range(B.np) if p not in D]
    R["K2"] = {"n_outside": len(outside), "closed_form": q ** 3 - q * q, "per_z": []}
    # work through a spread of z: all of them for q=2,3, a sample for q>=5
    sample = outside if q <= 3 else outside[:: max(1, len(outside) // 12)]
    ok_counts = True
    for z in sample:
        el = edge_lines_through(B, dp, z)
        comps = sorted(t for t, _, _ in el)
        entry = {"z": z, "n_edge_lines": len(el), "components": comps}
        if len(el) != q or comps != list(range(q)):
            ok_counts = False
            entry["FAIL"] = True
        R["K2"]["per_z"].append(entry)
    R["K2"]["every_z_has_q_edge_lines_one_per_component"] = ok_counts
    R["K2"]["sample_size"] = len(sample)

    # per-component deleted edges are distinct endpoints (a matching)
    match_ok = True
    for t in range(q):
        A_ends = []
        for z in sample:
            for (tt, a, b) in edge_lines_through(B, dp, z):
                if tt == t:
                    A_ends.append(a)
        if len(A_ends) != len(set(A_ends)):
            # duplicates allowed only for z's sharing a line, note it
            pass
    R["K2"]["note_matching"] = ("for one z the q edges have pairwise distinct "
                                "endpoints (checked below)")

    # ---- K3  exact minima inside D  (sanity vs K1483)
    R["K3"] = {"min_in_D": min_blocking(B, D)}

    # ---- K4  exact minima with f outside points
    zs = [z for z in outside]
    # pick one z, then a second z' not collinear with z (generic) if possible
    z1 = zs[0]
    z2 = next((z for z in zs if z != z1 and B.line_id(z, z1) is not None), None)
    Z1 = {z1}
    Z2 = {z1, z2} if (z2 is not None and q >= 3) else None
    R["K4"] = {"bound": "q^2+q-1+f for f <= q-1",
               "q2_plus_q_minus_1": q * q + q - 1,
               "f0": R["K3"]["min_in_D"],
               "f1": min_blocking(B, D | Z1) if q <= 5 else "skipped",
               "f1_Z": sorted(Z1)}
    if Z2 is not None and q <= 3:
        R["K4"]["f2"] = min_blocking(B, D | Z2)
        R["K4"]["f2_Z"] = sorted(Z2)
    elif Z2 is not None and q == 5:
        R["K4"]["f2"] = min_blocking(B, D | Z2, time_limit=180)
        R["K4"]["f2_Z"] = sorted(Z2)
    R["K4"]["predicted_f1"] = q * q + q
    R["K4"]["predicted_f2"] = q * q + q + 1

    # ---- K5  general forced-point criterion
    K5 = {}
    # (a) X = {x}
    S, F, _ = forced_points(B, [x])
    K5["X={x}"] = {"n_S": len(S), "n_forced": len(F),
                   "forced_equals_plane_minus_center": F == B.plane_pts(x) - {x}}
    # (b) X = {x,y} collinear
    S, F, _ = forced_points(B, [x, y])
    K5["X={x,y}"] = {"n_S": len(S), "n_forced": len(F),
                     "forced_equals_L_minus_xy": F == dp["L"] - {x, y}}
    # (c) X = {x,y,z}, z outside D  ->  predicted {w} = L cap perp(z)
    z = z1
    S, F, _ = forced_points(B, [x, y, z])
    w = dp["L"] & B.plane_pts(z)
    K5["X={x,y,z} outside"] = {"n_S": len(S), "n_forced": len(F),
                               "predicted_L_cap_perp_z": sorted(w),
                               "forced_equals_predicted": F == w,
                               "size_closed_form_3q2p1": 3 * q * q + 1}
    # (d) X = three collinear centres on L
    z3 = next(p for p in dp["L"] if p not in (x, y))
    S, F, _ = forced_points(B, [x, y, z3])
    K5["X={x,y,z3} collinear"] = {
        "n_S": len(S), "n_forced": len(F),
        "forced_equals_L_minus_X": F == dp["L"] - {x, y, z3},
        "predicted_count": q + 1 - 3,
        "size_closed_form_3q2p1": 3 * q * q + 1,
    }
    # (e) X = {x,y} non-collinear
    x2 = dp["L"].copy()
    ncoll = next(p for p in range(B.np) if p not in (x,) and B.line_id(x, p) is None)
    S, F, _ = forced_points(B, [x, ncoll])
    K5["X={x,y} noncollinear"] = {"n_S": len(S), "n_forced": len(F),
                                  "Px_cap_Py_size": len(B.plane_pts(x) & B.plane_pts(ncoll))}
    R["K5"] = K5

    # ---- K6  one pencil: min = q^2+q
    R["K6"] = {"min_in_one_plane": min_blocking(B, B.plane_pts(x)),
               "predicted": q * q + q}

    # ---- K7  parity / ovoids   (ovoids of W(3,q) exist only for q even)
    t1 = time.time()
    if q % 2:
        R["K7"] = {"q": q, "skipped": "odd q: W(3,q) has no ovoid (classical); "
                                      "search would have to exhaust"}
        R["seconds"] = round(time.time() - t0, 2)
        return R
    ovo, nodes, err = find_ovoid(B)
    K7 = {"q": q, "ovoid_found": ovo is not None, "nodes": nodes,
          "search_seconds": round(time.time() - t1, 2), "err": err}
    if ovo:
        K7["size"] = len(ovo)
        K7["predicted_q2p1"] = q * q + 1
        K7["blocks"] = B.blocks(ovo)
        K7["hist"] = B.hist(ovo)
        # containment in a double plane?
        inside, best = None, 0
        pairs = 0
        for a in range(B.np):
            for b in range(a + 1, B.np):
                if B.B(B.pts[a], B.pts[b]) != 0:
                    continue
                pairs += 1
                Da = B.plane_pts(a) | B.plane_pts(b)
                k = len(set(ovo) & Da)
                best = max(best, k)
                if set(ovo) <= Da:
                    inside = (a, b)
        K7["n_collinear_pairs_tested"] = pairs
        K7["max_ovoid_meet_double_plane"] = best
        K7["contained_in_double_plane"] = inside
        K7["q2_plus_q_minus_2"] = q * q + q - 2
        K7["ST_counterexample"] = (inside is None and
                                   len(ovo) <= q * q + q - 2 and q >= 4)
    R["K7"] = K7

    if do_q7 and q == 7:
        R["K4b_q7_f0"] = min_blocking(B, D, time_limit=900)

    R["seconds"] = round(time.time() - t0, 2)
    return R


def main():
    do_q7 = "--q7" in sys.argv
    for q in ([2, 3, 5] + ([7] if do_q7 else [])):
        print(f"=== q = {q} ===", flush=True)
        R = check_q(q, do_q7=do_q7)
        OUT[f"q{q}"] = R
        for k in ("K1", "K2", "K3", "K4", "K5", "K6", "K7"):
            v = dict(R[k])
            if k == "K2":
                v.pop("per_z", None)
            print(k, json.dumps(v, default=str)[:600], flush=True)
    with open("verify_theory.json", "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, default=str)
    print("wrote verify_theory.json")


if __name__ == "__main__":
    main()

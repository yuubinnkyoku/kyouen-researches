"""Round 72: two global tests that the maximum-cap complex had never faced.

Neither test looks at links or homology:

  * purity and the pseudomanifold condition: every facet has the same size and every
    codimension-one face lies in exactly two facets;
  * orientability: a sign assignment to the facets making the ridge incidences cancel
    (a two-colouring of the dual graph).  For a connected closed orientable
    d-pseudomanifold this proves H_d(X;Z) = Z, which upgrades the rank-1 statement of
    K2033 to an exact one;
  * Dehn-Sommerville: h_i = h_{d-i} for a homology manifold.  The h-vector is computed
    from the f-vector alone.

All eight complexes (four boards x {Delta, M}) are tested, so the published claim that only
M(W(3,3)) can be a closed manifold gets an independent, purely combinatorial check.
"""

import hashlib
import importlib.util
import json
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
OUT = os.path.join(HERE, "output")
ROUND62 = os.path.join(EXP, "cap-complex-homology-20261209")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


CC = _load("cc62", os.path.join(ROUND62, "capcomplex.py"))


def h_vector(f):
    """h_k = sum_{j<=k} (-1)^(k-j) C(d-j, k-j) f_{-1}, with f_{-1} = 1 and d = #vertices
    of a facet.  f here is (f_0, ..., f_{d-1})."""
    d = len(f)
    h = []
    for k in range(d + 1):
        tot = 0
        for j in range(k + 1):
            fj = 1 if j == 0 else f[j - 1]
            c = comb(d - j, k - j) if 0 <= k - j <= d - j else 0
            tot += (-1) ** (k - j) * c * fj
        h.append(tot)
    return h


def faces_from_masks(masks, n):
    return [tuple(i for i in range(n) if m >> i & 1) for m in masks]


def purity_and_ridges(facets):
    """(pure, every_ridge_in_exactly_two, ridge->facet map) for a facet list."""
    sizes = {len(f) for f in facets}
    pure = len(sizes) == 1
    if not pure:
        return False, False, {}
    d = max(sizes)
    ridge_map = {}
    for f in facets:
        for j in range(d):
            r = tuple(f[:j] + f[j + 1:])
            ridge_map.setdefault(r, []).append(f)
    ok = all(len(v) == 2 for v in ridge_map.values())
    return True, ok, ridge_map


def orientable(facets):
    """Sign assignment s(Q) in {+1,-1} with s(Q)*(-1)^pos + s(Q')*(-1)^pos' = 0 across every
    ridge.  Returns (assignable, n_components, conflict)."""
    pure, ok, ridge_map = purity_and_ridges(facets)
    if not pure or not ok:
        return None, 0, None
    d = len(facets[0])
    adj = {}
    for r, (q1, q2) in ridge_map.items():
        p1 = [i for i in range(d) if tuple(q1[:i] + q1[i + 1:]) == r][0]
        p2 = [i for i in range(d) if tuple(q2[:i] + q2[i + 1:]) == r][0]
        rel = -1 * (-1) ** p1 * (-1) ** p2  # s(q2) = rel * s(q1)
        adj.setdefault(q1, []).append((q2, rel))
        adj.setdefault(q2, []).append((q1, rel))
    sign = {}
    comps = 0
    for start in facets:
        if start in sign:
            continue
        comps += 1
        sign[start] = 1
        stack = [start]
        while stack:
            q = stack.pop()
            for q2, rel in adj[q]:
                want = rel * sign[q]
                if q2 in sign:
                    if sign[q2] != want:
                        return False, comps, (q, q2)
                else:
                    sign[q2] = want
                    stack.append(q2)
    return True, comps, None


def facets_of(faces, n):
    """Inclusion-maximal faces, in O(#faces * n): a face is a facet iff no one-point
    extension is a face (faces are downward closed).  The quadratic version took minutes
    on H(3,4)'s 112,125 faces."""
    fs = set(faces)
    out = []
    for f in fs:
        s = set(f)
        if not any(tuple(sorted(f + (p,))) in fs for p in range(n) if p not in s):
            out.append(f)
    return sorted(out)


def analyse(faces, n):
    facets = facets_of(faces, n)
    d = max(len(f) for f in facets)
    by = {}
    for f in faces:
        by[len(f)] = by.get(len(f), 0) + 1
    fvec = [by.get(k + 1, 0) for k in range(d)]
    pure, ridge_ok, _ = purity_and_ridges(facets)
    ori, comps, conflict = orientable(facets)
    out = {
        "n_faces": len(faces), "dim": d - 1, "facets": len(facets),
        "f_vector": fvec, "pure": pure,
        "every_ridge_in_two": ridge_ok,
        "pseudomanifold": bool(pure and ridge_ok),
        "orientable": ori, "dual_components": comps,
        "h_vector": h_vector(fvec),
        "symmetric_h": None,
        "euler_characteristic": None,
        "dehn_sommerville": None,
        "ds_residuals": None,
    }
    if out["dim"] >= 0:
        h = out["h_vector"]
        out["symmetric_h"] = h == h[::-1]
        out["euler_characteristic"] = sum((-1) ** j * fvec[j] for j in range(len(fvec)))
        # Generalized Dehn-Sommerville for a homology (d-1)-manifold, d = facet size:
        #   h_i - h_{d-i} = (-1)^i C(d,i) (chi(S^{d-1}) - chi(X))
        # The classical symmetric form is the special case chi = 2, which cannot hold here:
        # chi(M) = 4 (CP^3's value).
        dd = len(fvec)
        chi_s = 1 + (-1) ** (dd - 1)
        delta = chi_s - out["euler_characteristic"]
        res = [h[i] - h[dd - i] - (-1) ** i * comb(dd, i) * delta for i in range(dd + 1)]
        out["ds_residuals"] = res
        out["dehn_sommerville"] = all(r == 0 for r in res)
    return out


def main():
    arts = {}
    for name in CC.BOARD_ORDER:
        b = CC.board(name)
        n = b["n"]
        levels, _ = CC.cap_levels(b)
        mlv = CC.subcomplex_generated(levels[-1], b["alpha"])
        for tag, L in (("delta", levels), ("M", mlv)):
            faces = set()
            for masks in L:
                for m in masks:
                    faces.add(tuple(i for i in range(n) if m >> i & 1))
            arts[f"{name}/{tag}"] = analyse(faces, n)
    txt = json.dumps(arts, sort_keys=True, indent=1, ensure_ascii=False) + "\n"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "global.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print("sha256", hashlib.sha256(txt.encode()).hexdigest())
    for key, r in arts.items():
        print(f"{key:14s} dim={r['dim']:2d} facets={r['facets']:5d} f={tuple(r['f_vector'])}")
        print(f"{'':14s}   pure={r['pure']} ridge2={r['every_ridge_in_two']} pseudo={r['pseudomanifold']} "
              f"orientable={r['orientable']} comps={r['dual_components']} DS={r['dehn_sommerville']}")
        print(f"{'':14s}   h={tuple(r['h_vector'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

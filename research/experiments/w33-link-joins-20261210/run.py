"""Round 71: two questions the link picture left open.

1. K2046 concluded three link types are joins but left the rest undecided, and the criterion
   it used (components of the complement of the 1-skeleton) needs the complex to be flag.
   Here the question is decided for every type by testing *suspension* directly, which needs
   no flag hypothesis: X = Sigma(Y) with apices a, b iff the facet set of X is exactly
   {a} u G and {b} u G for G running over the facets of Y = X[V - {a,b}].  A positive answer
   is a proof that X is a suspension; recursion then peels further S^0 factors.

2. K2058 excluded torsion only for p <= 7.  The sparse modular rank makes a wider range
   affordable, so every prime up to 97 is tested for the link types that are not joins.
"""

import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
OUT = os.path.join(HERE, "output")
ROUND69 = os.path.join(EXP, "w33-fundamental-group-20261210")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


W = _load("w33_69", os.path.join(ROUND69, "w33.py"))
R70 = _load("census70", os.path.join(EXP, "cap-complex-pi1-census-20261210", "run.py"))
PRIMES = [p for p in range(2, 98) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def facets_of(faces):
    """Inclusion-maximal faces.  Compare as frozensets: f < g on tuples is lexicographic,
    which silently returns every face as maximal (this cost me a wrong "no suspensions")."""
    fs = {frozenset(f) for f in map(tuple, faces)}
    return sorted(tuple(sorted(f)) for f in fs
                  if not any(f < g for g in fs if len(g) > len(f)))


def induced(faces, keep):
    keep = set(keep)
    return [f for f in faces if set(f) <= keep]


def suspension_apices(faces):
    """All pairs (a,b) with X = Sigma(Y); returns the list of (a, b, Y facets)."""
    fac = facets_of(faces)
    verts = sorted({x for f in fac for x in f})
    out = []
    for a in verts:
        for b in verts:
            if a >= b:
                continue
            if any((a in f) == (b in f) for f in fac):
                continue
            rest = [v for v in verts if v not in (a, b)]
            Y = induced(faces, rest)
            yfac = set(facets_of(Y))
            if not yfac:
                continue
            want = {tuple(sorted((a,) + g)) for g in yfac} | {tuple(sorted((b,) + g)) for g in yfac}
            if want == set(fac):
                out.append((a, b, len(yfac)))
    return out


def join_decomposition(faces):
    """Peel S^0 factors while the complex is a suspension; returns the depth and the apices
    at each step, so a positive answer is a chain of proofs."""
    steps = []
    cur = list(faces)
    while True:
        pairs = suspension_apices(cur)
        if not pairs:
            return steps, cur
        a, b, nyf = pairs[0]
        steps.append({"apices": [a, b], "equator_facets": nyf})
        cur = induced(cur, {x for f in cur for x in f} - {a, b})


def link_faces(Mfac, F):
    r = set(F)
    return W.faces_of({tuple(x for x in Q if x not in r) for Q in Mfac if r <= set(Q)})


def main():
    pts = W.points()
    caps = W.enumerate_caps(pts)
    trapped = [c for c in W.maximal_caps(caps) if len(c) == 4]
    Mfaces = W.M_faces(caps, trapped)
    Mfac = W.facets(Mfaces)
    assert len(Mfaces) == 39964 and len(Mfac) == 2880

    arts = {"links": {}, "primes": PRIMES, "hard_types": {}}
    for s in range(1, 7):
        counts = {}
        for C in Mfaces:
            if len(C) != s + 1:
                continue
            for sub in W._subsets(C, s):
                counts[sub] = counts.get(sub, 0) + 1
        classes = {}
        for F, nv in sorted(counts.items()):
            classes.setdefault(nv, []).append(F)
        for nv, members in sorted(classes.items()):
            F = members[0]
            faces = link_faces(Mfac, F)
            dim = max(len(f) for f in faces) - 1
            steps, residue = join_decomposition(faces)
            arts["links"][f"{s}/{nv}"] = {
                "face_size": s, "dim": dim, "vertices": nv,
                "faces_with_this_vertex_count": len(members),
                "suspension_depth": len(steps),
                "steps": steps,
                "residue_dim": (max((len(f) for f in residue), default=0) - 1),
                "residue_vertices": len({x for f in residue for x in f}),
                "residue_f_vector": list(W.f_vector(set(residue)))[1:],
            }
    # every prime up to 97 for the types that are not suspensions
    for key, r in arts["links"].items():
        if r["suspension_depth"]:
            continue
        s, nv = int(key.split("/")[0]), int(key.split("/")[1])
        counts = {}
        for C in Mfaces:
            if len(C) != s + 1:
                continue
            for sub in W._subsets(C, s):
                counts[sub] = counts.get(sub, 0) + 1
        F = min(c for c, v in counts.items() if v == nv)
        faces = link_faces(Mfac, F)
        base = R70.reduced_betti(faces, 2)
        bad = [p for p in PRIMES if R70.reduced_betti(faces, p) != base]
        arts["hard_types"][key] = {"dim": r["dim"], "betti": base,
                                   "primes_tested": len(PRIMES), "primes_disagreeing": bad}
        assert not bad, (key, bad)
    txt = json.dumps(arts, sort_keys=True, indent=1, ensure_ascii=False) + "\n"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "joins.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print("sha256", hashlib.sha256(txt.encode()).hexdigest())
    for key, r in arts["links"].items():
        print(f"  {key:6s} dim={r['dim']:2d} nv={r['vertices']:2d} "
              f"susp_depth={r['suspension_depth']} residue_dim={r['residue_dim']} "
              f"residue_nv={r['residue_vertices']} f={tuple(r['residue_f_vector'])}")
    for key, r in arts["hard_types"].items():
        print(f"  hard {key:6s} primes={r['primes_tested']} disagreeing={r['primes_disagreeing']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

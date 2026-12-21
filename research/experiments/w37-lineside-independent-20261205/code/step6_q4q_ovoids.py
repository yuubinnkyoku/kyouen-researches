"""Independent cross-check of the spread counts via the dual quadrangle Q(4,q).

Klein correspondence (verified computationally in w37lib.klein_check):
  lines of W(3,q) <-> points of the parabolic quadric
      Q(4,q):  Q(y) = -y0^2 - y1*y4 + y2*y3 = 0   in PG(4,q)
  two lines of W(3,q) meet  <->  the two image points are collinear on Q(4,q).

Hence  spreads of W(3,q)  <->  ovoids of Q(4,q)  (q^2+1 pairwise
non-collinear points).  For q an odd prime it is a theorem of Ball-Govaerts-
Storme that every ovoid of Q(4,q) is an elliptic quadric, i.e. the section of Q
by a hyperplane H with Q cap H = Q^-(3,q) (q^2+1 points, no lines).

So the number of elliptic hyperplane sections of Q(4,q) must equal the number of
spreads of W(3,q).  This is checked here completely independently of all the
incidence-matrix machinery:  points of Q are enumerated directly from the
quadratic form, hyperplanes from linear functionals, and the section type is
determined by counting points.
"""
from __future__ import annotations
import itertools, json, time
from pathlib import Path
import numpy as np
from w37lib import GF

OUT = Path(__file__).resolve().parent.parent / "outputs"

def q4q_points(q):
    F = GF(q)
    pts = []
    for pivot in range(5):
        free = [i for i in range(5) if i > pivot]
        for vals in itertools.product(range(q), repeat=len(free)):
            v = [0]*5; v[pivot] = 1
            for i, a in zip(free, vals): v[i] = a
            pts.append(tuple(v))
    # isotropic for the quadratic form
    iso = [p for p in pts if (-p[0]*p[0] - p[1]*p[4] + p[2]*p[3]) % q == 0]
    return pts, iso

def hyperplanes(q):
    """All projective hyperplanes of PG(4,q) as normalised coefficient vectors."""
    F = GF(q)
    out = []
    for pivot in range(5):
        free = [i for i in range(5) if i > pivot]
        for vals in itertools.product(range(q), repeat=len(free)):
            a = [0]*5; a[pivot] = 1
            for i, v in zip(free, vals): a[i] = v
            out.append(tuple(a))
    return out

def main():
    doc = {"experiment": "w37-lineside-independent-20261205",
           "step": "6-q4q-ovoid-count",
           "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "results": []}
    for q in (3, 5, 7):
        t0 = time.perf_counter()
        allpts, iso = q4q_points(q)
        H = hyperplanes(q)
        coords = np.array(iso, dtype=np.int64)
        counts = {}
        for a in H:
            av = np.array(a, dtype=np.int64) % q
            on = ((coords @ av) % q) == 0
            c = int(on.sum())
            counts[c] = counts.get(c, 0) + 1
        n_ell = counts.get(q*q + 1, 0)
        # --- are any two ovoids (= elliptic sections) disjoint? ---
        ell = []
        for a in H:
            av = np.array(a, dtype=np.int64) % q
            on = ((coords @ av) % q) == 0
            if int(on.sum()) == q*q + 1:
                ell.append(on)
        E = np.array(ell, dtype=bool)          # (n_ovoids, n_points)
        n_disj_pairs = 0
        n_pairs = 0
        for i in range(len(E)):
            n_pairs += len(E) - i - 1
            both = (E[i+1:] & E[i]).any(axis=1)
            n_disj_pairs += int((~both).sum())
        doc["results"].append({
            "q": q,
            "points_of_PG4": len(allpts),
            "points_of_Q4q": len(iso),
            "expected_points_of_Q4q": (q+1)*(q*q+1),
            "hyperplanes": len(H),
            "section_size_histogram": {str(k): v for k, v in sorted(counts.items())},
            "n_elliptic_sections_equals_n_ovoids": n_ell,
            "ovoid_pairs_checked": n_pairs,
            "disjoint_ovoid_pairs": n_disj_pairs,
            "seconds": round(time.perf_counter()-t0, 2),
        })
        print(f"q={q}: |Q|={len(iso)} hyperplanes={len(H)} "
              f"sections={ {k: v for k, v in sorted(counts.items())} } "
              f"-> elliptic (ovoid) sections = {n_ell}; "
              f"disjoint ovoid pairs = {n_disj_pairs} of {n_pairs} "
              f"({time.perf_counter()-t0:.1f}s)", flush=True)
    with open(OUT / "q4q_ovoids.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
    print("wrote", OUT / "q4q_ovoids.json")
    return doc

if __name__ == "__main__":
    main()

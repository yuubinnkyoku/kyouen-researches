"""Round 112: impurity and the defect spectrum of the cap complex.

Four things were open after round 111.

1.  **Why** ``Delta`` fails to be a homology manifold.  Round 110 answered it face
    by face, spending a full link census.  But a closed ``Z``-homology
    ``d``-manifold is *pure*: if ``sigma`` is a maximal face with ``|sigma| < d+1``
    then ``lk_X(sigma)`` is empty, so all of its reduced homology vanishes, while
    the definition demands ``H~_{d-1-|sigma|}(lk sigma) = Z`` in the non-negative
    degree ``d - |sigma|``.  A complex with two facet sizes is therefore a
    homology manifold of no dimension, and ``Delta`` has a defect cap on every
    board.  The ``Delta`` side of round 110 needs no link census.

2.  **What the defect caps are.**  Round 111 identified them as sets and left
    their geometry unidentified.  Here each defect size is a single orbit of the
    full collinearity group with a constant collinearity profile, and on
    ``W(3,3)`` the caps are identified exactly, from coordinates, as the
    non-isotropic lines of ``PG(3,3)``.

3.  **Where ``Delta``'s homology lives.**  Every facet of ``Delta`` is a maximum
    cap or a defect cap, so ``Delta = M union Y`` with ``Y`` the complex generated
    by the defect caps.  Mayer--Vietoris over ``F_2`` then forces, in every degree
    ``k`` with ``H_{k-1}(Delta;F_2) = 0``,

        beta_k(Delta) = beta_{k-1}(M cap Y) - beta_{k-1}(M) - beta_{k-1}(Y).

    That identity is measured here; it turns round 111's ``89 = 90 - 1`` from a
    coincidence into bookkeeping.

4.  **The smallest maximal cap.**  Empirically ``max(s,t) + 1`` on all four
    boards.

Everything is over ``F_2`` where it is compared with round 111, and the two small
complexes are additionally measured integrally to show that no torsion is hiding
there.  Published numbers are gates only: ``alpha`` and the maximum-cap census are
``K1827``, the face counts and Betti numbers of ``Delta`` and ``M`` are round
111's, and ``M(W(3,3))`` being a closed 6-manifold is ``K2090``/``K2096``.
"""

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXP, "w3q-link-locality-20261216"))
import links as LK  # noqa: E402

# ``DEFECT_BOARDS`` narrows the sweep so that the mutation driver can re-run the
# suite against a gutted copy cheaply; the artifact always uses all four.
BOARDS = tuple(os.environ.get("DEFECT_BOARDS",
                             "doily|GQ(2,4)|W(3,3)|H(3,4)").split("|"))
ORDER = {"doily": (2, 2), "GQ(2,4)": (2, 4), "W(3,3)": (3, 3), "H(3,4)": (4, 2)}
# Boards whose integral Smith normal form stays in budget.  H(3,4) has 4,536
# defect facets whose closure is far past it, so it is measured structurally only.
EXACT = ("doily", "GQ(2,4)", "W(3,3)")
# Mod 2 Betti numbers of M and Delta, round 111 (output/flagclosure.json).
PUBLISHED = {"doily": ([1, 10, 0, 0, 0], [1, 0, 10, 0, 0]),
             "GQ(2,4)": ([1, 0, 0, 190, 0, 0], [1, 0, 0, 0, 26, 0]),
             "W(3,3)": ([1, 0, 1, 0, 1, 0, 1], [1, 0, 0, 89, 1, 0, 1]),
             "H(3,4)": ([1, 0, 0, 1796, 0, 0, 0, 0, 0],
                        [1, 0, 0, 0, 387, 24, 1, 0, 0])}


# --------------------------------------------------------------------- bit helpers
def apply_mask(perm, mask):
    """Image of a face mask under a point permutation."""
    out = 0
    rest = mask
    while rest:
        low = rest & -rest
        rest ^= low
        out |= 1 << perm[low.bit_length() - 1]
    return out


def face_set(levels):
    return {face for level in levels for face in level}


def generated(faces):
    return LK.generated_complex(sorted(faces))


def proper_facets(levels, n):
    """The faces that are maximal under inclusion.

    ``levels[k]`` holds the faces of size ``k + 1``, so the last occupied level is
    the facet list only while the complex is pure -- which is exactly what fails
    here.  A face is maximal iff no one-vertex extension of it is a face.
    """
    faces = face_set(levels)
    out = []
    for face in faces:
        rest = ((1 << n) - 1) & ~face
        while rest:
            low = rest & -rest
            rest ^= low
            if (face | low) in faces:
                break
        else:
            out.append(face)
    return sorted(out, key=lambda mask: (-mask.bit_count(), mask))


def orbits(elements, masks):
    """``<elements>``-orbits of the given masks."""
    left = set(masks)
    out = []
    for mask in sorted(masks):
        if mask not in left:
            continue
        orbit = {apply_mask(perm, mask) for perm in elements} & left
        out.append(sorted(orbit))
        left -= orbit
    return out


def collinear_masks(cap, adj, n):
    """``collinear_masks[t]`` = points outside ``cap`` collinear with ``t`` of it."""
    collinear = [0] * n
    for vertex in LK.bits(cap):
        rest = adj[vertex]
        while rest:
            low = rest & -rest
            rest ^= low
            collinear[low.bit_length() - 1] += 1
    out = [0] * (cap.bit_count() + 1)
    for vertex in range(n):
        if cap >> vertex & 1:
            continue
        out[collinear[vertex]] |= 1 << vertex
    return out


def profile(cap, adj, n):
    """``N_t`` = points outside ``cap`` collinear with exactly ``t`` of its members."""
    return [mask.bit_count() for mask in collinear_masks(cap, adj, n)]


# ------------------------------------------------------------------ the impurity gate
def manifold_failure(faces, facet):
    """Witness that a complex with face set ``faces`` is no homology manifold.

    The link of a *maximal* face is empty, so every reduced homology group of it
    vanishes.  If the facet is not of the top dimension ``d``, the definition
    demands ``Z`` in degree ``d - |facet| >= 0``, which the empty link cannot
    supply.  At a top-dimensional facet the required degree is ``-1``, where the
    empty link is correct -- that control is what makes the gate discriminate.
    """
    top = max(face.bit_count() for face in faces) - 1
    size = facet.bit_count()
    link = {other & ~facet for other in faces
            if other & facet == facet and other.bit_count() > size}
    degree = top - size
    return {"facet": LK.bits(facet), "facet_size": size, "dim": top,
            "required_degree": degree, "link_size": len(link),
            "contradiction": degree >= 0 and not link}


# --------------------------------------------------------------- independent alpha gate
def max_independent(adj, n):
    """Exact maximum independent set, as a maximum clique of the complement.

    Greedy colouring supplies the bound (Tomita).  This is an independent check of
    the loader's hard-coded ``alpha``: the cap enumeration it feeds is cut off at
    ``alpha``, so a check against that enumeration would be circular.
    """
    full = (1 << n) - 1
    comp = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    best = 0

    def expand(candidates, size):
        nonlocal best
        if not candidates:
            best = max(best, size)
            return
        order, colours = [], []
        remaining, colour = candidates, 0
        while remaining:
            colour += 1
            free = remaining
            while free:
                low = free & -free
                free ^= low
                vertex = low.bit_length() - 1
                order.append(vertex)
                colours.append(colour)
                remaining ^= low
                free &= ~comp[vertex]
        for index in range(len(order) - 1, -1, -1):
            if size + colours[index] <= best:
                return
            vertex = order[index]
            expand(candidates & comp[vertex], size + 1)
            candidates &= ~(1 << vertex)

    expand(full, 0)
    return best


# ------------------------------------------------------------ geometry, W(3,3) only
def symplectic_model():
    """The 40 points of ``W(3,3)`` in the loader's order, with the form and a rank.

    ``symp_board`` builds its point list by normalising the first non-zero entry of
    every non-zero 4-vector over GF(3) to 1, which is reproduced here exactly, so
    index ``i`` is the same point in both.
    """
    add = [[(a + b) % 3 for b in range(3)] for a in range(3)]
    mul = [[(a * b) % 3 for b in range(3)] for a in range(3)]
    inverse = [0, 1, 2]
    points, seen = [], set()
    for vector in itertools.product(range(3), repeat=4):
        if not any(vector):
            continue
        first = next(x for x in vector if x != 0)
        canon = tuple(mul[inverse[first]][x] for x in vector)
        if canon not in seen:
            seen.add(canon)
            points.append(canon)

    def form(x, y):
        acc = 0
        for a, b, c, d in ((0, 2, 2, 0), (1, 3, 3, 1)):
            acc = add[acc][mul[x[a]][y[b]]]
            acc = add[acc][(3 - mul[x[c]][y[d]]) % 3]
        return acc

    def rank(vectors):
        rows = [list(v) for v in vectors]
        pivot = 0
        for column in range(4):
            where = None
            for i in range(pivot, len(rows)):
                if rows[i][column] % 3:
                    where = i
                    break
            if where is None:
                continue
            rows[pivot], rows[where] = rows[where], rows[pivot]
            scale = inverse[rows[pivot][column] % 3]
            rows[pivot] = [mul[scale][x] % 3 for x in rows[pivot]]
            for i in range(len(rows)):
                if i != pivot and rows[i][column] % 3:
                    factor = rows[i][column] % 3
                    rows[i] = [(rows[i][k] - mul[factor][rows[pivot][k]]) % 3
                               for k in range(4)]
            pivot += 1
        return pivot

    return points, form, rank


_LINES = []


def nonisotropic_lines():
    """The point sets of projective lines of ``PG(3,3)`` holding no orthogonal pair."""
    if _LINES:
        return _LINES[0]
    points, form, rank = symplectic_model()
    out = set()
    for quad in itertools.combinations(range(len(points)), 4):
        vectors = [points[i] for i in quad]
        if rank(vectors) != 2:
            continue
        if any(form(vectors[a], vectors[b]) == 0
               for a in range(4) for b in range(a + 1, 4)):
            continue
        out.add(sum(1 << i for i in quad))
    _LINES.append(out)
    return out


# ---------------------------------------------------------------- doily, S_6 model
def doily_triads(points=6):
    """The 20 triads ``{ab, ac, bc}``, each mapped to the duads on the complement."""
    duads = list(itertools.combinations(range(points), 2))
    where = {duad: i for i, duad in enumerate(duads)}
    triads = {}
    for triple in itertools.combinations(range(points), 3):
        mask = sum(1 << where[duad] for duad in itertools.combinations(triple, 2))
        complement = sorted(set(range(points)) - set(triple))
        triads[mask] = sum(1 << where[duad]
                           for duad in itertools.combinations(complement, 2))
    return triads


# ----------------------------------------------------------------------- per board
def analyse(name):
    data = LK.board_faces(name)
    n, alpha = data["n"], data["alpha"]
    full = (1 << n) - 1
    adj = [(full ^ data["nbr"][u]) & ~(1 << u) for u in range(n)]
    delta, maxcaps, group = data["delta"], data["maxcaps"], data["group"]
    m_faces, d_faces = face_set(data["M"]), face_set(delta)
    s, t = ORDER[name]

    facets = proper_facets(delta, n)
    sizes = sorted({face.bit_count() for face in facets})
    defect = [face for face in facets if face.bit_count() < alpha]
    Y = generated(defect) if defect else [[]]
    y_faces = face_set(Y)
    meet = m_faces & y_faces

    entry = {
        "board": name, "order": [s, t], "points": n, "alpha": alpha,
        "alpha_gate": max_independent(adj, n),
        "facet_sizes": sizes, "pure": len(sizes) == 1,
        "maximum_caps": len(maxcaps), "defect_caps": len(defect),
        "defect_by_size": {str(k): sum(1 for f in defect if f.bit_count() == k)
                           for k in sorted({f.bit_count() for f in defect})},
        "minimal_maximal_cap": min((f.bit_count() for f in facets), default=0),
        "max_s_t_plus_one": max(s, t) + 1,
        "faces_delta": len(d_faces), "faces_M": len(m_faces),
        "faces_Y": len(y_faces), "faces_meet": len(meet),
        "M_union_Y_equals_delta": (m_faces | y_faces) == d_faces,
        "M_cap_Y_equals_meet": (m_faces & y_faces) == meet,
        "faces_delta_minus_M": len(d_faces - m_faces),
        "group_order": len(group["elements"]),
    }

    if defect:
        entry["impurity_at_defect"] = manifold_failure(
            d_faces, min(defect, key=lambda f: (f.bit_count(), f)))
        entry["control_at_top_facet"] = manifold_failure(
            d_faces, max(facets, key=lambda f: (f.bit_count(), -f)))
        orbs = orbits(group["elements"], defect)
        entry["defect_orbits"] = [
            {"size": orb[0].bit_count(), "length": len(orb),
             "stabiliser": len(group["elements"]) // len(orb),
             "profile": profile(orb[0], adj, n),
             "perp": profile(orb[0], adj, n)[-1],
             "representative": LK.bits(orb[0]),
             "profile_constant_on_orbit": len({tuple(profile(f, adj, n))
                                               for f in orb}) == 1,
             "orbit_times_stabiliser": len(orb) * (len(group["elements"]) // len(orb))
             == len(group["elements"])}
            for orb in orbs]
        entry["defect_orbit_count"] = len(orbs)
        entry["one_orbit_per_size"] = len(orbs) == len({f.bit_count() for f in defect})
        entry["profile_classes"] = {}
        for k in sorted({f.bit_count() for f in defect}):
            table = {}
            for face in delta[k - 1]:
                key = " ".join(str(x) for x in profile(face, adj, n))
                table[key] = table.get(key, 0) + 1
            entry["profile_classes"][str(k)] = {
                "caps": len(delta[k - 1]), "distinct": len(table), "table": table}
        entry["betti_f2_Y"] = LK.betti_f2(Y)
        entry["betti_f2_meet"] = LK.betti_f2(generated(meet))
        if name in EXACT:
            entry["homology_Y"] = LK.homology(Y, what="Y " + name)
            entry["homology_meet"] = LK.homology(generated(meet), what="meet " + name)
        if name == "W(3,3)":
            lines = nonisotropic_lines()
            entry["defect_is_exactly_the_nonisotropic_lines"] = lines == set(defect)
            entry["nonisotropic_lines"] = len(lines)
        if name == "doily":
            perps = collinear_masks(min(defect, key=lambda f: (f.bit_count(), f)), adj, n)
            rep_mask = min(defect, key=lambda f: (f.bit_count(), f))
            triads = doily_triads()
            entry["defect_caps_are_exactly_the_triads"] = set(defect) == set(triads)
            entry["perp_is_the_complementary_triad"] = perps[-1] == triads.get(rep_mask)
    return entry


def mayer_vietoris(betti_meet, betti_y, betti_m, betti_delta):
    """Check ``beta_k(Delta) = beta_{k-1}(meet) - beta_{k-1}(M) - beta_{k-1}(Y)``.

    Mayer--Vietoris runs

        A = H_k(M)+H_k(Y) -> B = H_k(Delta) -> C = H_{k-1}(meet) ->
        D = H_{k-1}(M)+H_{k-1}(Y) -> E = H_{k-1}(Delta).

    Exactness at ``B`` gives ``beta_k(Delta) = rank im(A->B) + rank(B->C)``, and
    exactness at ``C`` and ``D`` give ``rank(B->C) = beta_{k-1}(meet) -
    rank(D->E)``.  So the identity needs **both** ``H_{k-1}(Delta) = 0`` (which
    makes ``D -> E`` zero and hence ``C -> D`` surjective) **and**
    ``H_k(M) = H_k(Y) = 0`` (which makes ``A -> B`` zero).  Rows where either
    hypothesis fails are reported as not applicable rather than dropped, so an
    uncovered degree stays visible.
    """
    width = max(len(betti_meet), len(betti_y), len(betti_m), len(betti_delta)) + 1
    pad = lambda rows: rows + [0] * (width - len(rows))  # noqa: E731
    meet, y, m, d = pad(betti_meet), pad(betti_y), pad(betti_m), pad(betti_delta)
    table = []
    for k in range(1, width):
        if d[k - 1] != 0:
            table.append([k, None, d[k], "H_{k-1}(Delta) nonzero"])
            continue
        if m[k] or y[k]:
            table.append([k, None, d[k], "H_k(M) or H_k(Y) nonzero"])
            continue
        predicted = meet[k - 1] - m[k - 1] - y[k - 1]
        table.append([k, predicted, d[k], predicted == d[k]])
    return table


def main():
    report = {"round": 112, "boards": []}
    for name in BOARDS:
        entry = analyse(name)
        if name in PUBLISHED:
            bm, bd = PUBLISHED[name]
            entry["betti_M_published"] = bm
            entry["betti_delta_published"] = bd
            entry["mayer_vietoris"] = mayer_vietoris(
                entry["betti_f2_meet"], entry["betti_f2_Y"], bm, bd)
        report["boards"].append(entry)
        print(json.dumps({k: v for k, v in entry.items()
                          if k not in ("profile_classes", "mayer_vietoris",
                                       "homology_Y", "homology_meet")}, ensure_ascii=False),
              flush=True)

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    path = os.path.join(HERE, "output", "defect-spectrum.json")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(report, handle, indent=1, ensure_ascii=False, sort_keys=True)
        handle.write("\n")
    return report


if __name__ == "__main__":
    main()

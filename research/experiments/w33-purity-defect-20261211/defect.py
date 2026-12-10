"""Round 80: the purity defect, and the degree where the extra homology stands.

The cap complex `Delta` of a board contains the maximum-cap complex `M`.  Rounds
62-79 reported the homology of both, board by board, as separate computations,
and K1899's Theorem B related them only *below* the trapping degree: for a
single-size trapping board with trapping size `tau`,

    H_i(Delta) = H_i(M)   (i <= tau-3),   H_{tau-2}(Delta) a quotient of H_{tau-2}(M).

That leaves the degree that actually carries the surprise.  On the three
single-size boards the numbers 10 (doily), 26 (GQ(2,4)) and 89 (W(3,3)) all sit
one degree *above* Theorem B's range, and both K1899 and K1900 record as an open
point that there is no general rule for which degree the extra homology stands
in.  This module supplies the rule, and it is not a new computation: it is the
same long exact sequence, read one step further.

Two facts about the face lists, checked here on every board rather than assumed:

  * M is a subcomplex of Delta (`face_difference` raises if any face of M is
    missing from Delta), and
  * on the single-size boards Delta and M share *every* face except in one
    dimension `k = tau-1`; there the difference is exactly the set of maximal
    caps that are not maximum (`defect_cells`).

So the quotient complex C_*(Delta, M) is Z^n sitting in degree k with **zero**
differentials -- the differential would land in C_{k-1}(Delta, M) = 0.  Zero
differentials are what makes the relative group free, and the long exact
sequence of the pair then reads

    H_k(M) -> H_k(Delta) -> Z^n -> H_{k-1}(M) -> H_{k-1}(Delta) -> 0.

Three consequences, each of which the corpus had only as a number:

  (i)  H_k(Delta)/im H_k(M) embeds in Z^n, hence is **free**: the defect degree
       can carry no torsion, on any board, whatever the geometry.
  (ii) With H_k(M) = 0, rank H_k(Delta) = n - b_{k-1}(M) + b_{k-1}(Delta).
       This is the missing rule.  89 = 90 - 1, 26 = 216 - 190, 10 = 20 - 10.
  (iii) H_{k-1}(Delta) = coker(Z^n -> H_{k-1}(M)), which is Theorem B's
       "quotient" *identified*, and when that quotient has rank 0 the boundary
       spheres of the n defect caps **generate** H_{k-1}(M).

Nothing above needs the geometry beyond the face lists, so the module separates
the two: the face-list facts are computed, the exact sequence is proved, and the
Betti numbers come from round 78's Smith normal form.  Where the corpus's own
numbers are used they are recomputed here, not quoted.

The hypothesis is not free.  `H(3,4)` traps caps in four sizes (4, 5, 6, 7), so
its defect is spread over four degrees and (ii) does not apply -- and the
`two_degree_defect` control is a four-vertex complex on which the naive formula
returns 1 while the truth is 0.  Both are in the artifact: a formula whose
hypothesis has never been seen to fail is not being tested.
"""

import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R65 = os.path.join(EXP, "cap-complex-morse-20261210")
R78 = os.path.join(EXP, "w33-cp3-homotopy-20261211")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M65 = _load("morse65_for80", os.path.join(R65, "morse.py"))
CP3 = _load("cp3_for80", os.path.join(R78, "cp3.py"))
_R77 = _load("exact77_for80", os.path.join(EXP, "w33-link-spheres-20261211", "exact.py"))

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")


def fail(message, *args):
    """Gates raise.  `assert` vanishes under `python -O`, so a gate is not one."""
    raise RuntimeError("%s: %r" % (message, args))


# ------------------------------------------------------------------- faces

def popcount(mask):
    return bin(mask).count("1")


def subfaces(mask, size):
    """The `size`-bit submasks of `mask`, in ascending vertex order."""
    bits = [1 << i for i in range(mask.bit_length()) if mask >> i & 1]
    out = []
    for combo in itertools.combinations(bits, size):
        v = 0
        for b in combo:
            v |= b
        out.append(v)
    return out


def face_difference(levels, m_levels):
    """Per-dimension (added, removed) counts, with M <= Delta as a gate.

    `removed != 0` means the round-65 builder no longer produces a subcomplex
    relation, in which case every statement below is about the wrong pair.
    """
    depth = max(len(levels), len(m_levels))
    profile = []
    for d in range(depth):
        a = set(levels[d]) if d < len(levels) else set()
        b = set(m_levels[d]) if d < len(m_levels) else set()
        added, removed = len(a - b), len(b - a)
        if removed:
            fail("M is not a subcomplex of Delta", d, removed)
        profile.append({"dim": d, "added": added, "removed": removed})
    if not levels:
        fail("empty complex")
    if [len(level) for level in levels] != [len(set(level)) for level in levels]:
        fail("a level has a repeated face")
    return profile


def singular_degree(profile):
    """(k, n) when Delta and M differ in exactly one dimension, else None."""
    hit = [(row["dim"], row["added"]) for row in profile if row["added"]]
    if len(hit) != 1:
        return None
    return hit[0]


def defect_cells(levels, m_levels):
    """The cells of Delta outside M, as a sorted list; empty if M = Delta."""
    out = []
    for d in range(max(len(levels), len(m_levels))):
        a = set(levels[d]) if d < len(levels) else set()
        b = set(m_levels[d]) if d < len(m_levels) else set()
        out.extend(sorted(a - b))
    return out


def boundary(mask):
    """Standard simplicial boundary: [(sign, (k)-subface mask), ...].

    Signs follow the ordered-vertex convention, which is what round 65's
    matrices use; only the *support* is used below, but returning the signs
    keeps this usable as an actual differential.
    """
    size = popcount(mask)
    if size < 1:
        fail("boundary of a vertex requested")
    out = []
    for i, sub in enumerate(subfaces(mask, size - 1)):
        out.append(((-1) ** i, sub))
    return out


def relative_differential_is_zero(levels, m_levels, k, cells):
    """Check the quotient differential D_k: Z^n -> C_{k-1}(Delta,M) is zero.

    C_{k-1}(Delta, M) = 0 by concentration, so this must hold; asking the
    boundary columns directly is what proves the ``Z^n with zero
    differentials'' claim about *this* pair rather than about the definition.
    Returns the number of boundary terms checked.
    """
    if k - 1 >= 0 and k - 1 < len(levels) and k - 1 < len(m_levels):
        inside = set(m_levels[k - 1])
        outside = set(levels[k - 1]) - inside
        if outside:
            fail("dimension k-1 is not shared, so this is not a single-defect pair",
                 k - 1, len(outside))
    else:
        fail("k-1 is outside the complex", k)
    checked = 0
    for cell in cells:
        if popcount(cell) != k + 1:
            fail("defect cell has the wrong dimension", cell, popcount(cell), k)
        for _sign, sub in boundary(cell):
            if sub not in inside:
                fail("a defect cell has a boundary face outside M", cell, sub)
            checked += 1
    return checked


def maximal_faces(levels):
    """Facet census of a complex: {size: count} over faces with no coface.

    A face is a facet iff no (d+1)-face contains it, so counting containments is
    enough; this is the census the round calls the *maximal cap spectrum*.
    """
    has_coface = {}
    for d in range(len(levels) - 1):
        upper = levels[d + 1]
        touched = set()
        for g in upper:
            for sub in subfaces(g, d + 1):
                touched.add(sub)
        has_coface[d] = touched
    census = {}
    for d, level in enumerate(levels):
        touched = has_coface.get(d, set())
        for f in level:
            if f not in touched:
                size = popcount(f)
                census[size] = census.get(size, 0) + 1
    return dict(sorted(census.items()))


def defect_cells_are_maximal(levels, cells):
    """Every defect cell is a facet of Delta: a gate on the geometric reading."""
    top = {}
    for d in range(len(levels) - 1):
        for g in levels[d + 1]:
            for sub in subfaces(g, d + 1):
                top[sub] = d + 1
    for cell in cells:
        if cell in top:
            fail("a defect cell is a proper face of a higher face", cell, top[cell])


def defect_boundary_columns(levels, m_levels, k, cells):
    """The signed boundary of each defect cell, as columns over M's (k-1)-faces.

    Rows are indexed by `m_levels[k-1]`, so this is a genuine integer matrix
    Z^n -> C_{k-1}(M) once transposed, and it is the matrix whose kernel and
    cokernel the exact sequence names.
    """
    index = {face: i for i, face in enumerate(m_levels[k - 1])}
    rows = len(index)
    columns = []
    for cell in cells:
        column = [0] * rows
        for sign, sub in boundary(cell):
            if sub not in index:
                fail("defect boundary leaves M", cell, sub)
            column[index[sub]] += sign
        columns.append(column)
    return columns


def columns_are_cycles(m_levels, k, columns):
    """Gate: each column really is a cycle of M, so its class in H_{k-1}(M) exists.

    This also pins the orientation convention: a sign error in `boundary` can
    leave the support right while the column stops being closed.
    """
    if k - 1 == 0:
        return True
    index = {face: i for i, face in enumerate(m_levels[k - 2])}
    for j, column in enumerate(columns):
        acc = [0] * len(index)
        for row, value in enumerate(column):
            if not value:
                continue
            face = m_levels[k - 1][row]
            for sign, sub in boundary(face):
                if sub not in index:
                    fail("M is not closed under faces", face, sub)
                acc[index[sub]] += sign * value
        if any(acc):
            fail("a defect boundary column is not a cycle", j, sum(abs(v) for v in acc))
    return True


GENERATION_LIMIT = 60_000  # matrix entries; above this the exact rank is skipped


def generation_rank(m_levels, k, columns):
    """rank of im(Z^n -> H_{k-1}(M)): the 'generate' clause, checked as a rank.

    rank(im) = rank[d_{k}(M) | columns] - rank[d_{k}(M)], which needs no cycle
    basis: appending the columns to the boundary matrix and comparing ranks is
    exactly the rank of the image in the quotient.  Returns None, with a reason,
    when the exact elimination would be too large.
    """
    lower = m_levels[k - 1]
    index = {face: i for i, face in enumerate(lower)}
    base_columns = []
    for face in m_levels[k]:
        column = [0] * len(index)
        for sign, sub in boundary(face):
            index_of = index.get(sub)
            if index_of is None:
                fail("M is not closed under faces", face, sub)
            column[index_of] += sign
        base_columns.append(column)
    rows = len(lower)
    entries = rows * (len(base_columns) + len(columns))
    if entries > GENERATION_LIMIT:
        return {"attempted": False,
                "reason": "exact elimination over %d x %d entries is out of budget"
                          % (rows, len(base_columns) + len(columns)),
                "rows": rows, "base_columns": len(base_columns)}

    def transpose(cols):
        return [[cols[j][i] for j in range(len(cols))] for i in range(rows)]

    base = transpose(base_columns)
    together = transpose(base_columns + columns)
    rank_base = _R77.rank(base)
    rank_together = _R77.rank(together)
    return {"attempted": True,
            "rank_base": rank_base,
            "rank_together": rank_together,
            "image_rank": rank_together - rank_base,
            "rows": rows,
            "base_columns": len(base_columns),
            "defect_columns": len(columns)}


def point_incidence(levels, m_levels):
    """How the defect cells meet the vertices: a structural fingerprint.

    Cheap, exact, and the data a later round needs to say what the defect *is*
    geometrically; it is recorded, not interpreted here.
    """
    cells = defect_cells(levels, m_levels)
    if not cells:
        return {"cells": 0, "per_point": {}, "pairwise": {}}
    per_point = {}
    for cell in cells:
        for v in range(cell.bit_length()):
            if cell >> v & 1:
                per_point[v + 1] = per_point.get(v + 1, 0) + 1
    # Pairwise intersections are quadratic; on H(3,4) the defect has 30,240
    # cells and the comparison would be 4.6e8 pairs.  Recorded only when cheap.
    pairwise = {}
    if len(cells) <= 400:
        for a, b in itertools.combinations(cells, 2):
            shared = popcount(a & b)
            pairwise[shared] = pairwise.get(shared, 0) + 1
    return {"cells": len(cells),
            "per_point": dict(sorted(per_point.items())),
            "pairwise": dict(sorted(pairwise.items())),
            "pairwise_omitted": len(cells) > 400}


# ---------------------------------------------------------------- homology

def exact_homology_of_masks(facets):
    """Exact integral homology of a complex given by its facets (masks).

    Uses round 78's raw simplicial path -- the empty matching -- so this is the
    same code as the boards' Smith normal form with no Morse machinery in the
    way, and it gates that the empty matching leaves every face critical.
    """
    levels = CP3.masks_from_facets(facets)
    return CP3.simplicial_homology(levels)


def betti(hom):
    return [row[1] for row in hom]


def torsion(hom):
    return [[row[0], list(row[2])] for row in hom if row[2]]


def pad(values, length):
    """Pad a Betti vector with zeros: M is often lower-dimensional than Delta."""
    out = list(values)
    while len(out) < length:
        out.append(0)
    return out


# ------------------------------------------------------- the exact sequence

def predicted_rank(n, k, beta_m, beta_delta):
    """rank H_k(Delta) = n - b_{k-1}(M) + b_{k-1}(Delta), for H_k(M) = 0.

    Ranks are lists indexed by degree.  The precondition is checked: with
    H_k(M) != 0 the map H_k(M) -> H_k(Delta) is not assumed onto, and the
    formula would need its rank added by hand.
    """
    if len(beta_m) <= k:
        fail("beta_m does not reach degree k", k, len(beta_m))
    if beta_m[k]:
        fail("H_k(M) is nonzero, so the specialized rank formula does not apply",
             k, beta_m[k])
    if len(beta_delta) <= k - 1 or len(beta_m) <= k - 1:
        fail("beta vectors do not reach degree k-1", k)
    return n - beta_m[k - 1] + beta_delta[k - 1]


def degrees_agree(profile, beta_m, beta_delta):
    """Theorem B read upwards as well: the pair changes nothing outside k-1, k."""
    k, _n = singular_degree(profile)
    bad = []
    for j in range(max(len(beta_m), len(beta_delta))):
        if j in (k - 1, k):
            continue
        m = beta_m[j] if j < len(beta_m) else 0
        d = beta_delta[j] if j < len(beta_delta) else 0
        if m != d:
            bad.append((j, m, d))
    if bad:
        fail("degrees away from the defect differ", bad)
    return True


def analyse_board(name):
    """Everything the round asserts about one board, gated."""
    delta_levels, m_levels = M65.board_complexes(name)
    profile = face_difference(delta_levels, m_levels)
    census_delta = maximal_faces(delta_levels)
    census_m = maximal_faces(m_levels)
    singular = singular_degree(profile)
    out = {
        "board": name,
        "f_delta": [len(level) for level in delta_levels],
        "f_m": [len(level) for level in m_levels],
        "profile": profile,
        "singular": list(singular) if singular else None,
        "maximal_delta": {str(s): c for s, c in census_delta.items()},
        "maximal_m": {str(s): c for s, c in census_m.items()},
        "defect_incidence": point_incidence(delta_levels, m_levels),
    }
    if not singular:
        out["applied"] = False
        out["reason"] = "the defect is spread over several degrees, so the single-cell reading fails"
        return out

    k, n = singular
    cells = defect_cells(delta_levels, m_levels)
    if len(cells) != n:
        fail("defect count disagrees with the profile", name, len(cells), n)
    defect_cells_are_maximal(delta_levels, cells)
    checked = relative_differential_is_zero(delta_levels, m_levels, k, cells)

    # The boundary matrix of the defect, and the generation clause of (iii).
    columns = defect_boundary_columns(delta_levels, m_levels, k, cells)
    columns_are_cycles(m_levels, k, columns)
    generation = generation_rank(m_levels, k, columns)

    # The exact sequence is proved, so the numbers below come from the boards'
    # own Smith normal form, recomputed here rather than quoted.
    delta = CP3.analyse(name, "delta")
    m_side = CP3.analyse(name, "M")
    beta_delta = delta["betti"]
    beta_m = m_side["betti"]
    degrees_agree(profile, beta_m, beta_delta)
    predicted = predicted_rank(n, k, beta_m, beta_delta)

    out.update({
        "applied": True,
        "k": k,
        "n": n,
        "tau": k + 1,
        "boundary_terms_checked": checked,
        "betti_delta": beta_delta,
        "betti_m": beta_m,
        "predicted_rank": predicted,
        "observed_rank": beta_delta[k],
        "agrees": predicted == beta_delta[k],
        "defect_image_rank": beta_m[k - 1] - beta_delta[k - 1],
        "generation": generation,
        "torsion_delta": delta["torsion"],
        "torsion_m": m_side["torsion"],
        "crit_delta": delta["critical"],
        "crit_m": m_side["critical"],
        "digest_delta": delta["digest"],
        "digest_m": m_side["digest"],
    })
    if predicted != beta_delta[k]:
        fail("the exact sequence and the Smith normal form disagree", name,
             predicted, beta_delta[k])
    # (1) is a conditional statement: torsion in the defect degree can only come
    # from H_k(M), so the clause is applied only where H_k(M) = 0 as a group.
    inherited = [t for t in m_side["torsion"] if t[0] == k]
    out["torsion_inherited_from_k"] = inherited
    if delta["torsion"] and not inherited and beta_m[k] == 0:
        fail("torsion stands in the defect degree although H_k(M) = 0",
             name, delta["torsion"])
    # The defect boundaries span a subgroup of H_{k-1}(M) of rank
    # b_{k-1}(M) - b_{k-1}(Delta); where the exact rank was affordable, check it.
    if generation.get("attempted"):
        want = beta_m[k - 1] - beta_delta[k - 1]
        if generation["image_rank"] != want:
            fail("the defect boundary rank disagrees with the Betti numbers",
                 name, generation["image_rank"], want)
    out["cokernel_is_zero"] = beta_delta[k - 1] == 0
    return out

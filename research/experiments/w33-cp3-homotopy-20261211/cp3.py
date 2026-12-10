"""Round 78: exact integral homology of the cap complexes, and the homotopy type of M(W(3,3)).

Two things are new relative to round 66 and round 77.

  * Round 66 compressed the cap complexes to small CW models and read the
    integral *ranks* off them (exact elimination over Q) plus Betti numbers
    modulo five primes.  That leaves the hole it was built to close: a rank
    over Q cannot separate a free summand from a torsion summand of order
    coprime to every prime tested.  Here the *invariant factors* of the
    compressed differential are computed, so the groups themselves are read.
  * Round 77 did exactly that, but only for the links of M(W(3,3)).  The board
    itself was never diagonalised.  It is small enough: 39,964 faces compress
    to 1,132 critical cells, and the largest differential block is 396 x 205.

The point of the second part is not the number.  H_*(M;Z) = H_*(CP^3;Z) is
only interesting because a degree-one map M -> CP^3 already exists (K2067:
the classifying map of the primitive generator w has degree <w^3,[M]> = -1).
A map of degree d has a transfer f^! with f_* f^! = d, so |deg| = 1 -- and only
|deg| = 1, not deg != 0 -- makes f_* a *split surjection* in every degree (the
degree-2 map of S^1 is the counterexample for d = 2).  If in addition the source
homology is free of the same rank as the target, Z^r/ker = Z^r forces ker = 0, so
f_* is an isomorphism; and M and CP^3 are simply connected, so by Whitehead it
is a homotopy equivalence.  Freeness of the source is used here, not just
abstract isomorphism: Z + Z/2 is not isomorphic to Z.

The exact computation is what upgrades "split surjection" to "isomorphism", and
nothing weaker would do: the mod-p Betti numbers of M have agreed with CP^3's
since round 66, and they cannot see an odd torsion summand.
"""

import hashlib
import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R66 = os.path.join(EXP, "cap-complex-morse-compression-20261210")
R77 = os.path.join(EXP, "w33-link-spheres-20261211")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


X = _load("compression66_for78", os.path.join(R66, "compression.py"))
E = _load("exact77_for78", os.path.join(R77, "exact.py"))
M65 = X.M65

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")

# H_*(CP^3;Z), the target of the comparison.  Free in degrees 0, 2, 4, 6.
CP3_HOMOLOGY = [(0, 1, []), (1, 0, []), (2, 1, []), (3, 0, []),
                (4, 1, []), (5, 0, []), (6, 1, [])]


def fail(message, *args):
    """Gates raise.  `assert` vanishes under `python -O`, so a gate is not one."""
    raise RuntimeError("%s: %r" % (message, args))


def sparse_columns(boundary, crit):
    """Critical-cell differentials as columns indexed by critical cells."""
    idx = [{b: i for i, b in enumerate(crit[p])} for p in range(len(crit))]
    columns = {}
    for p in range(1, len(crit)):
        columns[p] = [{idx[p - 1][b]: v for b, v in boundary[p][x].items()}
                      for x in crit[p]]
    return columns


def exact_model(counts, boundary):
    """(homology rows, integral ranks, invariant factors) from the diagonal.

    ``H_p = Z^{c_p - r_p - r_{p+1}} + torsion(D_{p+1})``, because
    ``H_p = ker D_p / im D_{p+1}`` and the torsion of that quotient is the
    torsion of ``coker D_{p+1}``.  One Smith normal form per differential.  The
    factors are returned rather than only their count, so the artifact records
    the diagonal that "no torsion" was read from.
    """
    ranks = [0] * (len(counts) + 1)
    tors = [[] for _ in range(len(counts) + 1)]
    factors = {}
    for p in range(1, len(counts)):
        d = boundary[p]
        invs = E.invariant_factors(E._full(d, counts, p)) if d else []
        factors[p] = invs
        ranks[p] = len(invs)
        tors[p - 1] = sorted(v for v in invs if v > 1)
    hom = [(p, counts[p] - ranks[p] - ranks[p + 1], tors[p]) for p in range(len(counts))]
    return hom, ranks, factors


def nonzero(hom):
    return [row for row in hom if row[1] or row[2]]


def mod2_betti(counts, boundary, crit):
    columns = sparse_columns(boundary, crit)
    ranks = [0] + [X.rank_mod_two(columns[d]) for d in range(1, len(crit))] + [0]
    return [counts[p] - ranks[p] - ranks[p + 1] for p in range(len(counts))]


def masks_from_facets(facets):
    """Faces by dimension as bitmasks, the representation round 66's code uses."""
    by_dim = {}
    for f in facets:
        bits = [1 << int(v) for v in sorted(f)]
        for k in range(1, len(bits) + 1):
            for combo in itertools.combinations(bits, k):
                mask = 0
                for b in combo:
                    mask |= b
                by_dim.setdefault(k - 1, set()).add(mask)
    if not by_dim:
        return []
    return [sorted(by_dim.get(d, ())) for d in range(max(by_dim) + 1)]


def simplicial_homology(levels):
    """Exact homology of the *uncompressed* complex: the empty matching.

    With no pairs the Morse recurrence degenerates to the simplicial boundary,
    which is what makes this a control of the SNF and of the assembly with no
    matching machinery in the way.
    """
    boundary, crit = X.boundary_matrices(levels, {})
    counts = [len(c) for c in crit]
    if counts != [len(level) for level in levels]:
        fail("empty matching did not leave every face critical", counts)
    return exact_model(counts, boundary)[0]


def model_digest(boundary, crit):
    """A digest of the compressed differential, so the artifact pins the model."""
    h = hashlib.sha256()
    for p in range(len(boundary)):
        for x in crit[p]:
            terms = boundary[p].get(x, {})
            h.update(("%d:%x|" % (p, x)).encode())
            for b in sorted(terms):
                h.update(("%x:%d," % (b, terms[b])).encode())
            h.update(b"\n")
    return h.hexdigest()


def check_faces(name, side, levels):
    """The face gates, restated with `raise` so they survive ``python -O``.

    ``morse.py`` gates the f-vector, the exhaustiveness of the maximum-cap
    enumeration and the Euler identity with ``assert``, which vanishes under
    ``-O``.  If the enumeration ever returned a different complex, the artifact
    would be a correct computation about the wrong object, so the two face
    gates that identify the complex are repeated here.
    """
    want = M65.EXPECTED_F[name] if side == "delta" else M65.EXPECTED_M_F[name]
    got = [len(level) for level in levels]
    if got != list(want):
        fail("f-vector is not the recorded one", (name, side), got, list(want))
    if any(len(level) != len(set(level)) for level in levels):
        fail("a level has a repeated face", (name, side))
    facets = levels[len(levels) - 1]
    # one level per dimension, so a 7-level complex has 7-vertex facets
    sizes = {bin(mask).count("1") for mask in facets}
    if sizes != {len(levels)}:
        fail("facets are not (dim+1)-vertex simplices", (name, side), sizes)
    if side == "M":
        recorded = M65.C.EXPECTED_MAXCAPS[name]
        if len(facets) != recorded:
            fail("maximum-cap census is not the recorded one", name,
                 len(facets), recorded)


def analyse(name, side, augment_budget=None, rng_seed=7, gate_critical=True):
    """Compress one complex, diagonalise it, and apply every gate."""
    delta_levels, m_levels = M65.board_complexes(name)
    levels = delta_levels if side == "delta" else m_levels
    check_faces(name, side, levels)
    betti = (M65.EXPECTED_BETTI if side == "delta" else M65.EXPECTED_M_BETTI)[name]
    if augment_budget is None:
        augment_budget = M65.budget_for(sum(len(level) for level in levels))["augment"]

    report, low = M65.certificate(levels, betti, augment_budget=augment_budget,
                                  rng_seed=rng_seed)
    if gate_critical:
        want = X.EXPECTED_CRITICAL[(name, side)]
        if report["critical"] != want:
            fail("critical vector is not round 66's", (name, side),
                 report["critical"], want)

    boundary, crit = X.boundary_matrices(levels, low)
    counts = [len(c) for c in crit]
    if counts != report["critical"]:
        fail("critical counts disagree with the certificate report", counts,
             report["critical"])
    d2 = X.check_d_squared_zero(boundary, crit)
    if d2 != 0:
        fail("compressed differential does not square to zero", (name, side))

    hom, ranks, factors = exact_model(counts, boundary)
    betti_snf = [row[1] for row in hom]
    if betti_snf != list(betti):
        fail("SNF ranks disagree with round 66's integral Betti vector",
             (name, side), betti_snf, betti)

    chi_faces = sum((-1) ** i * len(level) for i, level in enumerate(levels))
    chi_betti = sum((-1) ** i * betti_snf[i] for i in range(len(betti_snf)))
    if chi_faces != chi_betti:
        fail("Euler characteristics disagree", (name, side), chi_faces, chi_betti)

    betti_f2 = mod2_betti(counts, boundary, crit)
    want_f2 = X.EXPECTED_BETTI_F2[(name, side)]
    if betti_f2 != list(want_f2):
        fail("mod 2 Betti numbers disagree with round 62's", (name, side),
             betti_f2, want_f2)

    return {
        "board": name,
        "side": side,
        "f_vector": report["f_vector"],
        "faces": sum(report["f_vector"]),
        "pairs": report["pairs"],
        "critical": counts,
        "ranks": ranks[:len(counts)],
        "invariant_factors": {str(p): list(factors[p]) for p in sorted(factors)},
        "d2_residual": d2,
        "betti": betti_snf,
        "torsion": [[p, list(factors)] for p, _b, factors in hom if factors],
        "euler_faces": chi_faces,
        "euler_betti": chi_betti,
        "betti_mod2": betti_f2,
        "homology": [[p, b, list(t)] for p, b, t in hom],
        "digest": model_digest(boundary, crit),
        "augment_budget": augment_budget,
        "rng_seed": rng_seed,
    }

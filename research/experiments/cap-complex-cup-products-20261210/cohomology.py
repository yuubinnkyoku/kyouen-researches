"""Round 67: the cohomology ring of the cap complex.

Rounds 62-66 computed homology and, where the matching was perfect, a homotopy
type.  Every "is this complex a wedge of spheres?" answer so far rested on cell
counts.  Cell counts cannot see attaching maps: a wedge of 26 four-spheres and
a complex with the same Betti numbers but a non-trivial attaching map are
indistinguishable to a Betti vector, and round 65 already recorded the standard
warning (a 4-cell attached to S^2 by the Hopf map has Betti (1,0,1,0,1) and is
not a wedge).

There is one cheap invariant that does see it: the *ring* structure.

    In a wedge of spheres, every cup product of two positive-degree classes
    vanishes.

Reason: for X = v_i S^{d_i} the ring is a product, so a = sum_i pi_i^*(a_i) and
b = sum_i pi_i^*(b_i) with pi_i the collapse onto the i-th summand; hence
a u b = sum_i pi_i^*(a_i u b_i), and a_i u b_i lies in H^{|a_i|+|b_i|}(S^{d_i}),
which vanishes unless |a_i| + |b_i| = d_i.  A positive-degree class on S^{d_i} has
degree d_i, so both have degree d_i and 2 d_i > d_i.  So

    some cup product != 0   =>   X is not homotopy equivalent to a wedge of spheres,

which is a *decisive* negative test.  The converse is false -- vanishing products
are only consistent with a wedge -- and this round says so everywhere it reports
a zero.

What is computed: for every pair of degrees (p, q) with p <= q, both Betti
numbers positive and `beta_{p+q} > 0`, the product matrix H^p x H^q -> H^{p+q}
over F_2, on the full simplicial complex (no compression: cup products are not natural under a
homotopy equivalence without carrying a chain-level comparison, and the linear
algebra turned out to be cheap enough to avoid that).

The product is the Alexander-Whitney cochain product

    (a u b)(v_0 ... v_n) = a(v_0 ... v_p) * b(v_p ... v_n),      n = p + q,

which satisfies the Leibniz rule exactly over F_2, hence descends to cohomology
and is independent of the chosen cocycle representatives.  `test_cohomology`
checks the Leibniz rule directly, and validates the whole pipeline on spaces
whose rings are known: the torus and RP^2 (non-zero products) and a wedge of
two circles (products forced to vanish).
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROUND66 = os.path.join(EXP, "cap-complex-morse-compression-20261210")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


X66 = _load("compression66_for67", os.path.join(ROUND66, "compression.py"))
BOARD_ORDER = X66.BOARD_ORDER

# Round 62's Betti numbers (K1900), as a gate on the linear algebra below.
EXPECTED_BETTI = X66.EXPECTED_BETTI_F2


# ---------------------------------------------------------------- cochain algebra

class Complex:
    """A finite simplicial complex with its F_2 cochain complex.

    Levels hold faces as vertex bitmasks, sorted, indexed by dimension; the
    empty face is not a face.  Cochains are bitmasks over the faces of one
    dimension: bit i of a p-cochain is its value on ``levels[p][i]``.
    """

    def __init__(self, levels, name="complex"):
        self.name = name
        self.levels = [sorted(level) for level in levels]
        self.index = [{m: i for i, m in enumerate(level)} for level in self.levels]
        self.face_set = [set(level) for level in self.levels]
        self.universe = 0
        for v in self.levels[0]:
            self.universe |= v
        self._delta = {}
        self._echelon = {}
        self._kernel = {}

    # -- face algebra ------------------------------------------------------
    def cofaces(self, mask, d):
        """The d-faces containing ``mask``, as a bitmask over ``levels[d]``."""
        out = 0
        free = self.universe & ~mask
        target = self.face_set[d]
        idx = self.index[d]
        while free:
            bit = free & -free
            free ^= bit
            cand = mask | bit
            if cand in target:
                out |= 1 << idx[cand]
        return out

    def coboundary_columns(self, p):
        """delta_p as a list of columns: column i is a bitmask over (p+1)-faces.

        In the top degree delta is zero, which is represented by empty columns
        rather than by refusing: the top-degree kernel is then everything, as
        it should be.
        """
        if p not in self._delta:
            if p + 1 >= len(self.levels):
                self._delta[p] = [0] * len(self.levels[p])
            else:
                self._delta[p] = [self.cofaces(m, p + 1) for m in self.levels[p]]
        return self._delta[p]

    # -- linear algebra over F_2 -------------------------------------------
    def echelon(self, p):
        """Reduced row-echelon basis of the column space of delta_p.

        Keys are pivot rows (the highest set bit of the pivot vector), so the
        same rule has to be used when reducing.  Nothing else in this module
        builds an echelon form.
        """
        if p not in self._echelon:
            pivots = {}
            for v in self.coboundary_columns(p):
                while v:
                    r = v.bit_length() - 1
                    if r in pivots:
                        v ^= pivots[r]
                    else:
                        pivots[r] = v
                        break
            self._echelon[p] = pivots
        return self._echelon[p]

    def delta(self, p, v):
        """delta_p applied to a p-cochain ``v``, as a (p+1)-cochain."""
        cols = self.coboundary_columns(p)
        out = 0
        x = v
        while x:
            bit = x & -x
            x ^= bit
            out ^= cols[bit.bit_length() - 1]
        return out

    def rank(self, p):
        if p < 0 or p + 1 >= len(self.levels):
            return 0
        return len(self.echelon(p))

    def reduce(self, v, p):
        """Reduce ``v`` modulo the column space of delta_p (never inserts)."""
        pivots = self.echelon(p)
        while v:
            r = v.bit_length() - 1
            if r in pivots:
                v ^= pivots[r]
            else:
                break
        return v

    def kernel(self, p):
        """A basis of ker delta_p, as bitmasks over p-faces.

        Columns are eliminated with the combination that produced them, so a
        column that reduces to zero hands back the dependency.
        """
        if p not in self._kernel:
            pivots = {}
            out = []
            for j, v in enumerate(self.coboundary_columns(p)):
                comb = 1 << j
                while v:
                    r = v.bit_length() - 1
                    if r in pivots:
                        pv, pc = pivots[r]
                        v ^= pv
                        comb ^= pc
                    else:
                        pivots[r] = (v, comb)
                        comb = 0
                        break
                if comb:
                    out.append(comb)
            self._kernel[p] = out
        return self._kernel[p]

    def betti(self):
        """beta_p = dim ker delta_p - rank delta_{p-1}."""
        out = []
        for p in range(len(self.levels)):
            dim_ker = len(self.levels[p]) - self.rank(p) if p + 1 < len(self.levels) \
                else len(self.levels[p])
            out.append(dim_ker - self.rank(p - 1))
        return out

    # -- cohomology classes ------------------------------------------------
    def cohomology_basis(self, p):
        """Cocycle representatives of a basis of H^p, as a complement basis.

        Start from the echelon basis of the coboundaries and insert cocycles
        into it, keeping only those that raise the rank.  Reducing each cocycle
        modulo coboundaries alone is *not* enough: a combination of kernel
        vectors can be a coboundary even when no single one is, so the reduced
        vectors can come out dependent.  That was a real bug here, and it
        showed up as an assertion failure on the torus.
        """
        pivots = dict(self.echelon(p - 1))
        reps = []
        for c in self.kernel(p):
            v = c
            while v:
                r = v.bit_length() - 1
                if r in pivots:
                    v ^= pivots[r]
                else:
                    pivots[r] = v
                    reps.append(v)
                    break
        if len(reps) != len(self.kernel(p)) - self.rank(p - 1):
            raise RuntimeError("%s: complement basis of H^%d has the wrong size"
                               % (self.name, p))
        return reps

    # -- cup product -------------------------------------------------------
    def split_tables(self, p, q):
        """For each p-face index i, the list of (n-face index, q-face index).

        A path from the p-face to the q-face through a common middle vertex:
        the n-face is the union and the two parts share exactly that vertex, in
        the order forced by the Alexander-Whitney formula.
        """
        n = p + q
        if n >= len(self.levels):
            return []
        idx_p, idx_q = self.index[p], self.index[q]
        index_n = self.index[n]
        tables = [[] for _ in self.levels[p]]
        for tau in self.levels[n]:
            bits = []
            rest = tau
            while rest:
                bit = rest & -rest
                rest ^= bit
                bits.append(bit)
            if len(bits) != n + 1:
                raise RuntimeError("face does not have the expected size")
            left = 0
            for b in bits[:p + 1]:
                left |= b
            right = 0
            for b in bits[p:]:
                right |= b
            if not (left | right == tau and left & right == bits[p]):
                raise RuntimeError("split of a face is malformed")
            tables[idx_p[left]].append((index_n[tau], idx_q[right]))
        return tables

    def cup(self, p, q, a, b):
        """The Alexander-Whitney product of a p-cochain and a q-cochain."""
        n = p + q
        if n >= len(self.levels):
            return 0
        tables = self.split_tables(p, q)
        out = 0
        x = a
        while x:
            bit = x & -x
            x ^= bit
            for t, r in tables[bit.bit_length() - 1]:
                if (b >> r) & 1:
                    out |= 1 << t
        return out

    def cohomology_coords(self, z, n):
        """The class of the cocycle ``z`` in the basis ``cohomology_basis(n)``.

        A bitmask over that basis.  A product is an element of H^{p+q}, not a
        yes/no answer; two different pairs can land on the same class, and only
        the *vector* keeps them apart.  Ranking the non-vanishing pattern
        instead -- which this module did at first -- is not the rank of
        anything: on the torus it reports 2 for H^1 x H^1 -> H^2, whose target
        is one-dimensional.
        """
        if self.delta(n, z):
            raise RuntimeError("%s: %r is not a cocycle" % (self.name, n))
        # One elimination over coboundaries *and* the class basis together.
        # Reducing modulo coboundaries first and then modulo the classes is
        # wrong: a vector whose top bit is pivot-free is not the unique such
        # representative, so the two halves can disagree below the top bit.
        table = {pivot: (vec, 0) for pivot, vec in
                 (self.echelon(n - 1).items() if n >= 1 else [])}
        for i, w in enumerate(self.cohomology_basis(n)):
            x, coef, dependent = w, 1 << i, True
            while x:
                b = x.bit_length() - 1
                if b in table:
                    pv, pc = table[b]
                    x ^= pv
                    coef ^= pc
                else:
                    table[b] = (x, coef)
                    dependent = False
                    break
            if dependent:
                raise RuntimeError("%s: the basis of H^%d is dependent"
                                   % (self.name, n))
        out, v = 0, z
        while v:
            b = v.bit_length() - 1
            if b not in table:
                raise RuntimeError("%s: a class of degree %d is outside the basis"
                                   % (self.name, n))
            pv, pc = table[b]
            v ^= pv
            out ^= pc
        return out

    # -- the first Steenrod square ----------------------------------------
    def integer_coboundary(self, v, p):
        """delta_p over Z on the 0/1 lift of ``v``, as {face index: integer}.

        A (p+1)-face tau with vertices w_0 < ... < w_{p+1} has tau minus w_i as
        its i-th face and the sign (-1)^i.  Over F_2 the signs vanish, which is
        why nothing else in this module carries them; the Bockstein needs them
        because halving a cochain is only possible with consistent orientations.
        """
        acc = {}
        cols = self.coboundary_columns(p)
        levels_next = self.levels[p + 1]
        x = v
        while x:
            bit = x & -x
            x ^= bit
            sigma = self.levels[p][bit.bit_length() - 1]
            cof = cols[bit.bit_length() - 1]
            while cof:
                b2 = cof & -cof
                cof ^= b2
                j = b2.bit_length() - 1
                tau = levels_next[j]
                missing = tau & ~sigma
                if missing == 0 or missing & (missing - 1):
                    raise RuntimeError("%s: a coface differs by more than a vertex"
                                       % self.name)
                i = bin(tau & (missing - 1)).count("1")
                acc[j] = acc.get(j, 0) + (1 if i % 2 == 0 else -1)
        return acc

    def bockstein(self, p, v):
        """Sq^1 of a p-cocycle, as a (p+1)-cochain over F_2, and whether it vanishes.

        ``beta([z]) = (1/2) delta_Z(z~) mod 2`` for the 0/1 lift ``z~``.  A
        non-zero value proves the integral cohomology has 2-torsion; zero says
        this class is the reduction of an integral class, which is not the same
        as the integral cohomology being torsion-free.  The calibration is exact
        in both directions: RP^2 has 2-torsion in H^1 and beta(a) = a^2 != 0,
        the torus is torsion-free and beta is identically zero.
        """
        if p + 1 >= len(self.levels):
            return 0, True
        if self.delta(p, v):
            raise RuntimeError("%s: the Bockstein needs a cocycle" % self.name)
        acc = self.integer_coboundary(v, p)
        out = 0
        for j, value in acc.items():
            if value % 2:
                # impossible if the sign rule is right: the lift of a mod 2
                # cocycle has an even coboundary
                raise RuntimeError("%s: the integer lift of a cocycle is not even"
                                   % self.name)
            if (value // 2) % 2:
                out |= 1 << j
        if self.delta(p + 1, out):
            raise RuntimeError("%s: the Bockstein is not a cocycle" % self.name)
        return out, self.reduce(out, p) == 0

    def bocksteins(self, p):
        """[(cochain, whether it is the zero class)] for a basis of H^p."""
        return [self.bockstein(p, c) for c in self.cohomology_basis(p)]

    def product_matrix(self, p, q):
        """The matrix of the product map H^p (x) H^q -> H^{p+q}, over F_2.

        One row per pair (i, j) of basis classes, in the order i * beta_q + j,
        and one column per class of H^{p+q}: the row is the coordinate vector
        of [a_i u b_j].  `rank_of_rows` of this is the rank of the product map,
        and it is zero exactly when every product vanishes, which is what the
        wedge criterion needs in either direction.
        """
        A = self.cohomology_basis(p)
        B = self.cohomology_basis(q)
        n = p + q
        if n >= len(self.levels):
            return [0] * (len(A) * len(B))
        rows = []
        for a in A:
            for b in B:
                z = self.cup(p, q, a, b)
                # z must be a cocycle for "coords" to mean "the class of the
                # product"; reducing a non-cocycle would report a class.
                if self.delta(n, z):
                    raise RuntimeError("the product of two cocycles is not a cocycle")
                rows.append(self.cohomology_coords(z, n))
        return rows

def nonzero_pairs(rows, nq):
    """From coordinate rows to the pattern of non-vanishing pairs.

    Row i of the result is a bitmask over the q-basis of the pairs whose
    product is a non-zero class.  It is read off the coordinate rows, so the
    pattern and the rank can never disagree about which products vanish.
    """
    out = []
    for i in range(len(rows) // nq):
        bits = 0
        for j in range(nq):
            if rows[i * nq + j]:
                bits |= 1 << j
        out.append(bits)
    return out


def rank_of_rows(rows):
    pivots = {}
    for v in rows:
        while v:
            r = v.bit_length() - 1
            if r in pivots:
                v ^= pivots[r]
            else:
                pivots[r] = v
                break
    return len(pivots)


# ---------------------------------------------------------------- the boards

def board_complexes(name):
    """Delta and M of a board, with round 62's and 65's f-vectors as gates."""
    levels, m_levels = X66.M65.board_complexes(name)
    return levels, m_levels


# ------------------------------------------------------- subdivision oracle

def subdivide(K, name=None):
    """The barycentric subdivision of K.

    Subdivision is a homeomorphism, and the cohomology *ring* is a homotopy
    invariant, so every product rank must be unchanged.  The cells of the
    subdivision are chains in the face poset, so their vertex counts have
    nothing to do with the vertex counts of the cells they refine, which makes
    this a real check on face lookup, indexing and the coface machinery.

    It is *not* a check on the Alexander-Whitney split rule: an n-face has
    exactly two splits of the required sizes, (p, q) and (q, p), and they differ
    only by swapping the two arguments, which over F_2 is the same product.  No
    rank-level test can separate them; only a cochain-level test can.

    A chain, not a cell: two different chains have different cell sets, hence
    different vertex sets, so the result really is a simplicial complex.
    """
    labels = []          # (dimension, face mask), one per cell of K
    for d in range(len(K.levels)):
        for mask in K.levels[d]:
            labels.append((d, mask))
    vert = {lab: i for i, lab in enumerate(labels)}
    # strict containment, as an adjacency list downwards
    below = []
    for d, mask in labels:
        row = []
        for e in range(d):
            for other in K.levels[e]:
                if other & ~mask == 0:
                    row.append((e, other))
        below.append(row)

    levels = [[] for _ in range(max(d + 1 for d, _ in labels))]
    def walk(chain):
        levels[len(chain) - 1].append(sum(1 << vert[c] for c in chain))
        for nxt in below[vert[chain[-1]]]:
            walk(chain + [nxt])
    for lab in labels:
        walk([lab])
    for lv in levels:
        lv.sort()
    return Complex(levels, name=name or (K.name + "/sdr"))


def coincident_products(K):
    """Every live product rank of K, as (p, q, rank), for oracle comparisons."""
    betti = K.betti()
    out = []
    for p, q, live, _why in live_pairs(betti):
        if not live:
            continue
        out.append((p, q, rank_of_rows(K.product_matrix(p, q))))
    return betti, out


def live_pairs(betti):
    """Degree pairs whose product could be non-zero, with a vacuity reason.

    A product H^p x H^q -> H^{p+q} can only be non-zero if H^{p+q} is, so pairs
    with beta_{p+q} = 0 are skipped: the product is a cocycle in a group that
    vanishes, hence a coboundary.  That is a deduction, not a computation, and
    the artifact labels it as such.
    """
    out = []
    n = len(betti)
    for p in range(1, n):
        if not betti[p]:
            continue
        for q in range(p, n):
            if not betti[q]:
                continue
            if p + q >= n:
                out.append((p, q, False, "H^{p+q} = 0, above the top degree"))
            elif betti[p + q] == 0:
                out.append((p, q, False, "beta_{p+q} = 0"))
            else:
                out.append((p, q, True, ""))
    return out

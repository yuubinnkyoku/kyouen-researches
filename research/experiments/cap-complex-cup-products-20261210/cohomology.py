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

Reason: let X = v_i S^{d_i} and let a have positive degree.  Then a = pi_j^*(a_j)
for the collapse map pi_j onto one summand, so a u b = pi_j^*(a_j) u b, and
a_j u (pi_j)_* b lives in H^{2 d_j}(S^{d_j}) = 0 because 2 d_j > d_j.  So

    some cup product != 0   =>   X is not homotopy equivalent to a wedge of spheres,

which is a *decisive* negative test.  The converse is false -- vanishing products
are only consistent with a wedge -- and this round says so everywhere it reports
a zero.

What is computed: for every pair of degrees (p, q) with both Betti numbers
positive, the product matrix H^p x H^q -> H^{p+q} over F_2, on the full
simplicial complex (no compression: cup products are not natural under a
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
        assert len(reps) == len(self.kernel(p)) - self.rank(p - 1), \
            (self.name, p, "complement basis has the wrong size")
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
            assert len(bits) == n + 1
            left = 0
            for b in bits[:p + 1]:
                left |= b
            right = 0
            for b in bits[p:]:
                right |= b
            assert left | right == tau and left & right == bits[p]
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

    def product_matrix(self, p, q):
        """The matrix of H^p x H^q -> H^{p+q}, as a list of rows over F_2.

        Row i is a bitmask over the classes of H^q; bit j is set when the
        product of the i-th class of H^p with the j-th class of H^q is a
        non-zero class.  Products are tested by reducing the Alexander-Whitney
        cochain modulo the coboundaries of degree p+q.
        """
        A = self.cohomology_basis(p)
        B = self.cohomology_basis(q)
        n = p + q
        rows = []
        for a in A:
            row = 0
            for j, b in enumerate(B):
                if self.reduce(self.cup(p, q, a, b), n - 1):
                    row |= 1 << j
            rows.append(row)
        return rows

    def product_rank(self, p, q):
        rows = self.product_matrix(p, q)
        pivots = {}
        for v in rows:
            while v:
                r = v.bit_length() - 1
                if r in pivots:
                    v ^= pivots[r]
                else:
                    pivots[r] = v
                    break
        return len(pivots), sum(bin(r).count("1") for r in rows)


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

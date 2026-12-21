"""Round 91: ``C_H`` is the mapping cone of a chain map, and what that locates.

Round 88 split the coinvariant complex into four blocks

    d_k = [[ A_k , 0   ],      rows = L_(k-1) (+) D_(k-1)
           [ B_k , E_k ]]      cols = L_k     (+) D_k

with ``C_k = 0`` *proved* (a homomorphism ``Z/2 -> Z`` is zero) and with the three
relations ``A A = 0``, ``E E = 0``, ``E B + B A = 0``.  It observed that the short exact
sequence ``0 -> D -> C_H -> L -> 0`` gives a long exact sequence, and stopped there: the
sequence was used to argue about *ranks*, never to locate a torsion class.

Read the same data as a cone.  ``E B + B A = 0`` says exactly that ``B`` is a chain map
``B: L -> D[-1]`` of degree ``-1``, and the block matrix of a degree ``-1`` chain map is
the mapping cone:

    C_H = Cone(B),     H_k(L) -> H_(k-1)(D) -> H_(k-1)(C_H) -> H_(k-1)(L) -> H_(k-2)(D).

Three consequences, none of which needs a Smith form.

  1.  If ``B_* = 0`` then ``C_H`` splits as a complex and ``H_k(C_H) = H_k(L) (+) H_k(D)``
      for every ``k``.  ``L`` is free with known homology (round 88); ``D`` is a complex
      of ``F_2``-vector spaces, so its homology is an ``F_2``-vector space.  On such a row
      the *only* 2-torsion of order exactly 2 that ``C_H`` can carry is ``H_k(D)`` plus
      whatever ``L`` already had, and **no exponent above 2 can be created at all**.

  2.  If ``H_k(D) = 0`` then the sequence gives ``H_k(C_H) = ker b_k`` for
      ``b_k: H_k(L) -> H_(k-1)(D)``; in particular the torsion of ``H_k(C_H)`` embeds in
      the torsion of ``H_k(L)``.  So a row with ``H_k(D) = 0`` inherits, and never
      invents, ``k``-dimensional torsion.

  3.  ``H_*(D)`` has no counterpart in the untwisted complex ``C``.  ``D`` is the complex
      on the *dead* orbits -- those whose stabiliser contains an odd permutation -- and
      ``D`` is invisible to ``C``, to its homology, and to every rational invariant.  This
      is why torsion can sit in degrees where the untwisted complex is acyclic: the object
      whose homology it is was never a subquotient of ``C``'s.

      丁寧に書いておくと、``D`` のホモロジーの**次元**は round 88 が既に
      ``betti_f2_dead`` として計算して保存している。本モジュールが新しく足すのは
      死んだ微分の階数、橋 ``B`` のホモロジーへの像、そして ``D`` を ``C_H`` の
      直和因子として使うことである。``run.py`` は round 88 の
      ``betti_f2_dead`` と自分の ``dead_homology`` を 32 行すべてで突き合わせる。

``B`` is a residue matrix (round 88 stores its entries in ``{0,1}``), and the target
``D`` has exponent 2.  So ``B_*`` on the *integral* ``H_k(L)`` factors through
``H_k(L) (x) F_2``, and

    B_* = 0  <=  B(Z_k(L; F_2)) subset im(E_k).

The implication is one way.  ``Z_k(L; F_2)`` is ``H_k(L; F_2)``, which carries the
Bockstein partner ``Tor(H_(k-1)(L))`` on top of ``H_k(L) (x) F_2``, and the partner can
map nontrivially into ``H_(k-1)(D)``.  So the test used here is *stronger* than
``B_* = 0``: a "split" verdict is conservative, never optimistic.  An earlier draft said
"iff", which is wrong for the same reason.

Everything in this module is ``F_2`` arithmetic on bitsets, with no integer Smith form
anywhere.

``H_*(D)`` is only ``F_2``-linear information, so a split row is predicted exactly and a
non-split row only up to a filtration.  ``run.py`` keeps the two apart.
"""


# ------------------------------------------------------------------ bitsets
def low_bit(mask):
    return mask & -mask


def pivot_of(mask):
    """Index of the lowest set bit, or ``-1`` for the zero mask."""
    return mask.bit_length() - 1 if mask else -1


def mask_of(column, n_rows):
    """Sparse ``{row: coefficient}`` column to a bitset, reducing modulo 2.

    ``n_rows`` is checked rather than ignored: a row index past the end would otherwise
    be silently representable in a bitset and would make a product look like zero.
    """
    out = 0
    for row, value in column.items():
        if not 0 <= row < n_rows:
            raise IndexError("row %r outside a column of height %r" % (row, n_rows))
        if value % 2:
            out |= 1 << row
    return out


def masks(columns, n_rows):
    """A list of sparse columns to a list of bitsets."""
    return [mask_of(column, n_rows) for column in columns]


def combine(masks_list, combo):
    """XOR of the columns selected by the combination bitset ``combo``."""
    out = 0
    rest = combo
    while rest:
        bit = low_bit(rest)
        out ^= masks_list[bit.bit_length() - 1]
        rest ^= bit
    return out


# --------------------------------------------------------------- F_2 algebra
def echelon(columns, n_rows):
    """Row echelon basis.

    Returns ``(basis, kernel)`` where ``basis`` maps a pivot row to ``(vector, combo)``
    and ``kernel`` lists, as bitsets over the *column* indices, a basis of the kernel of
    the matrix.
    """
    basis = {}
    kernel = []
    for index in range(len(columns)):
        vector, combo = columns[index], 1 << index
        while vector:
            pivot = pivot_of(vector)
            hit = basis.get(pivot)
            if hit is None:
                basis[pivot] = (vector, combo)
                break
            vector ^= hit[0]
            combo ^= hit[1]
        else:
            kernel.append(combo)
    return basis, kernel


def rank_f2(columns):
    basis, _kernel = echelon(columns, 0)
    return len(basis)


def kernel_f2(columns):
    """A basis of the kernel, each vector a bitset over the columns."""
    _basis, kernel = echelon(columns, 0)
    return kernel


def in_span(columns, target):
    """Whether ``target`` lies in the span of ``columns``."""
    basis, _kernel = echelon(columns, 0)
    vector = target
    while vector:
        pivot = pivot_of(vector)
        hit = basis.get(pivot)
        if hit is None:
            return False
        vector ^= hit[0]
    return True


def span_contains_all(columns, targets):
    """Membership of every target, by one elimination plus incremental reduction."""
    basis, _kernel = echelon(columns, 0)

    def reduce_one(vector):
        while vector:
            pivot = pivot_of(vector)
            hit = basis.get(pivot)
            if hit is None:
                return False
            vector ^= hit[0]
        return True

    return [reduce_one(target) for target in targets]


# ------------------------------------------------------------- block access
def dead_complex_columns(record, degree):
    """Columns of ``E_degree: D_degree -> D_(degree-1)``, as bitsets."""
    return masks(record["E"][degree], record["dead_counts"][degree - 1])


def live_complex_columns(record, degree):
    """Columns of ``A_degree: L_degree -> L_(degree-1)``, as bitsets modulo 2."""
    return masks(record["A"][degree], record["live_counts"][degree - 1])


def bridge_columns(record, degree):
    """Columns of ``B_degree: L_degree -> D_(degree-1)``, as bitsets."""
    return masks(record["B"][degree], record["dead_counts"][degree - 1])


def dead_homology(record):
    """``dim_(F_2) H_k(D)`` for every degree, plus the ranks used.

    ``D`` is a complex of ``F_2``-vector spaces, so this is ``chains - rank d_k -
    rank d_(k+1)`` and nothing else.
    """
    degrees = len(record["dead_counts"])
    ranks = {}
    for degree in range(1, degrees):
        if record["dead_counts"][degree] and record["dead_counts"][degree - 1]:
            ranks[degree] = rank_f2(dead_complex_columns(record, degree))
        else:
            ranks[degree] = 0
    dimensions, details = [], []
    for degree in range(degrees):
        cycles = record["dead_counts"][degree] - ranks.get(degree, 0)
        boundaries = ranks.get(degree + 1, 0)
        dimension = cycles - boundaries
        if dimension < 0:
            raise RuntimeError("dead complex: negative Betti number in degree %r" % degree)
        dimensions.append(dimension)
        details.append({"degree": degree, "chains": record["dead_counts"][degree],
                        "rank_d_degree": ranks.get(degree, 0),
                        "rank_d_above": ranks.get(degree + 1, 0),
                        "dim_homology": dimension})
    return dimensions, details


def live_f2_dimensions(record):
    """``dim_(F_2) H_k(L)``, from the mod-2 ranks of the live differentials."""
    degrees = len(record["live_counts"])
    ranks = {}
    for degree in range(1, degrees):
        if record["live_counts"][degree] and record["live_counts"][degree - 1]:
            ranks[degree] = rank_f2(live_complex_columns(record, degree))
        else:
            ranks[degree] = 0
    out = []
    for degree in range(degrees):
        out.append(record["live_counts"][degree] - ranks.get(degree, 0)
                   - ranks.get(degree + 1, 0))
    return out


def bridge_on_homology(record):
    """The map ``b_k: H_k(L) -> H_(k-1)(D)``, tested for vanishing.

    ``B_*`` lands in a module of exponent 2, so it factors through ``H_k(L) (x) F_2``.
    ``B_* = 0`` **if** every cycle of ``L (x) F_2`` maps into the boundaries of ``D`` --
    one way only, see the module docstring.  Returns per degree
    ``{"cycles", "images_nonzero_in_homology", "vanishes", "rank_of_image"}``.
    """
    degrees = len(record["live_counts"])
    out = []
    for degree in range(1, degrees):
        live = live_complex_columns(record, degree)
        cycles = kernel_f2(live)
        bridge = bridge_columns(record, degree)
        image_columns = dead_complex_columns(record, degree)
        images = [combine(bridge, cycle) for cycle in cycles]
        hits = span_contains_all(image_columns, images)
        nonzero = sum(1 for image, hit in zip(images, hits) if not hit)
        out.append({
            "degree": degree,
            "cycles": len(cycles),
            "images_nonzero_in_homology": nonzero,
            "vanishes": nonzero == 0,
            "rank_of_image": bridge_rank(record, degree, cycles, bridge, image_columns),
        })
    return out


def bridge_rank(record, degree, cycles, bridge, image_columns):
    """``dim im(b_degree)`` inside ``H_(degree-1)(D)``."""
    if not cycles:
        return 0
    base = rank_f2(image_columns)
    images = [combine(bridge, cycle) for cycle in cycles]
    return rank_f2(image_columns + images) - base



# ------------------------------------------------------------ prediction
def prime_parts(value):
    """The nontrivial prime-power pieces of one integer, as ``{prime: power}``."""
    out = {}
    rest = value
    prime = 2
    while prime * prime <= rest:
        if rest % prime == 0:
            power = 1
            while rest % prime == 0:
                rest //= prime
                power *= prime
            out[prime] = power
        prime += 1 if prime == 2 else 2
    if rest > 1:
        out[rest] = rest
    return out


def canonical_factors(values):
    """A multiset of cyclic orders in invariant-factor form.

    ``Z/2 (+) Z/3`` is ``Z/6`` and ``Z/2 (+) Z/18`` is ``Z/2 (+) Z/18``; storing the
    raw multiset would make the lists incomparable even when the groups agree.  Every
    cyclic order splits into prime powers, and the invariant factors are the columnwise
    products after right-aligning the per-prime lists sorted descending.
    """
    primewise = {}
    for value in values:
        for prime, power in prime_parts(value).items():
            primewise.setdefault(prime, []).append(power)
    if not primewise:
        return []
    for prime in primewise:
        primewise[prime].sort(reverse=True)
    length = max(len(powers) for powers in primewise.values())
    out = [1] * length
    for powers in primewise.values():
        for index, power in enumerate(powers):
            out[length - 1 - index] *= power
    return out


def split_prediction(live_homology, dead_dimensions):
    """``H_*(L) (+) H_*(D)``, as round 88's ``[degree, free, [factors]]`` rows."""
    rows = []
    for degree, free, factors in live_homology:
        extra = dead_dimensions[degree] if degree < len(dead_dimensions) else 0
        merged = canonical_factors(list(factors) + [2] * extra)
        rows.append([degree, free, merged])
    return rows


def highest_two_power(factors):
    """The largest ``2^e`` among the invariant factors, ``1`` when there is none."""
    best = 1
    for value in factors:
        rest = value
        while rest % 2 == 0:
            rest //= 2
        power = value // rest if rest else value
        best = max(best, power)
    return best


def two_part_order(factors):
    """The order of the 2-primary part, as a power of two."""
    order = 1
    for value in factors:
        rest = value
        while rest % 2 == 0:
            rest //= 2
            order *= 2
    return order


def odd_part_factors(factors):
    """The odd cyclic summands, in invariant-factor form."""
    odd = []
    for value in factors:
        rest = value
        while rest % 2 == 0:
            rest //= 2
        if rest > 1:
            odd.append(rest)
    return canonical_factors(odd)


def cone_prediction(live_homology, dead_dimensions, bridge_ranks, live_f2):
    """What the cone's long exact sequence forces, degree by degree.

    There are two layers and they are *not* the same layer.

    Integral layer.  On a row where ``B_*`` vanishes the exact sequence splits and

        H_k(C_H) = H_k(L) (+) H_k(D),      H_k(D) = (Z/2)^(dim H_k(D)),

    so the whole vector is predicted and the prediction is exact.

    Mod-2 layer.  Always valid: tensoring ``0 -> D -> C_H -> L -> 0`` with ``F_2`` is
    exact because ``D`` already has exponent 2, so with
    ``b_k: H_k(L;F_2) -> H_(k-1)(D)`` and ``r_k = dim im(b_k)``,

        dim H_k(C_H;F_2) = (d_k - r_(k+1)) + (dim H_k(L;F_2) - r_k).

    ``r_k`` here is the rank of the *mod-2* bridge.  It must not be read as the rank of
    the integral ``b_k``: ``H_k(L;F_2)`` carries the Bockstein partner
    ``Tor(H_(k-1)(L))`` on top of ``H_k(L) (x) F_2``, and that partner can map
    nontrivially into ``H_(k-1)(D)``.  An earlier form of this function subtracted
    ``r_k`` from the *free rank* of ``H_k(L)``; that is wrong, because a finite summand
    does not change a rank, and ``rank H_k(C_H) = rank H_k(L)`` unconditionally.
    """
    rows = []
    for degree, free, factors in live_homology:
        r_here = bridge_ranks.get(degree, 0)
        r_above = bridge_ranks.get(degree + 1, 0)
        dead = dead_dimensions[degree] if degree < len(dead_dimensions) else 0
        if r_above > dead:
            raise RuntimeError("bridge rank exceeds the dead homology: %r" % degree)
        live_here = live_f2[degree] if degree < len(live_f2) else 0
        rows.append({
            "degree": degree,
            "rank": free,
            "odd_factors": odd_part_factors(factors),
            "two_part_of_live": canonical_factors(
                [value for value in factors if value % 2 == 0]),
            "dead_dim": dead,
            "r_k": r_here,
            "r_above": r_above,
            "live_f2": live_here,
            "predicted_f2": (dead - r_above) + (live_here - r_here),
        })
    return rows


def cone_matches(prediction, actual_rows):
    """Which of the two degreewise forced quantities a stored integral vector reproduces."""
    out = []
    by_degree = {row[0]: row for row in actual_rows}
    for item in prediction:
        row = by_degree.get(item["degree"])
        if row is None:
            out.append({"degree": item["degree"], "present": False})
            continue
        factors = [value for value in row[2] if value > 1]
        out.append({
            "degree": item["degree"],
            "present": True,
            "rank": row[1] == item["rank"],
            "odd": odd_part_factors(factors) == item["odd_factors"],
        })
    return out


def embedding_check(dead_dimensions, live_homology, actual_rows):
    """``H_k(D) = 0`` forces ``H_k(C_H) = ker(b_k) subset H_k(L)``.

    A subgroup of a finite abelian group satisfies three necessary conditions: the order
    divides, the largest invariant factor does not grow, and the number of generators does
    not grow.  Only degrees with ``dim H_k(D) = 0`` are inspected; elsewhere the cone is
    allowed to add a quotient of ``H_k(D)`` and no embedding is claimed.
    """
    live = {row[0]: row for row in live_homology}
    out = []
    for row in actual_rows:
        degree = row[0]
        dead = dead_dimensions[degree] if degree < len(dead_dimensions) else 0
        if dead:
            continue
        mine = [value for value in row[2] if value > 1]
        theirs = [value for value in live[degree][2] if value > 1]
        out.append({
            "degree": degree,
            "actual": canonical_factors(mine),
            "live": canonical_factors(theirs),
            "embeds": divides_torsion(canonical_factors(mine), canonical_factors(theirs)),
        })
    return out


def divides_torsion(smaller, larger):
    """Whether a finite abelian group of type ``smaller`` can embed in ``larger``.

    Necessary conditions, all of which an embedding satisfies: the *2-primary* order
    divides, the largest 2-power does not grow, and the number of invariant factors does
    not grow (a subgroup of a group needing ``r`` generators needs at most ``r``).

    This is a one-sided test and deliberately so: an embedding can never fail it, so a
    failure is decisive, but passing is weak.  Only the 2-primary order is compared --
    the odd parts are equal on the rows where this is used, and the count of factors is
    the only odd-side constraint that is checked.
    """
    if two_part_order(larger) % two_part_order(smaller):
        return False
    if not smaller:
        return True
    if not larger:
        return False
    return (highest_two_power(smaller) <= highest_two_power(larger)
            and len(smaller) <= len(larger))



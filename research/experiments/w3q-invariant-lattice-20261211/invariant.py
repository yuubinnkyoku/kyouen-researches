"""Round 85: the fixed chain complex of a G-complex, and its integral homology.

Round 84 showed that every cap complex of the four boards has free homology.
That settles the torsion of ``H_*(C)`` but says nothing about the *group*: a
character fixes the multiplicity of the trivial summand and nothing else.  The
object that carries the rest is the subcomplex of invariant chains.

**The action has to be the signed one.**  For a simplex ``sigma`` with vertices
``v_0 < ... < v_p`` put

    g . sigma = sign(g, sigma) * (g sigma),

where ``sign(g, sigma)`` is the sign of the permutation that sorts
``(g v_0, ..., g v_p)``.  With this convention ``g`` is a chain map,
``d(g sigma) = g(d sigma)``, so ``d`` carries invariant chains to invariant
chains and

    C_p^G = {x in C_p : g x = x for all g in G}

is a subcomplex.  Under the plain (unsigned) permutation of the basis vectors it
is *not* a subcomplex: ``d`` would send an invariant chain to a chain that is
invariant only up to signs.  A single edge whose two ends are swapped is the
smallest example, and it is the first control.  This is also the distinction
behind round 82's audit finding that the ``W(3,3)`` augmentation character had
been built from unsigned fixed-cell counts.

Three statements are proved and then measured.

A  Over Q, ``H_k(C^G; Q) = H_k(C; Q)^G``.  The averaging map
   ``A_k = (1/|G|) sum_g g`` is a chain map and is the identity on ``C_k^G``,
   so ``C = C^G + ker A`` splits as complexes over Q.  Hence

       rank H_k(C^G) = multiplicity of the trivial representation in H_k,

   which makes the fixed complex a character-free way to compute that
   multiplicity, and a second opinion on round 82.

B  The torsion of ``H_k(C^G)`` is ``|G|``-primary.  Inverting ``|G|`` splits
   ``C`` as in A, so ``H_k(C^G)[1/|G|]`` embeds in ``H_k(C)[1/|G|]``, which is
   free by round 84.  A finite abelian group whose localisation away from
   ``|G|`` vanishes is ``|G|``-primary.

C  ``C_p^G`` is free on those orbits of p-cells whose stabiliser acts by even
   permutations, and is zero on the others.  So the fixed complex is not a
   formality: whole orbits of caps drop out of it.

B is where the interest is.  Torsion in ``H_k(C^G)`` is invisible to every
character *and* to round 84: the whole complex is torsion-free.  It can only be
the lattice obstruction, i.e. what the action does to the integral homology
rather than to its rational shadow.

The module builds ``C^G`` from the orbits of the cells, collapses it with round
84's unit-pivot engine, and reads ``H_*(C^G)`` off the survivors.  The engine is
passed in rather than imported, so this file has no dependency on the round-84
directory layout.
"""


# ---------------------------------------------------------------- orbits

def orientation_sign(perm, mask):
    """Sign of the permutation ``g`` induces on the simplex ``mask``."""
    verts = []
    m = mask
    while m:
        b = m & -m
        verts.append(b.bit_length() - 1)
        m ^= b
    image = [perm[v] for v in verts]
    inversions = 0
    for i in range(len(image)):
        for j in range(i + 1, len(image)):
            if image[i] > image[j]:
                inversions += 1
    return -1 if inversions % 2 else 1


def shuffle(perm, mask):
    """The image of a bitmask under a point permutation."""
    out = 0
    m = mask
    while m:
        b = m & -m
        out |= 1 << perm[b.bit_length() - 1]
        m ^= b
    return out


def orbit_structure(level, gens):
    """Orbits of ``G`` on ``level`` together with each orbit's invariant chain.

    ``coeffs[o]`` is a dict ``{mask: +-1}`` holding the invariant chain of orbit
    ``o`` with its reference cell set to ``+1``, or ``None`` when the orbit
    carries no invariant chain -- which happens exactly when some element of the
    stabiliser acts on a cell by an odd permutation.
    """
    index = {}
    reps = []
    sizes = []
    coeffs = []
    for mask in level:
        if mask in index:
            continue
        number = len(reps)
        reps.append(mask)
        index[mask] = number
        coeff = {mask: 1}
        dead = False
        frontier = [mask]
        while frontier:
            nxt = []
            for m in frontier:
                for p in gens:
                    image = shuffle(p, m)
                    want = coeff[m] * orientation_sign(p, m)
                    seen = coeff.get(image)
                    if seen is None:
                        coeff[image] = want
                        index[image] = number
                        nxt.append(image)
                    elif seen != want:
                        # The same cell was reached with the other sign, so the
                        # only invariant chain on this orbit is zero.
                        dead = True
            frontier = nxt
        sizes.append(len(coeff))
        coeffs.append(None if dead else coeff)
    return {
        "reps": reps,
        "index": index,
        "sizes": sizes,
        "coeffs": coeffs,
        "live": [o for o, c in enumerate(coeffs) if c is not None],
    }


def liveness_by_stabiliser(record, elements):
    """Which orbits carry an invariant chain, decided from the stabiliser.

    A different algorithm from ``orbit_structure`` and from a different
    hypothesis: that one propagates coefficients along a *generating set* and
    dies on a sign contradiction; this one takes the orbit's reference cell and
    tests every element of the group on it.  The orbit carries an invariant chain
    iff no element of the stabiliser acts on the reference cell by an odd
    permutation.  Agreement of the two is a real check rather than a restatement.
    """
    dead = []
    for o, rep in enumerate(record["reps"]):
        odd = False
        for g in elements:
            if shuffle(g, rep) == rep and orientation_sign(g, rep) == -1:
                odd = True
                break
        dead.append(odd)
    return dead


def check_liveness(record, elements):
    """The generator propagation and the stabiliser parity must agree."""
    by_stabiliser = liveness_by_stabiliser(record, elements)
    by_propagation = [coeff is None for coeff in record["coeffs"]]
    if by_stabiliser != by_propagation:
        bad = [o for o, (a, b) in enumerate(zip(by_stabiliser, by_propagation))
               if a != b]
        raise RuntimeError(
            "liveness disagrees between stabiliser parity and coefficient "
            "propagation on orbits %r" % (bad,))
    return len(by_stabiliser)


def check_invariant(vector, gens):
    """``g.v == v`` for every generator, checked on an explicit sparse vector."""
    for p in gens:
        moved = {}
        for mask, value in vector.items():
            image = shuffle(p, mask)
            moved[image] = moved.get(image, 0) + value * orientation_sign(p, mask)
        for mask, value in moved.items():
            if vector.get(mask, 0) != value:
                return False
    return True


def check_orbit_partition(orbit, levels):
    """Every cell lies in exactly one orbit and the orbit sizes add up."""
    for p, record in enumerate(orbit):
        if sum(record["sizes"]) != len(levels[p]):
            raise RuntimeError(
                "orbit sizes do not cover degree %d: %d vs %d"
                % (p, sum(record["sizes"]), len(levels[p])))
        if len(record["index"]) != len(levels[p]):
            raise RuntimeError("some cell of degree %d has no orbit" % p)
    return True


def check_levels_stable(levels, gens):
    """Every level is a ``G``-set, so an orbit search cannot leave it.

    Without this the search silently appends foreign cells to an orbit when the
    complex is not a ``G``-complex, which shows up later as a size mismatch and
    not as the real fault.
    """
    for p, level in enumerate(levels):
        present = set(level)
        for p_mask in gens:
            for mask in level:
                if shuffle(p_mask, mask) not in present:
                    raise RuntimeError(
                        "degree %d is not stable under the action" % p)
    return True


# ------------------------------------------------------- the invariant complex

def fixed_complex(levels, gens, verify_limit=0, elements=None):
    """The invariant chain complex ``C^G`` as ``(counts, cols, info)``.

    ``counts[p]`` is the number of p-cell orbits that carry an invariant chain,
    and ``cols[p][o]`` is ``d`` of that chain in the invariant basis, so its
    entries are integers of either sign and either magnitude.

    ``verify_limit`` caps how many columns per degree are re-checked against the
    generators (0 = all of them).  The check is implied by the invariance of the
    source chain, so a cap is a speed control, not a weakening of the claim: the
    artifact records how many columns were checked and how many there were.

    The invariant basis vector of an orbit is the chain whose *reference* cell
    (the cell that opened the orbit in ``orbit_structure``) carries ``+1``.  A
    coefficient is therefore read off ``d(x_O)`` at that reference cell -- **not**
    by summing ``d(x_O)`` over the target orbit, which would be the coefficient
    of the orbit sum ``sum_{c in O} c``.  The two readings agree exactly when
    ``sum_{c in O'} coeff(c) == 1``; note this can happen with mixed signs, and
    it can fail when every coefficient is ``+1`` (the vertex orbit of the hollow
    tetrahedron has all ``+1`` and the readings disagree).  The reconstruction
    gate below and the ``sphere_tet_z3``/``cone_z3`` controls both catch a
    mix-up; the controls do it through the torsion it creates.
    """
    check_levels_stable(levels, gens)
    orbit = [orbit_structure(level, gens) if level
             else {"reps": [], "index": {}, "sizes": [], "coeffs": [], "live": []}
             for level in levels]
    check_orbit_partition(orbit, levels)
    orbits_checked = 0
    if elements is not None:
        # Independent of the generating set: every orbit's liveness is decided
        # twice, once by propagation along the generators and once by parity of
        # the stabiliser under the whole group.
        for record in orbit:
            if record["reps"]:
                orbits_checked += check_liveness(record, elements)
    relabel = [{o: i for i, o in enumerate(record["live"])} for record in orbit]
    # number_of[p][i] = the orbit that the engine knows as index i in degree p
    number_of = [{i: o for o, i in relabel[p].items()} for p in range(len(orbit))]
    counts = [len(record["live"]) for record in orbit]
    cols = [[] for _ in range(len(counts) + 1)]
    columns_checked = 0
    columns_total = 0
    for p in range(1, len(counts)):
        below = orbit[p - 1]
        here = orbit[p]
        live = here["live"]
        if verify_limit and len(live) > verify_limit:
            step = max(1, len(live) // verify_limit)
            checked = live[::step][:verify_limit]
        else:
            checked = live
        columns_total += len(live)
        out = []
        for o in live:
            chain = here["coeffs"][o]
            acc = {}
            for mask, value in chain.items():
                rest = mask
                sign = 1
                while rest:
                    bit = rest & -rest
                    rest ^= bit
                    cell = mask ^ bit
                    acc[cell] = acc.get(cell, 0) + value * sign
                    sign = -sign
            # A coefficient can pass through a dead orbit and cancel on the way,
            # so the dead-orbit test is made after the sum has settled, never
            # during it.  ``d(x_O)`` is invariant, so no surviving coefficient
            # can land in a dead orbit; if one does, the action is not the one
            # ``orbit_structure`` assumed.
            acc = {c: v for c, v in acc.items() if v}
            for cell in acc:
                if below["coeffs"][below["index"][cell]] is None:
                    raise RuntimeError(
                        "a nonzero coefficient of d(x_O) met a dead orbit")
            if o in checked:
                columns_checked += 1
                if not check_invariant(acc, gens):
                    raise RuntimeError(
                        "d of an invariant chain was not invariant in degree %d" % p)
            col = {}
            for cell, value in acc.items():
                target = below["index"][cell]
                # The reference cell is the one that opened the orbit, not the
                # numerically smallest mask.  They coincide only for sorted
                # levels, and relying on that made this line wrong for any
                # permuted input.
                if cell == below["reps"][target] and value:
                    col[relabel[p - 1][target]] = value
            # Rebuild d(x_O) from the coefficients just extracted and compare it
            # with the vector that was actually computed.  This is the gate for
            # the reference-cell reading: summing over an orbit instead of
            # reading the reference cell gives a different matrix.
            rebuilt = {}
            for number, value in col.items():
                for cell, sign in below["coeffs"][number_of[p - 1][number]].items():
                    rebuilt[cell] = rebuilt.get(cell, 0) + value * sign
            rebuilt = {c: v for c, v in rebuilt.items() if v}
            if rebuilt != acc:
                raise RuntimeError(
                    "the extracted invariant differential does not rebuild "
                    "d(x_O) in degree %d" % p)
            out.append(col)
        cols[p] = out
    info = {
        "orbit_counts": [len(record["reps"]) for record in orbit],
        "orbit_sizes": [record["sizes"] for record in orbit],
        "faces": [sum(record["sizes"]) for record in orbit],
        "live_orbits": counts,
        "dead_orbits": [len(record["reps"]) - len(record["live"])
                        for record in orbit],
        # The representative cell of each live orbit, in the order the engine
        # sees them, so a torsion class can be named by an actual cap.
        "live_reps": [[record["reps"][o] for o in record["live"]]
                      for record in orbit],
        "live_sizes": [[record["sizes"][o] for o in record["live"]]
                       for record in orbit],
        "columns_checked": columns_checked,
        "columns_total": columns_total,
        "orbits_liveness_checked": orbits_checked,
    }
    return counts, cols, info


# ---------------------------------------------------------------- readout

def fixed_homology(levels, gens, engine, max_rounds=64, verify_limit=0,
                   elements=None):
    """``H_*(C^G)`` by collapsing the invariant complex."""
    counts, cols, info = fixed_complex(levels, gens, verify_limit=verify_limit,
                                       elements=elements)
    chain = engine.Chain(counts, cols)
    d2_before = chain.check_d2()
    if d2_before != 0:
        raise RuntimeError("d^2 != 0 on the invariant complex, before any move")
    chain.collapse(max_rounds=max_rounds)
    survivor, residual = chain.residual()
    d2_after = chain.check_d2()
    if d2_after != 0:
        raise RuntimeError("d^2 != 0 on the invariant survivor: %d" % d2_after)
    rows, _detail, _factors = engine.homology(survivor, residual)
    # This equality is forced by the engine's own formula for beta, so it is a
    # consistency check on the bookkeeping and not evidence about the collapse:
    # it telescopes for any differential.  It is kept because it is free, and it
    # is described as such in the item.
    euler_live = engine.euler(counts)
    euler_homology = sum((-1) ** row["degree"] * row["beta"] for row in rows)
    if euler_homology != euler_live:
        raise RuntimeError("the Euler characteristic of C^G is not its homology's")
    # For every degree whose homology has torsion, keep the invariant
    # differential that produces it, so the class can be checked from the
    # artifact instead of from this code.
    witness = {}
    for row in rows:
        if row["torsion"]:
            p = row["degree"] + 1
            if p < len(cols) and cols[p]:
                witness[row["degree"]] = [dict(col) for col in cols[p]]
    return {
        "orbit_counts": info["orbit_counts"],
        "orbit_sizes": info["orbit_sizes"],
        "faces": info["faces"],
        "live_orbits": info["live_orbits"],
        "dead_orbits": info["dead_orbits"],
        "live_reps": info["live_reps"],
        "live_sizes": info["live_sizes"],
        "columns_checked": info["columns_checked"],
        "columns_total": info["columns_total"],
        "orbits_liveness_checked": info["orbits_liveness_checked"],
        "witness": witness,
        "survivor": survivor,
        "homology": rows,
        "betti": [row["beta"] for row in rows],
        "torsion": [row["torsion"] for row in rows],
        "euler": euler_live,
        "d2_before": d2_before,
        "d2_after": d2_after,
    }


def summarise(rows):
    """``[[degree, beta, [torsion]]]`` -- the shape the artifacts use."""
    return [[row["degree"], row["beta"], list(row["torsion"])] for row in rows]

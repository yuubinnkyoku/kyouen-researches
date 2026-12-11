"""Round 94: what the cone sequence can see, and why no coefficient trick can see more.

Round 91 proved ``C_H = Cone(B)`` for a chain map ``B: L -> D[-1]``, round 92 tried to read
the integral homology off the mod-2 chain complex through a Bockstein, and round 93 found
that its ``smith_full`` was not the defect.  The defect is structural, and this module
states it once:

    C_H is not a complex of free abelian groups.

Every chain module of ``C_H`` is ``Z^(live) (+) (Z/2)^(dead)``, and ``dead`` is nonzero
exactly on the sixteen rows that have dead orbits.  A complex with 2-torsion in its chains
has ``Tor_1(C_k, F_2) = C_k[2] != 0``, and that single fact forbids every route that tries
to recover the integral type from coefficients:

    Bockstein            needs 0 -> C (+) A -> C (+) B -> C (+) F_2 -> 0 to be exact
    universal coefficients   needs H_k(C; F_2) = H_k(C) (+) F_2 + Tor(H_(k-1)(C), F_2)
    mod 4, mod 2^r, Tor  all are the same computation and fail the same way

Theorem A below is the general statement; the census is its measurement.  The measurement
is not a formality: the failing formula is not merely inaccurate, it is wrong in both
directions (``dev`` runs from ``-11`` to ``+8``), so no correction term of a fixed shape
rescues it.

Theorem B is what survives on the other side.  The snake sequence

    0 -> coker(delta_(k+1)) -> H_k(C_H) -> ker(delta_k) -> 0

has both ends elementary abelian, because ``im(delta)`` lands in the elementary group
``H_(k-1)(D)`` and ``ker(delta_k)`` is a subgroup of ``H_k(L)``.  When ``H_k(L)``'s
2-primary part is itself elementary -- which happens at the two degrees where order 4
appears -- the middle term is elementary exactly when the sequence splits.  So an element
of order 4 is never inherited there: it is created by the extension, and its existence is
a proof that the cone does not split.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
R91 = os.path.join(EXP, "w3q-cylinder-les-20261211")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


R93 = os.path.join(EXP, "w3q-cone-repair-20261211")
# cone2.py imports its own sibling module by bare name, so its directory has to be on the
# path before it is executed; round 93's driver does the same for the same reason
if R93 not in sys.path:
    sys.path.insert(0, R93)

M91 = load("round91_cone", os.path.join(R91, "run.py"))
INTEGRAL = load("round89_integral", os.path.join(R89, "integral.py"))
CONE = load("round93_cone", os.path.join(R93, "cone2.py"))


# --------------------------------------------------------------- 2-primary bookkeeping

def is_power_of_two(value):
    """True for 2, 4, 8, ... and False for 1, which is not a summand."""
    value = int(value)
    return value > 1 and value & (value - 1) == 0


def two_exponent(value):
    """``e`` for ``value == 2**e``; integer arithmetic, no floating point."""
    return int(value).bit_length() - 1


def two_part(factors):
    """Exponents of the 2-primary cyclic summands, in the order they were given."""
    return [two_exponent(value) for value in factors if is_power_of_two(value)]


def summand_count(factors):
    """``dim H[2]``: the number of 2-primary cyclic summands."""
    return len(two_part(factors))


def elementary(factors):
    """True when the 2-primary part is a sum of ``Z/2``s, i.e. no element of order 4."""
    return all(exponent <= 1 for exponent in two_part(factors))


def four_count(factors):
    """Number of cyclic summands divisible by 4."""
    return sum(1 for exponent in two_part(factors) if exponent >= 2)


def uct_prediction(rank, factors, below_factors):
    """``dim H_k(C; F_2)`` as the universal coefficient formula would have it.

    Valid for a complex of free abelian groups and for nothing else.  The two ``Tor``
    terms are shifted: ``H_k(C) (+) F_2`` contributes ``rank + count`` and
    ``Tor(H_(k-1)(C), F_2)`` contributes ``count`` of the degree below.
    """
    return rank + summand_count(factors) + summand_count(below_factors)


# ----------------------------------------------------------------------- the census

def degree_census(degree, exact, below, dead_here, dead_below, f2_dimension, live=None):
    """One row of the census: what the formula predicts, and by how much it misses.

    ``exact`` is ``[degree, rank, factors]`` as round 89 stores it; ``live`` is the
    torsion of ``H_degree(L)``; ``dead_here`` and ``dead_below`` are the number of dead
    chains in this degree and the one below, which is where the ``Z/2`` summands of the
    chain module live.  ``deviation`` is reported rather than a boolean because its sign
    and size are the evidence: a formula that failed one way could be repaired by a
    correction term, and this one fails both ways.
    """
    rank, factors = exact[1], exact[2]
    prediction = uct_prediction(rank, factors, below)
    return {
        "degree": degree,
        "rank": rank,
        "factors": list(factors),
        "live_factors": list(live or []),
        "summands": summand_count(factors),
        "four_count": four_count(factors),
        "predicted_f2": prediction,
        "actual_f2": f2_dimension,
        "deviation": f2_dimension - prediction,
        "dead_chains_here": dead_here,
        "dead_chains_below": dead_below,
    }


def census_row(exact_degrees, live_degrees, dead_counts, f2_dimensions):
    """Assemble one row of the census, degree by degree.

    Every argument is indexed by degree.  ``exact_degrees`` may contain ``None`` where
    round 89 has no integral answer; those degrees are omitted from the census rather
    than guessed, because the point of the census is a measured disagreement.

    The ``Tor`` term of the formula is ``H_(degree-1)(C_H)``, *not* ``H_(degree-1)(L)``:
    the formula is about the reduction of ``C_H``'s own homology, so the degree below must
    be looked up in the same table.  Using ``L``'s torsion instead understates the failure
    by exactly the degrees where the two differ, which is most of them.
    """
    out = []
    for degree in range(len(dead_counts)):
        exact = exact_degrees.get(degree)
        if exact is None:
            continue
        if degree and exact_degrees.get(degree - 1) is None:
            continue
        below = exact_degrees[degree - 1][2] if degree else []
        out.append(degree_census(
            degree, exact, below,
            dead_counts[degree], dead_counts[degree - 1] if degree else 0,
            f2_dimensions[degree], live_degrees.get(degree, [])))
    return out


def deviations(census):
    """Only the degrees where the universal coefficient formula is wrong."""
    return [entry for entry in census if entry["deviation"] != 0]


# ------------------------------------------------------------------ Theorem A / B tests

def chain_torsion_present(record):
    """Degrees whose chain module has a ``Z/2`` summand, i.e. where Theorem A bites."""
    return [degree for degree, count in enumerate(record["dead_counts"]) if count]


def obstruction_scope(rows):
    """Split the sixteen rows into those with chain torsion and those without.

    A row with no dead orbit has ``D = 0``, so ``C_H = L`` is a complex of free groups and
    the formula is a theorem there.  The scope of Theorem A is therefore exactly the
    complement, and saying so keeps the negative result from being overclaimed.
    """
    with_torsion = [row["name"] for row in rows if row["dead_degrees"]]
    without = [row["name"] for row in rows if not row["dead_degrees"]]
    return {"with_chain_torsion": with_torsion, "free_rows": without}


def extension_created(entry):
    """True when a degree carries order 4 that the ends of the snake sequence cannot hold.

    ``ker(delta_k)`` is a subgroup of ``H_k(L)`` and ``coker(delta_(k+1))`` is a quotient
    of the elementary group ``H_k(D)``.  If ``H_k(L)``'s 2-primary part is elementary then
    both ends are elementary, so every element of order 4 in ``H_k(C_H)`` comes from the
    extension: a middle term with no element of order 4 would be a vector space and the
    sequence would split.
    """
    return entry["four_count"] > 0 and elementary(entry["live_factors"])


def inherited_four(entry):
    """True when ``H_k(L)`` already had order 4, so the summand could be inherited."""
    return entry["four_count"] > 0 and not elementary(entry["live_factors"])


# ------------------------------------------------------------------- theorem B check

def section_system(record):
    """The linear system over ``F_2`` for a chain section of ``0 -> D -> C_H -> L -> 0``.

    A section is a family of maps ``tau_k: L_k -> D_k`` with ``s_k(x) = (x, tau_k x)``.
    The chain condition ``d s = s d_L`` splits into two matrix equations per degree,

        C_k tau_k = 0                     the live part of ``d s x`` must vanish
        B_k + E_k tau_k = tau_(k-1) A_k   the dead part of ``d s x`` must match

    and both are linear in the entries of ``tau``, because ``A`` and ``C`` multiply the
    unknowns from the right.  Solvability of this system is exactly the splitting of the
    short exact sequence *as a sequence of complexes*, which is strictly stronger than the
    degree-wise splitting of round 93's P6: if a section exists then
    ``H_*(C_H) = H_*(L) (+) H_*(D)`` with no extension class in any degree.

    Bit ``0`` is the right-hand side and variable ``i`` is bit ``i + 1``, matching
    :func:`solve_f2`.
    """
    live, dead = record["live_counts"], record["dead_counts"]
    degrees = len(live)
    offset, total = {}, 0
    for degree in range(degrees):
        offset[degree] = total
        total += dead[degree] * live[degree]

    coefficients, right = {}, {}

    def flip(key, bit):
        coefficients[key] = coefficients.get(key, 0) ^ (1 << (bit + 1))

    def constant(key):
        right[key] = 1

    def index(degree, slot, column):
        return offset[degree] + slot * live[degree] + column

    for degree in range(degrees):
        for slot, column in enumerate(record["C"].get(degree) or []):
            for row, value in column.items():
                for column_index in range(live[degree]):
                    if value % 2:
                        flip(("C", degree, row, column_index),
                             index(degree, slot, column_index))
        for slot, column in enumerate(record["E"].get(degree) or []):
            for row, value in column.items():
                for column_index in range(live[degree]):
                    if value % 2:
                        flip(("E", degree, row, column_index),
                             index(degree, slot, column_index))
        if degree:
            for column_index in range(live[degree]):
                for target, value in record["A"][degree][column_index].items():
                    for row in range(dead[degree - 1]):
                        if value % 2:
                            flip(("E", degree, row, column_index),
                                 index(degree - 1, row, column_index))
        bridge = (record.get("B") or {}).get(degree) or [{}] * live[degree]
        for column_index, column in enumerate(bridge):
            for row, value in column.items():
                if value % 2:
                    constant(("E", degree, row, column_index))
    keys = set(coefficients) | set(right)
    return total, [coefficients.get(key, 0) | right.get(key, 0) for key in keys]


def solve_f2(rows, unknowns):
    """Row-reduce a bitset system over ``F_2``.  Bit ``0`` holds the right-hand side.

    Variable ``i`` is bit ``i + 1``, so the highest set bit of a row that is not a
    contradiction is always a variable, and the only way a row can reduce to ``1`` on its
    own is ``0 = 1``.  Storing the right-hand side as the *lowest* bit rather than the
    highest is what makes that true; with the right-hand side on top, a row such as
    ``x = 1`` looks like a contradiction until the variable bits are cleared first, which
    is the bug this layout removes.
    """
    pivots = {}
    for row in rows:
        while row:
            if row == 1:
                return {"consistent": False, "rank": len(pivots), "unknowns": unknowns}
            high = row.bit_length() - 1
            if high - 1 >= unknowns:
                raise ValueError("row has a bit beyond the last variable")
            if high in pivots:
                row ^= pivots[high]
                continue
            pivots[high] = row
            break
    return {"consistent": True, "rank": len(pivots), "unknowns": unknowns}


def splits_as_complex(record, unknown_budget):
    """``(verdict, data)`` for the chain-level splitting question, or ``("over", data)``.

    The budget is on the number of unknowns, which is ``sum of dead_k * live_k``; the
    elimination is dense in the bitset sense, so its cost is quadratic in that number and
    a row above the budget is reported rather than attempted.
    """
    unknowns, rows = section_system(record)
    data = {"unknowns": unknowns, "equations": len(rows)}
    if unknowns > unknown_budget:
        return "over", data
    answer = solve_f2(rows, unknowns)
    data.update(answer)
    return ("split" if answer["consistent"] else "not_split"), data


def snake_ends(entry):
    """The two ends of the snake sequence, as far as the stored data fixes them.

    ``coker(delta_(k+1))`` is elementary, so its order is ``2`` to the number of its
    summands, and that number is ``coker_dimension``.  ``ker(delta_k)`` has order
    ``|Tor H_k(L)| / 2**hit``.  Both are elementary here, so the middle term is pinned to
    within the extension class and nothing else.
    """
    return {
        "coker_elementary": True,
        "coker_order_exponent": entry.get("coker_dimension"),
        "kernel_elementary": elementary(entry["live_factors"]),
        "mid_elementary": entry["four_count"] == 0,
    }

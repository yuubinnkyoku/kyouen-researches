"""Round 102: can p^2 torsion occur when |P| is prime and H_*(C) is torsion-free?

The census of ``census.py`` recovers the *number* of p-power invariant factors per
degree and not their exponents, so completing the four out-of-budget ``Sylow5`` rows
needs one more input.  Two facts point the same way.

  proved  -- for ``P = <t>`` cyclic of order ``p`` and a Z-lattice ``M``, the Smith
             invariants of ``(t - 1)`` on ``M`` are squarefree: ``Z^r`` is a module over
             ``Z[x]/(x^p - 1)``, which for ``p`` prime is an order in ``Q x Q(zeta_p)``,
             and ``1 - zeta_p`` is a prime element of norm ``p``.  So
             ``coker((t-1)_*)`` -- one of the two pieces of the long exact sequence --
             is always ``(Z/p)^e``;
  searched-- the other piece is a subgroup of ``H_*(C^P)``, and this file asks whether
             that piece can carry ``p^2``.  It builds equivariant two- and three-term
             complexes over ``Z[x]/(x^p - 1)``, keeps the ones whose *integral* homology
             is torsion-free, and looks for a ``p^2`` factor in the coinvariant type.

The detector gets a control: the same search with the torsion-free filter switched off
counts how often ``p^2`` appears at all, so a zero under the filter is a fact about the
filtered set and not a dead test.

Result of the recorded run: see ``run.log``.
"""

import importlib.util
import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-coinvariant-integral-20261211",):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))

import census as S  # noqa: E402
import integral as I  # noqa: E402


def circulant(coefficients, order):
    """The operator multiplication by ``sum coefficients[i] x^i`` on ``Z[x]/(x^p-1)``."""
    return [[coefficients[(row - column) % order] for column in range(order)]
            for row in range(order)]


def augmentation(coefficients):
    """The coinvariant of that operator is multiplication by the augmentation."""
    return sum(coefficients)


def flat(blocks):
    """Assemble a block matrix given as ``blocks[row][col]`` into one integer matrix."""
    rows = len(blocks)
    cols = len(blocks[0]) if rows else 0
    if not rows or not cols:
        return []
    height = len(blocks[0][0])
    width = len(blocks[0][0][0]) if blocks[0][0] else 0
    out = [[0] * (cols * width) for _ in range(rows * height)]
    for block_row in range(rows):
        for block_col in range(cols):
            block = blocks[block_row][block_col]
            for row in range(height):
                for column in range(width):
                    out[block_row * height + row][block_col * width + column] = block[row][column]
    return out


def flat_augmentation(blocks):
    """The same block matrix after applying the augmentation to every entry."""
    rows = len(blocks)
    cols = len(blocks[0])
    return [[augmentation(blocks[row][col]) for col in range(cols)] for row in range(rows)]


def type_of(count, diffs):
    """[[degree, free rank, invariant factors], ...] for a complex of free groups.

    diffs[j] is the differential d_(j+1), so for degree k the outgoing map is
    diffs[k-1] and the incoming one -- the one whose image the torsion is measured
    against -- is diffs[k].  Getting this shift wrong silently reports the homology of
    a complex shifted by one degree.
    """
    out = []
    for degree in range(len(count)):
        up = diffs[degree - 1] if degree >= 1 else []
        down = diffs[degree] if degree < len(diffs) else []
        up_rank = sum(1 for value in I.diagonal(I.smith(up)[0]) if value) if up else 0
        down_diag = I.diagonal(I.smith(down)[0]) if down else []
        down_rank = sum(1 for value in down_diag if value)
        divisors = [value for value in down_diag[:down_rank] if value > 1]
        out.append([degree, count[degree] - up_rank - down_rank, divisors])
    return out


def build(order, ranks, entries):
    """A complex over ``Z[x]/(x^p-1)`` with the given chain ranks and coefficients."""
    diffs, position = [], 0
    for degree in range(1, len(ranks)):
        height, width = ranks[degree - 1], ranks[degree]
        blocks = [[None] * width for _ in range(height)]
        for row in range(height):
            for column in range(width):
                blocks[row][column] = circulant(entries[position], order)
                position += 1
        diffs.append(flat(blocks))
    count = [rank * order for rank in ranks]
    return count, diffs


def coinvariant_differentials(order, ranks, entries):
    diffs, position = [], 0
    for degree in range(1, len(ranks)):
        height, width = ranks[degree - 1], ranks[degree]
        blocks = [[None] * width for _ in range(height)]
        for row in range(height):
            for column in range(width):
                blocks[row][column] = entries[position]
                position += 1
        diffs.append(flat_augmentation(blocks))
    return diffs


def examine(order, ranks, entries):
    count, diffs = build(order, ranks, entries)
    integral_type = type_of(count, diffs)
    coin_diffs = coinvariant_differentials(order, ranks, entries)
    cointype = type_of([rank for rank in ranks], coin_diffs)
    return integral_type, cointype


def has_torsion(integral_type):
    return any(factors for _degree, _rank, factors in integral_type)


def exponent_two(cointype, prime):
    return any(value % (prime * prime) == 0
               for _degree, _rank, factors in cointype for value in factors)


def trial(order, ranks, entries):
    """``(free_integral, p_squared)`` for one coefficient choice."""
    integral_type, cointype = examine(order, ranks, entries)
    return (not has_torsion(integral_type)), exponent_two(cointype, order)


def exhaustive(order, ranks):
    """Every coefficient choice in {-1, 0, 1} for the given shape."""
    slots = (len(ranks) - 1) * ranks[0] * 1
    slots = sum(ranks[degree - 1] * ranks[degree] for degree in range(1, len(ranks)))
    alphabet = list(itertools.product((-1, 0, 1), repeat=order))
    total = {"trials": 0, "free": 0, "free_and_square": 0, "square_any": 0,
             "witness": None}
    for choice in itertools.product(range(len(alphabet)), repeat=slots):
        entries = [alphabet[index] for index in choice]
        free, square = trial(order, ranks, entries)
        total["trials"] += 1
        total["free"] += int(free)
        total["square_any"] += int(square)
        if free and square:
            total["free_and_square"] += 1
            if total["witness"] is None:
                total["witness"] = entries
    return total


def random_search(order, ranks, trials, seed=102):
    generator = random.Random(seed)
    total = {"trials": 0, "free": 0, "free_and_square": 0, "square_any": 0,
             "witness": None}
    for _ in range(trials):
        entries = [tuple(generator.choice((-1, 0, 1)) for _ in range(order))
                   for _ in range(sum(ranks[d - 1] * ranks[d] for d in range(1, len(ranks))))]
        free, square = trial(order, ranks, entries)
        total["trials"] += 1
        total["free"] += int(free)
        total["square_any"] += int(square)
        if free and square:
            total["free_and_square"] += 1
            if total["witness"] is None:
                total["witness"] = entries
    return total


def control():
    """A case the detector must fire on, so a zero elsewhere is not a dead test.

    The block matrix [[3, 0], [1, 3]] has Smith form (1, 9), so its cokernel is Z/9.
    It is realised by the equivariant two-term complex with blocks [[N, 0], [1, N]],
    N = 1 + x + x^2.  Its integral homology is Z^2 and Z^2 + Z/3: torsion appears on
    the integral side as well, and that is the point -- the counterexample the filter
    excludes is exactly the one you can build.
    """
    entries = [(1, 1, 1), (0, 0, 0), (1, 0, 0), (1, 1, 1)]
    integral_type, cointype = examine(3, [2, 2], entries)
    return {"order": 3, "ranks": [2, 2],
            "integral_type": integral_type, "coinvariant_type": cointype,
            "integral_has_torsion": has_torsion(integral_type),
            "detector_fires": exponent_two(cointype, 3)}


def main():
    report = {"exhaustive": [], "random": []}
    report["control"] = control()
    print("control    integral=%s coinvariant=%s fires=%s"
          % (report["control"]["integral_type"], report["control"]["coinvariant_type"],
             report["control"]["detector_fires"]), flush=True)
    for order, ranks in ((3, [1, 1]), (3, [1, 2]), (3, [2, 1]), (5, [1, 1])):
        result = exhaustive(order, ranks)
        result["order"], result["ranks"] = order, ranks
        report["exhaustive"].append(result)
        print("exhaustive p=%d ranks=%s trials=%d free=%d square(any)=%d free&square=%d"
              % (order, ranks, result["trials"], result["free"], result["square_any"],
                 result["free_and_square"]), flush=True)
    for order, ranks, trials in ((3, [1, 1, 1], 600), (3, [2, 2], 600), (3, [1, 2, 1], 600),
                                 (5, [1, 1, 1], 400), (5, [2, 2], 400)):
        result = random_search(order, ranks, trials)
        result["order"], result["ranks"] = order, ranks
        report["random"].append(result)
        print("random     p=%d ranks=%s trials=%d free=%d square(any)=%d free&square=%d"
              % (order, ranks, result["trials"], result["free"], result["square_any"],
                 result["free_and_square"]), flush=True)
    with open(os.path.join(HERE, "output", "exponent.json"), "w") as handle:
        json.dump(report, handle, indent=1, sort_keys=True)
    free_and_square = sum(item["free_and_square"] for item in
                          report["exhaustive"] + report["random"])
    square_any = sum(item["square_any"] for item in report["exhaustive"] + report["random"])
    trials = sum(item["trials"] for item in report["exhaustive"] + report["random"])
    free = sum(item["free"] for item in report["exhaustive"] + report["random"])
    print("TOTAL trials=%d free=%d square(any)=%d free_and_square=%d"
          % (trials, free, square_any, free_and_square))


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    main()

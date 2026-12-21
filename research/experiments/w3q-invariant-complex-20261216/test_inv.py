"""Controls for round 105.

Every control has to be able to fail.  The two that matter most:

``test_summed_reading_is_the_reference_scaled`` states round 104's error as an exact
identity -- summing ``d(x_O)`` over the target orbit multiplies row ``W`` by ``|W|`` --
and checks it entry by entry, so both the claim and the correction are numeric.

``test_dead_orbit_has_no_invariant_chain`` decides the basis claim directly: the
orbit sum of a dead orbit is moved by a generator, while the stored coefficients of a
live orbit are fixed by every generator.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import inv  # noqa: E402

B = inv.B
I = inv.I


def build(name, subgroup):
    group = inv.C82.board_group(name)
    elements, n = group["elements"], group["n"]
    levels, m_levels = inv.M65.board_complexes(name)
    gens = None
    order = len(elements)
    for label, candidate, _sub in inv.roster(order, elements, n):
        if label == subgroup:
            gens = candidate
    if gens is None:
        raise unittest.SkipTest("%s has no %s" % (name, subgroup))
    return elements, n, m_levels, levels, gens


def summed_matrix(per, deg):
    """Sum ``d(x_O)`` over the whole target orbit, no target weighting.

    This multiplies row ``W`` by the signed coefficient sum of ``x_W``.
    """
    above, below = per[deg], per[deg - 1]
    live_below = {orbit: i for i, orbit in enumerate(below["live"])}
    matrix = [[0] * len(above["live"]) for _ in range(len(below["live"]))]
    for j, orbit in enumerate(above["live"]):
        for cell, weight in above["coeffs"][orbit].items():
            for face, face_sign in B.boundary(cell).items():
                target = below["index"][face]
                if below["dead"][target]:
                    raise AssertionError("summed reading met a dead orbit")
                matrix[live_below[target]][j] += weight * face_sign
    return matrix


def weighted_matrix(per, deg):
    """Round 104's ``invariant_differential``: sum over the target orbit weighting
    each face by the coefficient of the *target* invariant chain there.

    Since ``coeff**2 == 1``, the weights multiply the row by ``|W|``.
    """
    above, below = per[deg], per[deg - 1]
    live_below = {orbit: i for i, orbit in enumerate(below["live"])}
    matrix = [[0] * len(above["live"]) for _ in range(len(below["live"]))]
    for j, orbit in enumerate(above["live"]):
        for cell, weight in above["coeffs"][orbit].items():
            for face, face_sign in B.boundary(cell).items():
                target = below["index"][face]
                if below["dead"][target]:
                    continue
                matrix[live_below[target]][j] += (
                    weight * face_sign * below["coeffs"][target][face])
    return matrix


class ReadingTest(unittest.TestCase):
    """The summed reading is the reference reading with each row scaled."""

    def test_round104_reading_scales_rows_by_orbit_size(self):
        """The probe's inner sum, weighted by the target coefficients, is |W| times d^H."""
        elements, n, m_levels, levels, gens = build("doily", "Sylow2")
        record = B.blocks(m_levels, gens)
        per = record["per"]
        checked, big = 0, 0
        for deg in range(1, len(m_levels)):
            right = inv.invariant_matrix(per, deg)
            wrong = weighted_matrix(per, deg)
            sizes = [per[deg - 1]["sizes"][orbit] for orbit in per[deg - 1]["live"]]
            for i, size in enumerate(sizes):
                big += size > 1
                for j in range(len(right[i])):
                    self.assertEqual(wrong[i][j], size * right[i][j],
                                     "degree %d entry [%d][%d]" % (deg, i, j))
                    checked += 1
        self.assertGreater(checked, 0, "no entry was compared")
        self.assertGreater(big, 0, "no target orbit had size > 1, so the scaling "
                                   "was never exercised")

    def test_plain_orbit_sum_scales_rows_by_the_coefficient_sum(self):
        """Summing ``d(x_O)`` over the orbit, with no weighting, scales by sum(coeff)."""
        elements, n, m_levels, levels, gens = build("doily", "Sylow3")
        record = B.blocks(m_levels, gens)
        per = record["per"]
        checked, non_trivial = 0, 0
        for deg in range(1, len(m_levels)):
            right = inv.invariant_matrix(per, deg)
            wrong = summed_matrix(per, deg)
            sums = [sum(per[deg - 1]["coeffs"][orbit].values())
                    for orbit in per[deg - 1]["live"]]
            for i, scale in enumerate(sums):
                non_trivial += scale not in (0, 1)
                for j in range(len(right[i])):
                    self.assertEqual(wrong[i][j], scale * right[i][j],
                                     "degree %d entry [%d][%d]" % (deg, i, j))
                    checked += 1
        self.assertGreater(checked, 0, "no entry was compared")
        self.assertGreater(non_trivial, 0, "every coefficient sum was 0 or 1, so this "
                                          "reading was never told apart from d^H")

    def test_the_two_wrong_readings_differ_from_each_other(self):
        """``|W|`` and ``sum(coeff_W)`` are different row factors on real data."""
        elements, n, m_levels, levels, gens = build("doily", "Sylow2")
        record = B.blocks(m_levels, gens)
        per = record["per"]
        differ = 0
        for deg in range(1, len(m_levels)):
            sums = [sum(per[deg - 1]["coeffs"][orbit].values())
                    for orbit in per[deg - 1]["live"]]
            sizes = [per[deg - 1]["sizes"][orbit] for orbit in per[deg - 1]["live"]]
            differ += sum(1 for a, b in zip(sizes, sums) if a != b)
        self.assertGreater(differ, 0, "the two row factors coincided everywhere")

    def test_trivial_subgroup_is_the_plain_boundary(self):
        """With singleton orbits the invariant chain IS the cell, so d must agree."""
        elements, n, m_levels, levels, _gens = build("doily", "G")
        identity = [tuple(range(n))]
        record = B.blocks(m_levels, identity)
        self.assertFalse(any(record["dead_counts"]), "identity group has a dead orbit")
        for deg in range(1, len(m_levels)):
            matrix = inv.invariant_matrix(record["per"], deg)
            plain = inv.plain_boundary(record["per"], deg)
            self.assertEqual(matrix, plain, "degree %d" % deg)

    def test_reference_matches_the_validated_column_builder(self):
        """``blocks.invariant_columns`` builds the same object; over Z they must agree."""
        elements, n, m_levels, levels, gens = build("doily", "Sylow3")
        record = B.blocks(m_levels, gens)
        reference = inv.blocks_invariant(m_levels, gens, record)
        for deg in reference:
            self.assertEqual(reference[deg], inv.invariant_matrix(record["per"], deg),
                             "degree %d" % deg)


class DualityTest(unittest.TestCase):
    """Dead orbits carry no invariant chain; live ones do."""

    def check_invariance(self, chain, gens, n):
        for perm in gens:
            for cell, value in chain.items():
                image = B.shuffle(perm, cell)
                self.assertIn(image, chain, "chain left its support")
                self.assertEqual(chain[image], value * B.sign_of(perm, cell),
                                 "not invariant at cell %r" % (cell,))

    def test_dead_orbit_has_no_invariant_chain(self):
        elements, n, m_levels, levels, gens = build("doily", "G")
        record = B.blocks(m_levels, gens)
        checked_dead, checked_live = 0, 0
        for deg in range(len(m_levels)):
            per = record["per"][deg]
            for orbit, rep in enumerate(per["reps"]):
                if per["dead"][orbit]:
                    # the all-ones chain on the orbit, spread along the generators
                    orbit_sum = {rep: 1}
                    frontier = [rep]
                    while frontier:
                        cell = frontier.pop()
                        for perm in gens:
                            image = B.shuffle(perm, cell)
                            if image not in orbit_sum:
                                orbit_sum[image] = 1
                                frontier.append(image)
                    with self.assertRaises(AssertionError,
                                           msg="degree %d orbit %d" % (deg, orbit)):
                        self.check_invariance(orbit_sum, gens, n)
                    checked_dead += 1
                else:
                    self.check_invariance(per["coeffs"][orbit], gens, n)
                    checked_live += 1
        self.assertGreater(checked_dead, 0, "no dead orbit was exercised")
        self.assertGreater(checked_live, 0, "no live orbit was exercised")

    def test_dead_orbit_rank_is_zero(self):
        """A degree whose orbits are all dead contributes rank 0 to ``C^G``."""
        elements, n, m_levels, levels, gens = build("doily", "G")
        record = B.blocks(m_levels, gens)
        self.assertEqual(record["live_counts"][1], 0)
        self.assertGreater(record["dead_counts"][1], 0)


class HomologyTest(unittest.TestCase):
    """The computed invariant homology has to have content."""

    def test_doily_published_rows_reproduce(self):
        elements, n, m_levels, levels, gens_all = build("doily", "G")
        expected = {"Sylow2": [2, 4], "Sylow3": [3], "Sylow5": [5]}
        seen = {}
        for label in ("Sylow2", "Sylow3", "Sylow5"):
            _e, _n, m_levels, _l, gens = build("doily", label)
            record = B.blocks(m_levels, gens)
            matrices = {deg: inv.invariant_matrix(record["per"], deg)
                        for deg in range(1, len(m_levels))}
            rows = inv.homology(matrices, record["live_counts"])
            seen[label] = rows
            for degree, _rank, factors in rows:
                if factors:
                    self.assertEqual(factors, expected[label],
                                     "%s degree %d" % (label, degree))
        self.assertTrue(any(f for rows in seen.values() for _d, _r, f in rows),
                        "every doily row was free, so the gate is vacuous")

    def test_d_squared_vanishes(self):
        elements, n, m_levels, levels, gens = build("doily", "Sylow5")
        record = B.blocks(m_levels, gens)
        matrices = {deg: inv.invariant_matrix(record["per"], deg)
                    for deg in range(1, len(m_levels))}
        self.assertEqual(inv.d_squared_defect(matrices, record["live_counts"]), [])

    def test_express_rejects_an_impossible_image(self):
        """The degenerate kernel case must not silently accept a nonzero image."""
        self.assertEqual(inv.express([], []), [])
        self.assertEqual(inv.express([[1]], [[1]]), [[1]])
        with self.assertRaises(AssertionError):
            inv.express([], [[1]])
        with self.assertRaises(AssertionError):
            inv.express([[2]], [[1]])

    def test_express_solves(self):
        basis = [[1, 0], [0, 2], [1, 1]]
        image = [[3], [2], [4]]
        out = inv.express(basis, image)
        self.assertEqual(I.matmul(basis, out), image)

    def test_multiply_degenerate_shapes(self):
        self.assertEqual(inv.multiply([], [[1]]), [])
        self.assertEqual(inv.multiply([[1]], []), [])
        self.assertEqual(inv.multiply([[1, 2]], [[1], [1]]), [[3]])


class TinyActionTest(unittest.TestCase):
    """A dead orbit can have size one, so deadness is not about orbit size.

    ``C_2`` acts on the oriented triangle by swapping two vertices.  The edge ``(0,1)``
    is fixed *setwise* and one orbit long, but the swap reverses its orientation, so the
    invariant space on it is zero.  The corpus's large boards are slow, so the claim
    that "a dead orbit carries no invariant chain" is decided here by brute force.
    """

    PERM = {0: 1, 1: 0, 2: 2}
    CELLS = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]

    def image(self, cell):
        if not cell:
            return cell, 1
        moved = [self.PERM[v] for v in cell]
        order = sorted(range(len(moved)), key=lambda i: moved[i])
        sign = 1
        seen = [False] * len(order)
        for start in range(len(order)):
            if seen[start]:
                continue
            length, at = 0, start
            while not seen[at]:
                seen[at] = True
                at = order[at]
                length += 1
            if length % 2 == 0:
                sign = -sign
        return tuple(sorted(moved)), sign

    def orbits(self, cells):
        index = {cell: position for position, cell in enumerate(cells)}
        parent = list(range(len(cells)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for position, cell in enumerate(cells):
            moved, _sign = self.image(cell)
            a, b = find(position), find(index[moved])
            if a != b:
                parent[a] = b
        groups = {}
        for position in range(len(cells)):
            groups.setdefault(find(position), []).append(position)
        return list(groups.values())

    def fixed_dimension(self, cells, degree):
        """Dimension of the fixed lattice in one degree, by exact kernel."""
        here = [cell for cell in cells if len(cell) - 1 == degree]
        if not here:
            return 0, []
        index = {cell: position for position, cell in enumerate(here)}
        rows = []
        for position, cell in enumerate(here):
            moved, sign = self.image(cell)
            row = [0] * len(here)
            row[index[moved]] += sign
            row[position] -= 1
            rows.append(row)
        kernel = I.kernel_basis(rows)
        dimension = len(kernel[0]) if kernel and kernel[0] else 0
        return dimension, here

    def live_orbits(self, cells, degree):
        here = [cell for cell in cells if len(cell) - 1 == degree]
        live = []
        for group in self.orbits(here):
            orbit = [here[position] for position in group]
            # propagate coeff = 1 at a representative
            coeff = {orbit[0]: 1}
            conflict = False
            for _round in range(4):
                for cell in list(coeff):
                    moved, sign = self.image(cell)
                    want = coeff[cell] * sign
                    if moved in coeff:
                        if coeff[moved] != want:
                            conflict = True
                    else:
                        coeff[moved] = want
                if conflict:
                    break
            if not conflict:
                live.append((orbit, coeff))
        return live

    def test_edge_fixed_setwise_but_orientation_reversed_is_dead(self):
        moved, sign = self.image((0, 1))
        self.assertEqual(moved, (0, 1), "the edge is not fixed setwise")
        self.assertEqual(sign, -1, "the swap does not reverse the edge")
        live = self.live_orbits(self.CELLS, 1)
        self.assertNotIn([0, 1], [orbit for orbit, _c in live])
        self.assertEqual(len(live), 1, "expected one live edge orbit")

    def test_fixed_dimension_equals_the_number_of_live_orbits(self):
        dimensions = []
        for degree in range(3):
            dimension, _here = self.fixed_dimension(self.CELLS, degree)
            live = self.live_orbits(self.CELLS, degree)
            self.assertEqual(dimension, len(live),
                             "degree %d: fixed space %d vs live orbits %d"
                             % (degree, dimension, len(live)))
            dimensions.append((degree, dimension, len(live)))
        self.assertEqual(dimensions[1][1], 1, "degree 1 should be one dimensional")
        self.assertEqual(dimensions[2][1], 0, "the reversed face should be dead")

    def test_the_reversed_orbit_is_one_element_long(self):
        """Deadness is not a size effect: this dead orbit has a single cell."""
        live = self.live_orbits(self.CELLS, 1)
        edges = [cell for cell in self.CELLS if len(cell) - 1 == 1]
        dead = [orbit for orbit in self.orbits(edges)
                if orbit not in [[edges.index(cell) for cell in group]
                                 for group, _coeff in live]]
        self.assertTrue(any(len(group) == 1 for group in dead),
                        "no dead orbit of size one was produced")

    def test_a_coefficient_sum_of_two_occurs(self):
        """The live edge orbit has coefficient sum 2, i.e. not the reference reading."""
        live = self.live_orbits(self.CELLS, 1)
        sums = [sum(coeff.values()) for _orbit, coeff in live]
        self.assertIn(2, sums, "the two readings were not distinguished")


def det(matrix):
    """Determinant by Bareiss elimination, exact over the integers."""
    size = len(matrix)
    if size == 0:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for col in range(size - 1):
        if not work[col][col]:
            swap = next((row for row in range(col + 1, size) if work[row][col]), None)
            if swap is None:
                return 0
            work[col], work[swap] = work[swap], work[col]
            sign = -sign
        for row in range(col + 1, size):
            for j in range(col + 1, size):
                work[row][j] = (work[row][j] * work[col][col]
                                - work[row][col] * work[col][j]) // previous
        previous = work[col][col]
        for row in range(col + 1, size):
            work[row][col] = 0
    return sign * work[size - 1][size - 1]


if __name__ == "__main__":
    unittest.main()

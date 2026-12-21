"""Round 91 controls.

The important ones are the synthetic cones.  A hand-built block record is fed to two
engines that share no code: the block machinery of this round, and round 89's exact
integral Smith engine on the assembled ``[[A, 0], [B, E]]`` matrix.  The split theorem,
the mod-2 formula and the rank invariance are then checked against a *computed* ``H_*``
rather than against another prediction of the same theory.

Two traps are pinned deliberately, because this round walked into both:

*   ``(0, 0, 1)`` in ``Z^2 (+) Z/2`` is not zero, so a chain whose boundary is
    ``(0, 0, 1)`` is not a cycle -- the true kernel of ``d_1`` is the set of chains whose
    boundary lies in the modulus, which is larger than the set whose boundary vanishes
    coordinatewise.
*   a finite summand does not change a rank, so the bridge rank must not be subtracted
    from the free rank.  ``test_rank_is_unchanged_by_the_cone`` is the case that produced
    ``-1`` when it was.
"""

import importlib.util
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R82 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R65 = os.path.join(EXP, "cap-complex-morse-20261210")
R86 = os.path.join(EXP, "w3q-transfer-lattice-20261211")
R88 = os.path.join(EXP, "w3q-coinvariant-blocks-20261211")
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
for path in (R86, R88, R89, HERE):
    sys.path.insert(0, path)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar91u", os.path.join(R82, "capchar.py"))
M65 = _load("morse91u", os.path.join(R65, "morse.py"))
import blocks as B  # noqa: E402
import transfer as T  # noqa: E402
import integral as I  # noqa: E402
import cone as K  # noqa: E402


def record(live, dead, live_diff=None, bridge=None, dead_diff=None):
    """Assemble a block record from per-degree lists of sparse columns."""
    live_diff = live_diff or {}
    bridge = bridge or {}
    dead_diff = dead_diff or {}
    degrees = len(live)
    out = {"A": {}, "B": {}, "C": {}, "E": {}}
    for degree in range(1, degrees):
        out["A"][degree] = live_diff.get(degree, [])
        out["B"][degree] = bridge.get(degree, [])
        out["E"][degree] = dead_diff.get(degree, [])
        out["C"][degree] = [{} for _ in range(dead[degree])]
    out["live_counts"] = live
    out["dead_counts"] = dead
    out["all_counts"] = [a + b for a, b in zip(live, dead)]
    return out


def exact_homology(rec):
    count, diffs = I.chain_matrices(rec)
    return I.homology_from(count, diffs, rec["live_counts"], rec["dead_counts"])


def canonical(rows):
    return [[row[0], row[1], K.canonical_factors([v for v in row[2] if v > 1])]
            for row in rows]


def dense_rank_f2(columns, n_rows):
    grid = [[0] * len(columns) for _ in range(n_rows)]
    for index, column in enumerate(columns):
        for row, value in column.items():
            grid[row][index] = value % 2
    rank, pivot = 0, 0
    for col in range(len(columns)):
        found = None
        for row in range(pivot, n_rows):
            if grid[row][col]:
                found = row
                break
        if found is None:
            continue
        grid[pivot], grid[found] = grid[found], grid[pivot]
        for row in range(n_rows):
            if row != pivot and grid[row][col]:
                grid[row] = [a ^ b for a, b in zip(grid[row], grid[pivot])]
        pivot += 1
        rank += 1
    return rank


def dense_betti_f2(rec):
    """``dim H_k(;F_2)`` of the assembled complex, by dense elimination."""
    count, diffs = I.chain_matrices(rec)
    out = []
    for degree in range(len(count)):
        columns = []
        if count[degree]:
            columns = [{(row): diffs[degree][row][col] % 2 for row in range(len(diffs[degree]))}
                       for col in range(count[degree])]
        kernel = count[degree] - dense_rank_f2(columns, len(diffs[degree])) if columns else count[degree]
        image = 0
        if degree + 1 < len(count) and count[degree + 1]:
            above = [{(row): diffs[degree + 1][row][col] % 2
                      for row in range(len(diffs[degree + 1]))}
                     for col in range(count[degree + 1])]
            image = dense_rank_f2(above, len(diffs[degree + 1]))
        out.append(kernel - image)
    return out


class TestArithmetic(unittest.TestCase):
    def test_canonical_factors(self):
        self.assertEqual(K.canonical_factors([2, 3]), [6])
        self.assertEqual(K.canonical_factors([2, 18]), [2, 18])
        self.assertEqual(K.canonical_factors([4, 2]), [2, 4])
        self.assertEqual(K.canonical_factors([3, 3, 2]), [3, 6])
        self.assertEqual(K.canonical_factors([2, 2, 2]), [2, 2, 2])
        self.assertEqual(K.canonical_factors([]), [])
        self.assertEqual(K.canonical_factors([9, 2, 5]), [90])
        self.assertEqual(K.canonical_factors([6, 6]), [6, 6])
        self.assertEqual(K.canonical_factors([1, 2]), [2])

    def test_prime_parts(self):
        self.assertEqual(K.prime_parts(12), {2: 4, 3: 3})
        self.assertEqual(K.prime_parts(1), {})
        self.assertEqual(K.prime_parts(97), {97: 97})
        self.assertEqual(K.prime_parts(2 * 49), {2: 2, 7: 49})

    def test_two_part_order_and_odd_part(self):
        self.assertEqual(K.two_part_order([4, 3]), 4)
        self.assertEqual(K.two_part_order([3, 5]), 1)
        self.assertEqual(K.odd_part_factors([4, 3]), [3])
        self.assertEqual(K.odd_part_factors([6]), [3])
        self.assertEqual(K.highest_two_power([2, 8, 3]), 8)
        self.assertEqual(K.highest_two_power([]), 1)

    def test_divides_torsion(self):
        self.assertTrue(K.divides_torsion([], [4]))
        self.assertTrue(K.divides_torsion([2], [2, 4]))
        self.assertFalse(K.divides_torsion([4], [2]))
        self.assertFalse(K.divides_torsion([2, 2, 2], [4]))
        self.assertFalse(K.divides_torsion([12], [2, 2, 2]))


class TestF2(unittest.TestCase):
    def test_rank_against_dense(self):
        rng = random.Random(20261211)
        for _trial in range(200):
            n_rows = rng.randint(1, 9)
            n_cols = rng.randint(1, 9)
            columns = [{row: 1 for row in range(n_rows) if rng.random() < 0.4}
                       for _col in range(n_cols)]
            self.assertEqual(K.rank_f2(K.masks(columns, n_rows)),
                             dense_rank_f2(columns, n_rows))

    def test_kernel_annihilates(self):
        rng = random.Random(7)
        for _trial in range(100):
            n_rows = rng.randint(1, 8)
            n_cols = rng.randint(1, 8)
            columns = [{row: 1 for row in range(n_rows) if rng.random() < 0.45}
                       for _col in range(n_cols)]
            bits = K.masks(columns, n_rows)
            kernel = K.kernel_f2(bits)
            for combo in kernel:
                self.assertEqual(K.combine(bits, combo), 0)
            self.assertEqual(len(kernel), n_cols - dense_rank_f2(columns, n_rows))

    def test_span_membership(self):
        columns = K.masks([{0: 1, 2: 1}, {1: 1}], 3)
        self.assertTrue(K.in_span(columns, 0b101))
        self.assertFalse(K.in_span(columns, 0b001))
        self.assertEqual(K.span_contains_all(columns, [0b101, 0b010, 0b011]),
                         [True, True, False])


class TestConeSplit(unittest.TestCase):
    """Synthetic cones, checked against round 89's exact engine."""

    def test_trivial_cone_split(self):
        """``B = 0``: ``H_*(C_H) = H_*(L) (+) H_*(D)``, both halves nontrivial."""
        rec = record([1, 1], [1, 0], live_diff={1: [{0: 2}]}, bridge={1: [{}]})
        self.assertEqual(K.dead_homology(rec)[0], [1, 0])
        self.assertTrue(all(item["vanishes"] for item in K.bridge_on_homology(rec)))
        self.assertEqual(canonical(exact_homology(rec)), [[0, 0, [2, 2]], [1, 0, []]])
        predicted = K.split_prediction([[0, 0, [2]], [1, 0, []]], [1, 0])
        self.assertEqual(canonical(predicted), [[0, 0, [2, 2]], [1, 0, []]])

    def test_nonzero_bridge_null_on_homology(self):
        """``B != 0`` at chain level but ``b_* = 0``: the cone still splits."""
        rec = record([1, 1, 1], [1, 1, 0], live_diff={1: [{}], 2: [{}]},
                     bridge={1: [{0: 1}], 2: [{}]}, dead_diff={1: [{0: 1}]})
        self.assertEqual(rec["B"][1], [{0: 1}])
        self.assertTrue(all(item["vanishes"] for item in K.bridge_on_homology(rec)))
        self.assertEqual(canonical(exact_homology(rec)),
                         [[0, 1, []], [1, 1, []], [2, 1, []]])
        predicted = K.split_prediction([[0, 1, []], [1, 1, []], [2, 1, []]], [0, 0, 0])
        self.assertEqual(canonical(predicted), canonical(exact_homology(rec)))

    def test_bridge_nonzero_on_homology_breaks_the_split(self):
        """``b_* != 0``: the split prediction must fail, so the gate has teeth."""
        rec = record([2, 1], [1, 0], live_diff={1: [{}]}, bridge={1: [{0: 1}]})
        self.assertFalse(all(item["vanishes"] for item in K.bridge_on_homology(rec)))
        actual = canonical(exact_homology(rec))
        predicted = canonical(K.split_prediction([[0, 2, []], [1, 1, []]], [1, 0]))
        self.assertNotEqual(actual, predicted)

    def test_rank_is_unchanged_by_the_cone(self):
        """A finite summand does not move a rank, and ``free - r_k`` is refuted by the data.

        The chain ``1`` in ``C_H,1 = Z`` has ``d_1(1) = (0, 0, 1)`` in ``Z^2 (+) Z/2``,
        which is *not* zero but *is* killed by 2, so the kernel is ``2Z``, of rank one:
        ``rank H_1(C_H) = rank H_1(L) = 1`` even though ``r_1 = 1``.  The wrong formula
        would say ``1 - 1 = 0``, and the exact engine says ``1``.
        """
        rec = record([2, 1], [1, 0], live_diff={1: [{}]}, bridge={1: [{0: 1}]})
        ranks = {item["degree"]: item["rank_of_image"]
                 for item in K.bridge_on_homology(rec)}
        self.assertEqual(ranks[1], 1)
        actual = exact_homology(rec)
        self.assertEqual([row[1] for row in actual], [2, 1])
        predicted = K.cone_prediction([[0, 2, []], [1, 1, []]], [1, 0], ranks, [0, 0, 0])
        self.assertEqual([item["rank"] for item in predicted], [2, 1])
        self.assertNotEqual(predicted[1]["rank"] - ranks[1], actual[1][1])

    def test_dead_complex_homology_hand(self):
        """``E: Z/2 -> Z/2`` an isomorphism kills ``H_*(D)``; the zero map does not."""
        killing = record([1, 1], [1, 1], live_diff={1: [{}]}, bridge={1: [{}]},
                         dead_diff={1: [{0: 1}]})
        self.assertEqual(K.dead_homology(killing)[0], [0, 0])
        formal = record([1, 1], [1, 2], live_diff={1: [{}]}, bridge={1: [{}]},
                        dead_diff={1: [{}, {}]})
        self.assertEqual(K.dead_homology(formal)[0], [1, 2])

    def mod2_matches(self, rec, live_homology):
        dead_dim, _ = K.dead_homology(rec)
        bridge = K.bridge_on_homology(rec)
        ranks = {item["degree"]: item["rank_of_image"] for item in bridge}
        prediction = K.cone_prediction(live_homology, dead_dim, ranks,
                                       K.live_f2_dimensions(rec))
        self.assertEqual([item["predicted_f2"] for item in prediction],
                         dense_betti_f2(rec))
        return ranks

    def test_mod2_layer_zero_bridge(self):
        """The mod-2 formula with ``r_k = 0`` throughout."""
        rec = record([1, 1], [1, 1], live_diff={1: [{0: 3}]}, bridge={1: [{0: 1}]},
                     dead_diff={1: [{0: 1}]})
        ranks = self.mod2_matches(rec, [[0, 0, []], [1, 0, []]])
        self.assertEqual(set(ranks.values()), {0})

    def test_mod2_layer_nonzero_bridge(self):
        """The mod-2 formula with a nonzero bridge rank, which is the load-bearing case.

        ``H_1(L; F_2)`` is one-dimensional, the bridge sends its generator to the nonzero
        class of ``H_0(D) = Z/2``, so ``r_1 = 1`` and the two correction terms cancel the
        two summands.  A test suite with only ``r_k = 0`` would never exercise them.
        """
        rec = record([2, 1], [1, 0], live_diff={1: [{}]}, bridge={1: [{0: 1}]})
        ranks = self.mod2_matches(rec, [[0, 2, []], [1, 1, []]])
        self.assertEqual(ranks[1], 1)

    def test_embedding_check_has_teeth(self):
        """The necessary conditions on fabricated types, in both directions.

        ``embedding_check`` is only ever called with a real ``H_*(C_H)``, so the teeth are
        tested on types directly: ``Z/2`` sits inside ``Z/4`` and inside ``(Z/2)^2``, and
        ``Z/4`` does not sit inside ``Z/2``.  Comparing a vector with itself would pass
        without exercising anything.
        """
        self.assertTrue(K.divides_torsion([2], [4]))
        self.assertTrue(K.divides_torsion([2], [2, 2]))
        self.assertFalse(K.divides_torsion([4], [2]))
        self.assertFalse(K.divides_torsion([2, 2, 2], [4]))
        live = [[0, 1, [2]], [1, 0, []]]
        smaller = [[0, 1, [2]], [1, 0, []]]
        larger = [[0, 1, [4]], [1, 0, []]]
        self.assertTrue(all(item["embeds"] for item in
                            K.embedding_check([0, 0], live, smaller)))
        live_big = [[0, 1, [2]], [1, 0, []]]
        self.assertFalse(all(item["embeds"] for item in
                             K.embedding_check([0, 0], live_big, larger)))


class TestBoards(unittest.TestCase):
    def test_doily_trivial_subgroup_has_no_dead_complex(self):
        """The trivial subgroup must produce ``D = 0`` and a vanishing bridge."""
        group = C82.board_group("doily")
        levels, _m = M65.board_complexes("doily")
        rec = B.blocks(levels, [tuple(range(group["n"]))])
        self.assertFalse(any(rec["dead_counts"]))
        self.assertEqual(K.dead_homology(rec)[0], [0] * len(levels))
        self.assertTrue(all(item["vanishes"] for item in K.bridge_on_homology(rec)))

    def test_doily_sylow2_has_a_dead_complex(self):
        """A nontrivial Sylow subgroup must produce dead orbits and a real ``H_*(D)``."""
        group = C82.board_group("doily")
        levels, _m = M65.board_complexes("doily")
        elements, n = group["elements"], group["n"]
        found = T.sylow_subgroup(elements, n, 2)
        rec = B.blocks(levels, T.generators_for(found["elements"], n))
        self.assertTrue(any(rec["dead_counts"]))
        dead_dim, details = K.dead_homology(rec)
        self.assertEqual(sum(dead_dim), 4)
        self.assertEqual(dead_dim[2], 4)
        self.assertTrue(all(detail["dim_homology"] >= 0 for detail in details))


if __name__ == "__main__":
    unittest.main()

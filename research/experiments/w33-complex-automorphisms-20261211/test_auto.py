"""Tests for the automorphism engine.

The point of the suite is not coverage but falsification.  The engine claims
|Aut| exactly, so the tests are built to make it wrong if they can:

  * random complexes compared against brute force over all of S_n -- refinement
    that is unsound makes the group too small and this catches it immediately;
  * the controls with a textbook group, two of which are not flag complexes, so
    a graph-only relabelling would fail;
  * closure(witnesses) must have order exactly the product of orbit sizes, and
    every element of that closure must pass is_automorphism;
  * a cap on the search must raise rather than report 'not an automorphism'.
"""

import itertools
import random
import unittest

import auto
import controls


def brute_aut(n, faces):
    """|Aut| by trying all n! permutations.  Only usable for n <= 7."""
    face_set = set(faces)
    count = 0
    for perm in itertools.permutations(range(n)):
        images = set()
        for face in face_set:
            images.add(frozenset(perm[v] for v in face))
        if images == face_set:
            count += 1
    return count


def random_complex(rng, n):
    """A random simplicial complex on n vertices, closed downwards."""
    faces = {frozenset((i,)) for i in range(n)}
    for size in range(2, n + 1):
        for combo in itertools.combinations(range(n), size):
            if rng.random() < 0.35:
                face = frozenset(combo)
                faces.add(face)
                for k in range(1, size):
                    for sub in itertools.combinations(sorted(face), k):
                        faces.add(frozenset(sub))
    return faces


class TestControls(unittest.TestCase):
    def test_textbook_groups(self):
        for name, (n, faces), want, why in controls.controls():
            with self.subTest(name=name):
                c = auto.Complex(n, faces, name)
                order, witnesses, levels = c.aut_order()
                self.assertEqual(order, want, "%s: %s" % (name, why))
                group = auto.closure(witnesses, n)
                self.assertEqual(len(group), order,
                                 "%s: witnesses generate a group of the wrong order" % name)
                for g in group:
                    self.assertTrue(c.is_automorphism(g),
                                    "%s: witness closure left the automorphism group" % name)

    def test_nonflag_complexes_are_not_flag_determined(self):
        # The boundary of the tetrahedron has 1-skeleton K_4, whose flag complex
        # is the solid simplex with |Aut| = 24 -- the same number, so use the
        # 4-simplex boundary instead: 1-skeleton K_5 flags to the solid simplex,
        # also |Aut| = 120.  Both agree, so the discriminating check is that the
        # *face counts* differ, which is what a graph-only engine would miss.
        solid = auto.Complex(*controls.simplex(5))
        hollow = auto.Complex(*controls.simplex_boundary(5))
        self.assertEqual(solid.f, [1, 5, 10, 10, 5, 1])
        self.assertEqual(hollow.f, [1, 5, 10, 10, 5])
        self.assertEqual(solid.aut_order()[0], hollow.aut_order()[0])


class TestAgainstBruteForce(unittest.TestCase):
    def test_random_complexes_n6(self):
        rng = random.Random(20261211)
        for trial in range(120):
            faces = random_complex(rng, 6)
            c = auto.Complex(6, faces)
            got = c.aut_order()[0]
            want = brute_aut(6, faces)
            self.assertEqual(got, want, "trial %d faces=%s" % (trial, sorted(map(sorted, faces))))

    def test_random_complexes_n7(self):
        rng = random.Random(78)
        for trial in range(30):
            faces = random_complex(rng, 7)
            c = auto.Complex(7, faces)
            got = c.aut_order()[0]
            want = brute_aut(7, faces)
            self.assertEqual(got, want, "trial %d" % trial)

    def test_asymmetric_example(self):
        # The engine must be able to return 1, and asymmetric graphs on 6
        # vertices exist; find one by brute force rather than trusting memory
        # (the obvious candidate, a 5-edge path plus a chord, has a reflection).
        rng = random.Random(11)
        pairs = list(itertools.combinations(range(6), 2))
        found = None
        for _ in range(400):
            edges = rng.sample(pairs, 6)
            faces = [frozenset((i,)) for i in range(6)] + [frozenset(e) for e in edges]
            if brute_aut(6, faces) == 1:
                found = faces
                break
        self.assertIsNotNone(found, "no asymmetric graph on 6 vertices found")
        c = auto.Complex(6, found)
        self.assertEqual(c.aut_order()[0], 1)
        self.assertEqual(c.orbits([tuple(range(6))]), [[0], [1], [2], [3], [4], [5]])


class TestMechanism(unittest.TestCase):
    def test_refinement_never_merges(self):
        rng = random.Random(5)
        for _ in range(20):
            faces = random_complex(rng, 6)
            c = auto.Complex(6, faces)
            colours = [0] * 6
            # Give two vertices distinct colours; refinement must keep them apart.
            colours[0], colours[1] = 1, 2
            out, _ = c.refine(colours)
            self.assertNotEqual(out[0], out[1])

    def test_is_automorphism_rejects_a_swap(self):
        c = auto.Complex(*controls.simplex_boundary(4))
        bad = (1, 0, 2, 3)
        self.assertTrue(c.is_automorphism(bad))
        c2 = auto.Complex(*controls.cycle(5))
        self.assertFalse(c2.is_automorphism((0, 2, 1, 3, 4)))

    def test_conflicting_constraints_raise(self):
        c = auto.Complex(*controls.cycle(5))
        with self.assertRaises(ValueError):
            c.find_aut([(0, 1), (0, 2)])

    def test_constraint_is_honoured(self):
        c = auto.Complex(*controls.cycle(5))
        perm = c.find_aut([(0, 2)])
        self.assertIsNotNone(perm)
        self.assertEqual(perm[0], 2)
        self.assertTrue(c.is_automorphism(perm))

    def test_impossible_constraint_returns_none(self):
        # In the 5-cycle an automorphism cannot fix 0 and send 1 to 2.
        c = auto.Complex(*controls.cycle(5))
        self.assertIsNone(c.find_aut([(0, 0), (1, 2)]))

    def test_search_cap_raises(self):
        c = auto.Complex(*controls.cross_polytope(5))
        with self.assertRaises(RuntimeError):
            c.find_aut([], node_cap=1)

    def test_orbits_on_faces_count(self):
        c = auto.Complex(*controls.cross_polytope(4))
        order, witnesses, _ = c.aut_order()
        group = auto.closure(witnesses, c.n)
        gens = list(group)[:6]
        for size in (0, 1, 4):
            orbits = c.orbits_on_faces(gens, size)
            total = sum(len(o) for o in orbits)
            self.assertEqual(total, len(c.by_size.get(size, ())))
            for o in orbits:
                self.assertEqual({auto.popcount(m) for m in o}, {size})


if __name__ == "__main__":
    unittest.main()

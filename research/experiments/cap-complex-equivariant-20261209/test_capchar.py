"""Tests for round 63.  Every non-trivial claim gets an independent oracle.

Run:  python -m unittest -v test_capchar
"""

import itertools
import json
import os
import random
import unittest

import capchar as K


def brute_cap_polynomial(adj, n, perm):
    """Polynomial of invariant caps, by scanning every subset."""
    out = [0] * (n + 1)
    for mask in range(1 << n):
        if K.apply_mask(perm, mask) != mask:
            continue
        ok = True
        bits = [i for i in range(n) if (mask >> i) & 1]
        for a, b in itertools.combinations(bits, 2):
            if (adj[a] >> b) & 1:
                ok = False
                break
        if ok:
            out[len(bits)] += 1
    return out


def brute_signed_sum(adj, n, perm):
    """F(g) = sum over invariant caps of (-1)^(number of <g>-orbits), by scan."""
    total = 0
    for mask in range(1 << n):
        if K.apply_mask(perm, mask) != mask:
            continue
        bits = [i for i in range(n) if (mask >> i) & 1]
        if any((adj[a] >> b) & 1 for a, b in itertools.combinations(bits, 2)):
            continue
        seen, orbits = set(), 0
        for p in bits:
            if p in seen:
                continue
            orbits += 1
            j = p
            while j not in seen:
                seen.add(j)
                j = perm[j]
        total += (-1) ** orbits
    return total


def doily():
    b = K.board("doily")
    maxcaps = sorted(K.L.maximum_layer(b)[0])
    levels, _ = K.C62.cap_levels(b)
    return b, maxcaps, levels


class TestPermutationPrimitives(unittest.TestCase):
    def test_apply_mask_and_orbits(self):
        perm = (2, 0, 1)
        self.assertEqual(K.apply_mask(perm, 0b101), 0b110)
        self.assertEqual(K.apply_mask(perm, 0), 0)
        self.assertEqual(sorted(map(sorted, K.orbit_list(perm, 3))),
                         [[0, 1, 2]])
        self.assertEqual(K.inverse((2, 0, 1)), (1, 2, 0))
        self.assertEqual(K.compose((2, 0, 1), K.inverse((2, 0, 1))), (0, 1, 2))

    def test_cycle_type(self):
        self.assertEqual(K.cycle_type((0, 1, 2, 3)), (1, 1, 1, 1))
        self.assertEqual(K.cycle_type((1, 0, 2, 3)), (2, 1, 1))
        self.assertEqual(K.cycle_type((1, 2, 0, 3)), (3, 1))
        self.assertEqual(K.cycle_type((1, 2, 3, 0)), (4,))

    def test_class_size_formula(self):
        classes = list(K.partitions(6))
        self.assertEqual(len(classes), 11)
        self.assertEqual(sum(K.class_size(mu) for mu in classes), 720)
        self.assertEqual(K.class_size((2, 1, 1, 1, 1)), 15)
        self.assertEqual(K.class_size((6,)), 120)
        self.assertEqual(K.class_size((1, 1, 1, 1, 1, 1)), 1)


class TestS6Characters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table, cls.classes = K.s6_table()

    def test_dimensions_and_square_sum(self):
        dims = [self.table[lam][(1,) * 6] for lam in self.classes]
        self.assertEqual(sorted(dims), [1, 1, 5, 5, 5, 5, 9, 9, 10, 10, 16])
        self.assertEqual(sum(d * d for d in dims), 720)

    def test_row_orthogonality(self):
        for a in self.classes:
            for b in self.classes:
                ip = sum(K.class_size(mu) * self.table[a][mu] * self.table[b][mu]
                         for mu in self.classes) // 720
                self.assertEqual(ip, 1 if a == b else 0, (a, b))

    def test_trivial_and_sign(self):
        for mu in self.classes:
            self.assertEqual(self.table[(6,)][mu], 1)
        self.assertEqual(self.table[(1,) * 6][(2, 1, 1, 1, 1)], -1)
        self.assertEqual(self.table[(1,) * 6][(3, 1, 1, 1)], 1)

    def test_sign_twist_is_conjugation(self):
        def conjugate(lam):
            return tuple(sorted((p for p in range(1, 7)
                                 if p not in lam), reverse=True))[:0] or \
                conjugate_partition(lam)

        def conjugate_partition(lam):
            return tuple(sum(1 for p in lam if p >= j) for j in range(1, lam[0] + 1))

        for lam in self.classes:
            mu = conjugate_partition(lam)
            for ct in self.classes:
                twisted = self.table[lam][ct] * self.table[(1,) * 6][ct]
                self.assertEqual(twisted, self.table[mu][ct], (lam, ct))

    def test_transposition_values(self):
        self.assertEqual(self.table[(4, 2)][(2, 1, 1, 1, 1)], 3)
        self.assertEqual(self.table[(4, 1, 1)][(2, 1, 1, 1, 1)], 2)
        self.assertEqual(self.table[(3, 1, 1, 1)][(2, 1, 1, 1, 1)], -2)


class TestCountingMachine(unittest.TestCase):
    def test_independent_poly_against_brute_force(self):
        rng = random.Random(20261209)
        for _ in range(40):
            n = rng.randint(1, 9)
            adj = [0] * n
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.45:
                        adj[i] |= 1 << j
                        adj[j] |= 1 << i
            weights = [1 + rng.randint(0, 2) for _ in range(n)]
            qadj = adj[:]
            poly = K.independent_poly(weights, qadj)
            want = [0] * (sum(weights) + 1)
            for mask in range(1 << n):
                bits = [i for i in range(n) if (mask >> i) & 1]
                if any((adj[a] >> b) & 1 for a, b in itertools.combinations(bits, 2)):
                    continue
                want[sum(weights[i] for i in bits)] += 1
            self.assertEqual(list(poly), want[:len(poly)])
            self.assertEqual(want[len(poly):], [0] * (len(want) - len(poly)))

    def test_invariant_cap_polynomial_against_brute_force(self):
        b, _, _ = doily()
        n, adj = b["n"], b["adj"]
        pairs, raw = K.doily_model()
        for sig in [(0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5), (1, 2, 0, 3, 4, 5),
                    (1, 0, 3, 2, 4, 5)]:
            g = [p for p, s in raw if s == sig][0]
            mine = list(K.invariant_cap_poly(g, adj, n))
            want = brute_cap_polynomial(adj, n, g)
            self.assertEqual(mine, want[:len(mine)], sig)
            self.assertEqual(want[len(mine):], [0] * (len(want) - len(mine)), sig)

    def test_signed_orbit_sum_against_brute_force(self):
        b, _, _ = doily()
        n, adj = b["n"], b["adj"]
        pairs, raw = K.doily_model()
        for sig in [(0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5), (1, 2, 0, 3, 4, 5),
                    (1, 2, 0, 4, 5, 3), (1, 2, 3, 4, 5, 0), (0, 2, 3, 4, 1, 5)]:
            g = [p for p, s in raw if s == sig][0]
            self.assertEqual(K.signed_orbit_sum(g, adj, n),
                             brute_signed_sum(adj, n, g), sig)

    def test_signed_orbit_sum_at_identity_is_euler_minus_one(self):
        b, _, levels = doily()
        n, adj = b["n"], b["adj"]
        spectrum = [len(level) for level in levels]
        chi = sum((-1) ** (k - 1) * f for k, f in enumerate(spectrum, start=1))
        F = K.signed_orbit_sum(K.identity(n), adj, n)
        self.assertEqual(-F, chi - 1)

    def test_m_signed_orbit_sum_against_brute_force(self):
        b, maxcaps, _ = doily()
        n, adj, alpha = b["n"], b["adj"], b["alpha"]
        faces = sorted(set().union(*[set(l) for l in
                                     K.C62.subcomplex_generated(maxcaps, alpha)]))
        pairs, raw = K.doily_model()
        for sig in [(0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5), (1, 2, 0, 4, 5, 3),
                    (1, 2, 3, 4, 5, 0), (0, 2, 3, 4, 1, 5)]:
            g = [p for p, s in raw if s == sig][0]
            want = 0
            for face in faces:
                if K.apply_mask(g, face) != face:
                    continue
                bits = [i for i in range(n) if (face >> i) & 1]
                seen, orbits = set(), 0
                for p in bits:
                    if p in seen:
                        continue
                    orbits += 1
                    j = p
                    while j not in seen:
                        seen.add(j)
                        j = g[j]
                want += (-1) ** orbits
            mine = K.m_signed_orbit_sum(g, maxcaps, adj, n)[0]
            self.assertEqual(mine, want + 1, sig)   # +1 for the empty cap

    def test_group_closure_and_conjugacy_classes(self):
        b, _, _ = doily()
        n = b["n"]
        elems = K.board_group("doily")["elements"]
        gens = K.generators_for(elems, n)
        self.assertEqual(K.closure(gens, n), set(elems))
        classes = K.conjugacy_classes(elems, gens, n)
        self.assertEqual(sum(len(c) for c in classes), 720)
        # brute-force conjugation closure by the whole group
        index = {p: i for i, p in enumerate(elems)}
        for cls in classes:
            g = elems[cls[0]]
            orbit = set()
            for s in elems:
                orbit.add(index[K.compose(s, K.compose(g, K.inverse(s)))])
            self.assertEqual(orbit, set(cls))


class TestDoilyModules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload, cls.raw = K.analyse("doily")
        cls.table, cls.classes = K.s6_table()
        cls.labels = [K.cycle_type(cls.raw["model6"][g]) for g in cls.raw["reps"]]

    def test_betti_and_spectrum_gates(self):
        self.assertEqual(self.payload["spectrum"], K.EXPECTED_SPECTRUM["doily"])
        self.assertEqual(self.payload["delta"]["betti"], [1, 0, 10, 0, 0])
        self.assertEqual(self.payload["maxcap"]["betti"], [1, 10, 0, 0, 0])

    def test_h2_delta_is_sign_twisted_h1(self):
        psi_delta = dict(zip(self.labels, self.payload["delta"]["psi"]))
        psi_maxcap = dict(zip(self.labels, self.payload["maxcap"]["psi"]))
        h1 = {lab: -v for lab, v in psi_maxcap.items()}
        dec = {k: v for k, v in K.decompose_s6(h1, self.classes, self.table).items() if v}
        self.assertEqual(dec, {(4, 1, 1): 1})
        dec_d = {k: v for k, v in K.decompose_s6(psi_delta, self.classes,
                                                 self.table).items() if v}
        self.assertEqual(dec_d, {(3, 1, 1, 1): 1})
        sign = {lab: self.table[(1,) * 6][lab] for lab in self.labels}
        self.assertEqual({lab: h1[lab] * sign[lab] for lab in self.labels}, psi_delta)

    def test_nerve_character_equals_maxcap_on_every_element(self):
        faces = K.nerve_faces(self.raw["maxcaps"])
        self.assertEqual(len([f for f in faces if len(f) == 2]), 15)
        self.assertFalse([f for f in faces if len(f) > 2])
        for g in self.raw["elems"]:
            poly, counts = K.m_signed_orbit_sum(g, self.raw["maxcaps"],
                                                self.raw["adj"], self.raw["n"])
            self.assertEqual(K.nerve_psi(g, self.raw["maxcaps"], self.raw["n"], faces),
                             -poly)

    def test_ovoids_meet_once(self):
        maxcaps = self.raw["maxcaps"]
        for a, b in itertools.combinations(maxcaps, 2):
            self.assertEqual((a & b).bit_count(), 1)

    def test_unsigned_count_is_not_the_character(self):
        """The trap: counting invariant faces without the orientation sign.

        The unsigned sum agrees at the identity and differs elsewhere, so it is
        a class function that is not the character of any virtual module.
        """
        unsigned_d = [K.chi(p) - 1 for p in self.payload["delta"]["fixed_faces_by_size"]]
        signed_d = self.payload["delta"]["psi"]
        self.assertEqual(unsigned_d[0], signed_d[0])
        self.assertNotEqual(unsigned_d, signed_d)

        # On M the two happen to agree on this board -- which is exactly why
        # the first pass survived: the trap is invisible at the identity and, on
        # the doily's M, at every class.  Recorded rather than asserted away.
        unsigned_m = [K.chi(p) - 1 for p in self.payload["maxcap"]["fixed_faces_by_size"]]
        self.assertEqual(unsigned_m, self.payload["maxcap"]["psi"])

    def test_class_function_spot_check(self):
        for ci, cls in enumerate(self.raw["classes"]):
            for e in cls[1:]:
                g = self.raw["elems"][e]
                self.assertEqual(-K.signed_orbit_sum(g, self.raw["adj"], self.raw["n"]),
                                 self.payload["delta"]["psi"][ci])


class TestLinearAlgebraRoute(unittest.TestCase):
    """The exact chain-level route, with its orientation signs."""

    def test_homology_trace_matches_the_character(self):
        import verify_trace as V
        b, maxcaps, _ = doily()
        n = b["n"]
        levels = K.C62.subcomplex_generated(maxcaps, b["alpha"])
        index = [{f: i for i, f in enumerate(level)} for level in levels]
        delta_levels, _ = K.C62.cap_levels(b)
        payload, raw = K.analyse("doily")
        labels = [K.cycle_type(raw["model6"][g]) for g in raw["reps"]]
        psi_d = dict(zip(labels, payload["delta"]["psi"]))
        psi_m = dict(zip(labels, payload["maxcap"]["psi"]))
        pairs, model = K.doily_model()
        for sig in [(0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5)]:
            g = [p for p, s in model if s == sig][0]
            fp = V.face_permutation(g, n, levels, 1)
            d1 = V.boundary(levels, index, 1, n)
            d2 = V.boundary(levels, index, 2, n)
            rows = [[d1[c][r] for c in range(len(d1))] for r in range(len(levels[0]))]
            ker = V.nullspace(rows, len(levels[1]))
            im = V.column_space(d2, len(levels[1]))
            tr_h1 = (V.trace_on_subspace(ker, len(levels[1]), fp)
                     - V.trace_on_subspace(im, len(levels[1]), fp))
            self.assertEqual(tr_h1, -psi_m[labels[raw["class_of"][g]]])
            self.assertEqual(V.homology_trace(delta_levels,
                                              [{f: i for i, f in enumerate(level)}
                                               for level in delta_levels],
                                              g, n, 2),
                             psi_d[labels[raw["class_of"][g]]])


class TestGroupOrders(unittest.TestCase):
    """The group orders the round quotes, from |Sp(4,q)| = q^4(q^2-1)(q^4-1)."""

    def test_symplectic_orders(self):
        self.assertEqual(2 ** 4 * (2 ** 2 - 1) * (2 ** 4 - 1), 720)      # = |S_6|
        self.assertEqual(3 ** 4 * (3 ** 2 - 1) * (3 ** 4 - 1), 51840)
        self.assertEqual(4 ** 4 * (4 ** 2 - 1) * (4 ** 4 - 1), 979200)
        # q odd: the centre {+-I} has order 2; q even: it is trivial
        self.assertEqual(51840 // 2, 25920)          # |PSp(4,3)|, used for W(3,3)
        self.assertEqual(979200, 979200)             # |PSp(4,4)| = |Sp(4,4)|
        self.assertEqual(2 * 979200, 1958400)        # |PGammaSp(4,4)|, f = 2
        # the round-58/59 text's 652800 = 4^4 * 255 * 10 is not a subgroup order
        self.assertEqual(4 ** 4 * 255 * 10, 652800)
        self.assertNotEqual(979200 % 652800, 0)


class TestSixSets(unittest.TestCase):
    """The two transitive 6-sets of S_6 are separated by the signed character."""

    @staticmethod
    def factorizations():
        pts = list(range(6))
        matchings = []

        def rec(rem, acc):
            if not rem:
                matchings.append(tuple(sorted(acc)))
                return
            a = rem[0]
            for b in rem[1:]:
                rec([x for x in rem if x not in (a, b)], acc + [(a, b)])

        rec(pts, [])
        facts = []
        for five in itertools.combinations(matchings, 5):
            if len(set(e for m in five for e in m)) == 15:
                facts.append(five)
        facts = sorted(set(facts))
        return facts, {f: i for i, f in enumerate(facts)}

    @staticmethod
    def induced(sig, facts, pos):
        out = []
        for f in facts:
            moved = [tuple(sorted(tuple(sorted((sig[a], sig[b]))) for (a, b) in m))
                     for m in f]
            out.append(pos[tuple(sorted(moved))])
        return tuple(out)

    @staticmethod
    def signed_h1(perm):
        m = len(perm)
        fixed = sum(1 for i in range(m) if perm[i] == i)
        edges = 0
        for a in range(m):
            for b in range(a + 1, m):
                if {perm[a], perm[b]} == {a, b}:
                    edges += 1 if (perm[a] == a and perm[b] == b) else -1
        return 1 - (fixed - edges)

    def test_natural_versus_exotic(self):
        facts, pos = self.factorizations()
        self.assertEqual(len(facts), 6)
        sig = (1, 0, 2, 3, 4, 5)
        exh = self.induced(sig, facts, pos)
        self.assertEqual(K.cycle_type(exh), (2, 2, 2))
        self.assertEqual(self.signed_h1(sig), 2)
        self.assertEqual(self.signed_h1(exh), -2)      # the sign twin
        # same unsigned count for both, which is why the sign is essential
        def unsigned(perm):
            fixed = sum(1 for i in range(6) if perm[i] == i)
            edges = sum(1 for a in range(6) for b in range(a + 1, 6)
                        if {perm[a], perm[b]} == {a, b})
            return 1 - fixed + edges
        self.assertEqual(unsigned(sig), unsigned(exh))

    def test_doily_ovoids_are_the_natural_six_set(self):
        b, maxcaps, _ = doily()
        pairs, raw = K.doily_model()
        g = [p for p, s in raw if s == (1, 0, 2, 3, 4, 5)][0]
        ovoids = K.ovoid_permutation(g, maxcaps, b["n"])
        self.assertEqual(K.cycle_type(ovoids), (2, 1, 1, 1, 1))
        self.assertEqual(sum(1 for i in range(6) if ovoids[i] == i), 4)

class TestQuotedConstants(unittest.TestCase):
    ROUND62 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "cap-complex-homology-20261209", "output", "complexes.json")

    def test_quotes_match_round62_artifact(self):
        if not os.path.exists(self.ROUND62):
            self.skipTest("round-62 artifact not present")
        with open(self.ROUND62, encoding="utf-8") as fh:
            old = json.load(fh)["boards"]
        for name in K.BOARD_ORDER:
            self.assertEqual(K.EXPECTED_SPECTRUM[name], old[name]["f_vector"], name)
            self.assertEqual(K.EXPECTED_BETTI[name]["delta"], old[name]["betti"], name)
            self.assertEqual(K.EXPECTED_BETTI[name]["maxcap"],
                             old[name]["maxcap_complex"]["betti"], name)
            self.assertEqual(K.EXPECTED_M_FVECTOR[name],
                             old[name]["maxcap_complex"]["f_vector"], name)


if __name__ == "__main__":
    unittest.main()

"""Norm model of the even-q Coxeter torus action on W(3,q), q = 2^m.

Model summary (proofs in notes.md of this kit):

- Field K = GF(q^2) = GF(2^{2m}) with generator g (c_i = g^i, i in Z_{q+1},
  are representatives of the norm cosets K*/GF(q)*).
- Data alpha in K with Tr_{K/GF(2)}(alpha) = 1  (alpha = v^2 + v for a
  v in GF(q^4) with Tr_{GF(q^4)/K}(v) = 1, v^{q^2} = v + 1).
- Point orbits P_i = {<x> : N(x) in c_i GF(q)*}, i in Z_{q+1}.
- Line orbit representatives = the pencil through <1>:
  L_inf = PG(GF(q^2)) and L_zeta = <1, zeta + v> for the q additive cosets
  zeta in K/GF(q).
- On L_zeta the point labels are: <1> (label 0) and <s + zeta + v> for
  s in GF(q), with N(s + zeta + v) = s^2 + s + beta_zeta,
  beta_zeta = zeta^2 + zeta + alpha.
- kappa(c, beta) = (c beta^q + c^q beta) / (c + c^q) in K, and for i != 0
  the incidence count is n_{i,zeta} = 2 [Tr_{K/GF(2)}(kappa(c_i, beta)) = 0],
  n_{0,zeta} = 1, n_{i,inf} = 1.
- Frobenius F: x -> x^q acts on point labels by i -> -i and on line
  cosets by [zeta] -> [zeta^q + A], where A in K solves A^2 + A =
  Tr_{K/GF(q)}(alpha) (A = v^q + v, Tr_{K/GF(q)}(A) = 1, so A not in GF(q)).

Everything is computed inside K = GF(2^{2m}); no GF(q^4) tables are needed.
"""


class NormModel:
    def __init__(self, m, alpha=None):
        from gf2 import GF2
        assert m >= 1
        self.m = m
        self.q = 1 << m
        self.qp1 = self.q + 1
        F = GF2(2 * m)
        self.F = F
        frob = F.pow2[m]  # x -> x^q on K = GF(q^2)
        self.frob = frob
        sub = [x for x in range(F.size) if frob[x] == x]  # GF(q) elements
        self.sub = sub
        self.subpos = {x: i for i, x in enumerate(sub)}
        self.in_sub = [frob[x] == x for x in range(F.size)]

        def trq(x):
            return x ^ frob[x]  # Tr_{K/GF(q)}

        self.trq = trq

        def trq2(x):
            """Tr_{GF(q)/GF(2)} of an element x of the subfield GF(q).

            (For x in GF(q) the absolute trace Tr_{K/GF(2)}(x) is always 0
            because it has an even number 2m of terms.)
            """
            t = 0
            for j in range(m):
                t ^= F.pow2[j][x]
            return t & 1

        self.trq2 = trq2
        if alpha is None:
            alpha = next(x for x in range(2, F.size) if F.tr2[x] == 1)
        assert F.tr2[alpha] == 1
        self.alpha = alpha
        # A: root of X^2 + X = Tr_{K/GF(q)}(alpha) inside K
        c = trq(alpha)
        A = next(x for x in range(2, F.size) if (F.pow2[1][x] ^ x) == c)
        assert (F.pow2[1][A] ^ A) == c
        self.A = A
        # coset representatives of K/GF(q) (additive): {t * delta}
        delta = F.exp[1]  # the generator element x is not in GF(q)
        assert not self.in_sub[delta]
        self.delta = delta
        self.den = delta ^ frob[delta]  # Tr(delta) != 0
        reps = [F.mul(t, delta) for t in sub]
        self.reps = reps
        self.reppos = self._build_reppos()

    def _build_reppos(self):
        F, frob = self.F, self.frob
        pos = {}
        for i, z in enumerate(self.reps):
            t = F.div(self.trq(z), self.den)
            assert self.subpos[t] == i, "coset representative mismatch"
            pos[z] = i
        return pos

    def coset_index(self, x):
        """Index in [0,q) of the additive coset x + GF(q)."""
        t = self.F.div(self.trq(x), self.den)
        return self.subpos[t]

    def beta(self, zeta):
        F = self.F
        return F.pow2[1][zeta] ^ zeta ^ self.alpha

    def kappa(self, c, beta):
        F, frob = self.F, self.frob
        num = F.mul(c, frob[beta]) ^ F.mul(frob[c], beta)
        den = c ^ frob[c]
        assert den != 0, "kappa undefined for c in GF(q)"
        k = F.div(num, den)
        assert self.in_sub[k], "kappa(c,beta) must lie in GF(q)"
        return k

    def c(self, i):
        return self.F.exp[i % self.qp1]

    def n_direct(self):
        """Element-level label census on every pencil line.

        Returns n[i][j]: i in 0..q point label, j = 0 (L_inf) or
        1..q (zeta cosets).  Computed by directly evaluating the norm
        N(s + t(zeta + v)) = s^2 + s t + beta_zeta t^2 on GF(q)-points.
        """
        F, q, qp1 = self.F, self.q, self.qp1
        log = F.log
        n = [[0] * (qp1) for _ in range(qp1)]
        # L_inf: points <g^u>, u in 0..q; label = 2u mod (q+1)
        labels_inf = [(2 * u) % qp1 for u in range(qp1)]
        assert sorted(labels_inf) == list(range(qp1)), "L_inf labels not bijective"
        for u in range(qp1):
            n[labels_inf[u]][0] += 1
        # zeta lines
        for j in range(1, qp1):
            zeta = self.reps[j - 1]
            b = self.beta(zeta)
            assert b != 0 and not self.in_sub[b], "beta_zeta in GF(q)"
            # t = 0 point: <1>, label 0
            n[0][j] += 1
            for s in self.sub:
                nu = F.pow2[1][s] ^ s ^ b  # s^2 + s + beta
                assert nu != 0, "norm zero on a projective point"
                lab = log[nu] % qp1
                n[lab][j] += 1
            tot = sum(n[i][j] for i in range(qp1))
            assert tot == q + 1, "line size"
        return n

    def n_formula(self):
        """Same matrix from the kappa formula (theory)."""
        F, q, qp1 = self.F, self.q, self.qp1
        n = [[0] * qp1 for _ in range(qp1)]
        for i in range(qp1):
            n[i][0] = 1  # L_inf
        for j in range(1, qp1):
            b = self.beta(self.reps[j - 1])
            n[0][j] = 1
            for i in range(1, qp1):
                k = self.kappa(self.c(i), b)
                n[i][j] = 2 * (1 - self.trq2(k))
        return n

    def f_coset(self, j):
        """F-image of zeta-coset index j (1..q): [zeta^q + A]."""
        z = self.reps[j - 1]
        return 1 + self.coset_index(self.frob[z] ^ self.A)

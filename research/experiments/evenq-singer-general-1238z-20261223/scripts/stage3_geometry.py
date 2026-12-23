"""Stage 3: element-level geometric verification of the norm model.

For q in {2,4,8}: the full W(3,q) is built from GF(q^4) = GF(2^{4m})
by brute force (all 2-dimensional GF(q)-subspaces, filtered isotropic),
with no use of the pencil/orbit theory to enumerate lines.
For q = 16: lines are built as the sigma-orbits of the pencil through
<1> (pencil found by brute force inside the perp of <1>), with
element-wise isotropy checks, distinctness, and the classical line
count (q+1)(q^2+1) as the completeness certificate.

Verified against the norm model *inside the same field*:
  (G1) label(<x>) = dlog_{g2}(N(x)) mod (q+1) equals a mod (q+1)
       for every point (g2 = omega^{q^2+1}, N(x) = x^{q^2+1}).
  (G2) sigma = omega^{q^2-1} acts freely: q+1 point orbits and q+1 line
       orbits, each of size q^2+1; the pencil through <1> is a
       transversal of the line orbits; sigma preserves labels.
  (G3) For every zeta-coset (reps t*delta, delta = g2), the model line
       L_zeta = <1, zeta + v>_GF(q) (v with v^{q^2} = v + 1, alpha =
       v^2 + v) equals, as a *set of point ids*, one of the geometric
       pencil lines; L_inf = PG(GF(q^2)) likewise.  The incidence counts
       n_{i,j} computed (a) by the kappa formula, (b) by direct label
       census on the matched geometric line, agree.
  (G4) Structural claims on the full geometry: P_0 meets every line
       exactly once (ovoid); P_i union P_{-i} meets every line exactly
       twice (2-ovoid); the L_inf orbit is a spread; point orbit sizes.
  (G5) Census: enumerating all 2^{q+1} unions of point orbits, the
       m-ovoids (orbit-representative check, then element-wise
       verification of *every* solution on all lines) number exactly
       C(q/2, floor(m/2)); same for m-covers (unions of line orbits,
       element-wise coverage verification).  Also the element-level
       P = Lm identity (per-point line-orbit counts equal n_{label,j}).
"""
import json
import sys
import time
from collections import Counter

from gf2 import GF2


def C(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


class Geom:
    def __init__(self, m):
        self.m = m
        self.q = q = 1 << m
        self.qp1 = q + 1
        F = GF2(4 * m)
        self.F = F
        self.npoints = (q + 1) * (q * q + 1)
        self.frobq = F.pow2[m]      # x -> x^q
        self.frobq2 = F.pow2[2 * m]  # x -> x^{q^2}
        self.in_q = [self.frobq[x] == x for x in range(F.size)]
        self.in_q2 = [self.frobq2[x] == x for x in range(F.size)]
        self.subq = [x for x in range(F.size) if self.in_q[x]]
        assert len(self.subq) == q
        self.subq2 = [x for x in range(F.size) if self.in_q2[x]]
        assert len(self.subq2) == q * q
        self.g2 = F.exp[q * q + 1]
        assert self.in_q2[self.g2]
        self.dlog2 = {}
        x = 1
        for u in range(q * q - 1):
            self.dlog2[x] = u
            x = F.mul(x, self.g2)
        assert x == 1
        self.sshift = q * q - 1
        # v with v^{q^2} = v + 1
        self.v = next(y for y in range(2, F.size)
                     if self.frobq2[y] == (y ^ 1) and not self.in_q2[y])
        self.alpha = F.pow2[1][self.v] ^ self.v
        assert self.in_q2[self.alpha]
        # Tr_{K/GF(2)}(alpha) = 1 with K = GF(q^2) (absolute trace of the
        # *subfield*, not of GF(q^4))
        trK = 0
        for j in range(2 * m):
            trK ^= F.pow2[j][self.alpha]
        assert trK & 1 == 1
        # (G1) labels
        self.labels = lab = [a % (q + 1) for a in range(self.npoints)]
        for a in range(self.npoints):
            nrm = F.exp[(a * (q * q + 1)) % F.order]
            assert self.in_q2[nrm]
            assert self.dlog2[nrm] % (q + 1) == lab[a], "G1"
        # coset reps of GF(q^2)/GF(q) additive: {t * g2}
        self.reps = [F.mul(t, self.g2) for t in self.subq]
        assert len(set(self.reps)) == q
        # A: root of X^2+X = Tr_{K/GF(q)}(alpha) inside GF(q^2)
        c = self.alpha ^ self.frobq[self.alpha]
        self.A = next(x for x in range(2, F.size)
                      if (F.pow2[1][x] ^ x) == c and self.in_q2[x])
        # c_i = g2^i
        self.cs = []
        x = 1
        for _ in range(q + 1):
            self.cs.append(x)
            x = F.mul(x, self.g2)

    def pid(self, x):
        return self.F.log[x] % self.npoints

    def isotropic(self, x, y):
        F = self.F
        z = F.mul(self.frobq2[x], y) ^ F.mul(x, self.frobq2[y])
        return self.frobq[z] == z  # z in GF(q) <=> B(x,y) = 0

    def line_pids(self, u, w):
        F = self.F
        pids = {self.pid(u)}
        for s in self.subq:
            pids.add(self.pid(F.mul(s, u) ^ w))
        assert len(pids) == self.q + 1
        return tuple(sorted(pids))

    def model_line_pids(self, zeta):
        """<1, zeta + v> as sorted point ids (t=0 point is <1>)."""
        F = self.F
        pids = {0}
        base = zeta ^ self.v
        for u in self.subq:
            pids.add(self.pid(u ^ base))
        assert len(pids) == self.q + 1
        return tuple(sorted(pids))

    def kappa(self, c, beta):
        F = self.F
        num = F.mul(c, self.frobq[beta]) ^ F.mul(self.frobq[c], beta)
        den = c ^ self.frobq[c]
        return F.div(num, den)

    def trq2(self, x):
        t = 0
        for j in range(self.m):
            t ^= self.F.pow2[j][x]
        return t & 1


def build_lines_bruteforce(G):
    lines = set()
    cand = 0
    for a1 in range(G.npoints):
        u = G.F.exp[a1]
        for a2 in range(a1 + 1, G.npoints):
            cand += 1
            if G.isotropic(u, G.F.exp[a2]):
                lines.add(G.line_pids(u, G.F.exp[a2]))
    return lines, cand


def build_lines_q16(G):
    """Pencil through <1> by brute force in perp(<1>), then sigma-orbits.

    Every produced line is verified isotropic element-wise (all pairs of
    its points); the total count (q+1)(q^2+1) certifies completeness
    (the number of totally isotropic 2-spaces of a nondegenerate
    alternating form on GF(q)^4 is exactly (q+1)(q^2+1); also verified
    by brute force at q = 2, 4, 8 in this same script).
    """
    F, q, m = G.F, G.q, G.m

    def tr4(y):
        return y ^ G.frobq[y] ^ G.frobq2[y] ^ F.pow2[3 * m][y]

    perp = [y for y in range(F.size) if tr4(y) == 0]
    assert len(perp) == q ** 3
    pencil = set()
    for w in perp:
        if G.in_q[w]:
            continue
        if G.isotropic(1, w):
            pencil.add(G.line_pids(1, w))
    assert len(pencil) == q + 1
    lines = set()
    for pids in pencil:
        cur = pids
        for _ in range(q * q + 1):
            lines.add(cur)
            cur = tuple(sorted((p + G.sshift) % G.npoints for p in cur))
    assert len(lines) == (q + 1) * (q * q + 1)
    # element-wise isotropy of every line
    for L in lines:
        vecs = [F.exp[p] for p in L]
        for i in range(len(vecs)):
            for j in range(i + 1, len(vecs)):
                assert G.isotropic(vecs[i], vecs[j]), "line not isotropic"
    return lines


def census(G, lines, line_sets, orbits, orb_of):
    q, qp1 = G.q, G.qp1
    lab = G.labels
    reps = [lines[o[0]] for o in orbits]
    reps_labels = [tuple(lab[p] for p in L) for L in reps]
    # n-matrix from representative lines (label i, line-orbit o)
    nmat = [[0] * qp1 for _ in range(qp1)]
    for o in range(qp1):
        for l in reps_labels[o]:
            nmat[l][o] += 1
    # element-level P = Lm: per-point line-orbit counts equal n_{label,o}
    cnt = [[0] * qp1 for _ in range(G.npoints)]
    for j, L in enumerate(lines):
        o = orb_of[j]
        for p in line_sets[j]:
            cnt[p][o] += 1
    for p in range(G.npoints):
        assert cnt[p] == nmat[lab[p]], "P=Lm element check"
    # Gray-code enumeration over point-orbit masks (m-ovoid) and
    # line-orbit masks (m-cover)
    ovoid_by_m = [0] * (qp1 + 1)
    cover_by_m = [0] * (qp1 + 1)
    sols = []
    # ovoid: line-sums per orbit-rep line
    sums = [0] * qp1
    mask = 0
    for step in range(1 << qp1):
        if step > 0:
            # Gray: flip one bit
            g = step ^ (step >> 1)
            prev = g ^ (step - 1) ^ ((step - 1) >> 1)
            bit = g ^ prev  # hmm, compute flipped bit directly
        if step == 0:
            mask = 0
            sums = [0] * qp1
        else:
            flipped = (step ^ (step >> 1)) ^ ((step - 1) ^ ((step - 1) >> 1))
            i = flipped.bit_length() - 1
            if (mask >> i) & 1:
                mask ^= 1 << i
                for o in range(qp1):
                    sums[o] -= nmat[i][o]
            else:
                mask |= 1 << i
                for o in range(qp1):
                    sums[o] += nmat[i][o]
        mm = bin(mask).count("1")
        if all(s == mm for s in sums):
            ovoid_by_m[mm] += 1
            sols.append(("ovoid", mask))
    # cover: per-label coverage sums
    sums = [0] * qp1
    mask = 0
    for step in range(1 << qp1):
        if step == 0:
            mask = 0
            sums = [0] * qp1
        else:
            flipped = (step ^ (step >> 1)) ^ ((step - 1) ^ ((step - 1) >> 1))
            o = flipped.bit_length() - 1
            if (mask >> o) & 1:
                mask ^= 1 << o
                for i in range(qp1):
                    sums[i] -= nmat[i][o]
            else:
                mask |= 1 << o
                for i in range(qp1):
                    sums[i] += nmat[i][o]
        mm = bin(mask).count("1")
        if all(s == mm for s in sums):
            cover_by_m[mm] += 1
            sols.append(("cover", mask))
    # element-wise verification of every solution
    lines_labels = [tuple(lab[p] for p in L) for L in lines]
    for kind, mask in sols:
        mm = bin(mask).count("1")
        if kind == "ovoid":
            for ll in lines_labels:
                s = 0
                for l in ll:
                    s += (mask >> l) & 1
                assert s == mm, "element ovoid"
        else:
            for p in range(G.npoints):
                s = 0
                row = cnt[p]
                for o in range(qp1):
                    if (mask >> o) & 1:
                        s += row[o]
                assert s == mm, "element cover"
    return ovoid_by_m, cover_by_m, nmat


def main():
    results = {}
    for m in (1, 2, 3, 4):
        q = 1 << m
        t0 = time.time()
        G = Geom(m)
        res = {"m": m, "q": q, "checks": {}}
        ok = res["checks"]
        if m <= 3:
            lines, cand = build_lines_bruteforce(G)
            ok["line_enumeration"] = "brute-force (%d pairs)" % cand
        else:
            lines = build_lines_q16(G)
            ok["line_enumeration"] = "pencil+orbits, element-checked"
        lines = sorted(lines)
        line_sets = [set(L) for L in lines]
        res["npoints"] = G.npoints
        res["nlines"] = len(lines)
        assert len(lines) == (q + 1) * (q * q + 1)
        # sigma orbits of lines (G2)
        lineset_index = {L: i for i, L in enumerate(lines)}
        visited = [False] * len(lines)
        orbits = []
        for i in range(len(lines)):
            if visited[i]:
                continue
            orbit = []
            cur = lines[i]
            while True:
                j = lineset_index[cur]
                if visited[j]:
                    assert cur == lines[orbit[0]] if orbit else True
                    break
                visited[j] = True
                orbit.append(j)
                cur = tuple(sorted((p + G.sshift) % G.npoints for p in cur))
            orbits.append(orbit)
        ok["line_orbits"] = (len(orbits) == q + 1
                             and all(len(o) == q * q + 1 for o in orbits))
        orb_of = {}
        for oi, o in enumerate(orbits):
            for j in o:
                orb_of[j] = oi
        # pencil and transversality (G2)
        pencil = [i for i in range(len(lines)) if 0 in line_sets[i]]
        ok["pencil_size"] = len(pencil) == q + 1
        ok["pencil_transversal"] = len({orb_of[i] for i in pencil}) == q + 1
        # point orbits and labels (G2): sigma preserves labels
        ok["sigma_preserves_labels"] = all(
            G.labels[(a + G.sshift) % G.npoints] == G.labels[a]
            for a in range(G.npoints))
        cntl = Counter(G.labels)
        ok["point_orbit_sizes"] = (len(cntl) == q + 1
                                   and all(v == q * q + 1 for v in cntl.values()))
        # (G3) model lines match geometric pencil lines
        ml = {0: tuple(sorted(a for a in range(G.npoints) if G.in_q2[G.F.exp[a]]))}
        assert len(ml[0]) == q + 1
        for j in range(1, q + 1):
            ml[j] = G.model_line_pids(G.reps[j - 1])
        matched = {}
        for j, pids in ml.items():
            assert pids in lineset_index, "model line missing from geometry"
            matched[j] = lineset_index[pids]
        ok["model_pencil_matches"] = sorted(matched.values()) == sorted(pencil)
        # n matrices: kappa formula vs direct census on matched lines
        nmat_kappa = [[0] * (q + 1) for _ in range(q + 1)]
        nmat_geom = [[0] * (q + 1) for _ in range(q + 1)]
        for i in range(q + 1):
            nmat_kappa[i][0] = 1
            nmat_geom[i][0] = 1
        for j in range(1, q + 1):
            zeta = G.reps[j - 1]
            beta = G.F.pow2[1][zeta] ^ zeta ^ G.alpha
            assert G.in_q2[beta] and not G.in_q[beta]
            for i in range(q + 1):
                nmat_geom[i][j] = sum(
                    1 for p in ml[j] if G.labels[p] == i)
            nmat_kappa[0][j] = 1
            for i in range(1, q + 1):
                k = G.kappa(G.cs[i], beta)
                assert G.in_q[k]
                nmat_kappa[i][j] = 2 * (1 - G.trq2(k))
        ok["n_kappa_equals_geom"] = nmat_kappa == nmat_geom
        # F-structure on pencil lines: F(L_zeta) = L_{zeta^q + A} (G3b)
        def fpid(a):
            return (a * q) % G.npoints
        okf = True
        for j in range(1, q + 1):
            zeta = G.reps[j - 1]
            target = G.frobq[zeta] ^ G.A
            # coset index of target
            tgt_line = G.model_line_pids(target)
            f_line = tuple(sorted(fpid(p) for p in ml[j]))
            if f_line != tgt_line:
                okf = False
        ok["F_pencil_action"] = okf
        # (G4) structural claims on the full geometry
        o0 = pair = True
        for L in line_sets:
            c0 = 0
            acc = [0] * (q + 1)
            for p in L:
                acc[G.labels[p]] += 1
            if acc[0] != 1:
                o0 = False
            for i in range(1, q + 1):
                if acc[i] + acc[q + 1 - i] != 2:
                    pair = False
        ok["P0_ovoid_all_lines"] = o0
        ok["pair_2ovoid_all_lines"] = pair
        # spread
        s = set()
        cur = set(ml[0])
        for _ in range(q * q + 1):
            s |= cur
            cur = {(p + G.sshift) % G.npoints for p in cur}
        ok["Linf_orbit_spread"] = s == set(range(G.npoints))
        # (G5) census
        ovoid_by_m, cover_by_m, nmat = census(G, lines, line_sets, orbits, orb_of)
        expected = [C(q // 2, mm // 2) for mm in range(q + 2)]
        res["census_ovoid"] = ovoid_by_m
        res["census_cover"] = cover_by_m
        res["census_expected"] = expected
        ok["census_match"] = (ovoid_by_m == expected and cover_by_m == expected)
        res["seconds"] = round(time.time() - t0, 1)
        results[q] = res
        print("q=%4d lines=%5d  %s  (%.1fs)  %s" % (
            q, len(lines),
            "PASS" if all(ok.values()) else "FAIL",
            res["seconds"],
            "" if all(ok.values()) else
            str([k for k, v in ok.items() if not v])))
    with open("outputs/stage3-geometry.json", "w") as f:
        json.dump(results, f, indent=1)
    print("wrote outputs/stage3-geometry.json")
    if not all(all(r["checks"].values()) for r in results.values()):
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()

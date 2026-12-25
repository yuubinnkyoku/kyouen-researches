#!/usr/bin/env python3
"""EVHOL verifier (K3263): orbit structure of the even holomorph Hol(C_N) ~ A_N.

Theorems under test (universal claims, machine-checked on finite anchors):
  THM-EVHOL:
    (1) N even: every full N-cycle is odd, so G := Hol(C_N) ~ A_N has R(G) = {}.
    (2) N odd:  every full N-cycle is even, so R(G) = R(Hol(C_N)) and
        #full(G) = #full(Hol(C_N)) = prod (p-1) p^{2k-2}.
        G = {m_{u,b} : u in E_N, b in Z/N} with |G| = N|E_N|.
    (3) N odd square: E_N = U(N), G = Hol: structure identical to K3262.
    (4) N odd non-square: each Hol-orbit of type (j_p) splits into exactly
        2 G-orbits iff every p in sf(N) has j_p >= 1 ("sf-covered");
        otherwise it stays one G-orbit and im mu^G = im mu^{Hol} ~ E_N
        (index 2).  Closed forms:
        #orbits(G) = prod_p k_p + prod_{p in sf(N)} (k_p - 1) * prod_{p not in sf} k_p
        ratio(G)   = 2 * prod_p p^{k_p - 1}   (= 2 * ratio(Hol))
    (5) N = p^k, k odd: #orbits(G) = 2k - 1; the k-1 Hol-orbits with j >= 1
        each split in two; orbit 0 = {<t>} stays single with im mu^G = E_{p^k}.

Framework: K3260 THM-COUNT / LEM-MU; E_N from K3261 COR-E (Lerch closed form);
Hol census from K3262 COR-PK / COR-PK2 / COR-CRT.

stdlib only, deterministic (no elapsed in stdout log).
"""

import json
import sys
from math import gcd

CHECKS = []


def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


# ---------- number theory ----------

def factor(n):
    fs = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs[d] = fs.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        fs[n] = fs.get(n, 0) + 1
    return fs


def jacobi(a, n):
    """Jacobi symbol (a/n) for odd n > 0."""
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def sgn_closed(u, N, fs):
    """K3261 THM-LERCH closed form for sgn(m_u on Z/N)."""
    s = 1
    for p, e in fs.items():
        if p == 2:
            if e >= 2 and u % 4 == 3 and (N // (2 ** e)) % 2 == 1:
                s = -s
        else:
            if (e * (N // p ** e)) % 2 == 1 and jacobi(u, p) == -1:
                s = -s
    return s


def phi(N, fs=None):
    fs = fs if fs is not None else factor(N)
    r = 1
    for p, e in fs.items():
        r *= p ** e - p ** (e - 1)
    return r


def units(N):
    return [u for u in range(1, N) if gcd(u, N) == 1]


def e_group(N, fs):
    """E_N = even multipliers (K3261 COR-E)."""
    return [u for u in units(N) if sgn_closed(u, N, fs) == 1]


def sf_primes(fs):
    return {p for p, e in fs.items() if e % 2 == 1}


def is_square(fs):
    return all(e % 2 == 0 for e in fs.values())


def mult_order(a, m):
    """ord of a in U(m)."""
    x, o = a % m, 1
    while x != 1:
        x = x * a % m
        o += 1
    return o


# ---------- permutations ----------

def aff(u, b, N):
    return tuple((u * x + b) % N for x in range(N))


def compose(p, q):
    return tuple(p[q[x]] for x in range(len(p)))


def inverse(p):
    N = len(p)
    r = [0] * N
    for x in range(N):
        r[p[x]] = x
    return tuple(r)


def is_full(p):
    N = len(p)
    x, seen = 0, 0
    while True:
        x = p[x]
        seen += 1
        if x == 0:
            break
        if seen > N:
            return False
    return seen == N


def subgroup(h):
    """[h^1, ..., h^ord] with h^ord = identity."""
    els = [h]
    ident = tuple(range(len(h)))
    cur = h
    while cur != ident:
        cur = compose(cur, h)
        els.append(cur)
    return els


# ---------- group census ----------

class Census(object):
    """R(G), orbits on R, im mu per orbit, for an affine group on Z/N."""

    def __init__(self, N, elems):
        # elems: list of (u, b, perm)
        self.N = N
        self.elems = elems
        self.size = len(elems)
        self.full = [(u, b, p) for (u, b, p) in elems if is_full(p)]
        self.n_full = len(self.full)
        seen = set()
        self.sub_els = []   # list of lists of elements (h^1..h^N)
        self.sub_gen = []   # list of full-cycle generators
        for (u, b, p) in self.full:
            if p in seen:
                continue
            els = subgroup(p)
            if len(els) != N:
                raise AssertionError("non-regular subgroup")
            seen |= set(els)
            self.sub_els.append(els)
            self.sub_gen.append(p)
        self.n_sub = len(self.sub_els)
        # full-cycle element -> subgroup index (full cycles are unique to
        # their regular cyclic subgroup)
        self.el2sub = {}
        for i, els in enumerate(self.sub_els):
            for e in els:
                if is_full(e):
                    if e in self.el2sub:
                        raise AssertionError("full cycle in two subgroups")
                    self.el2sub[e] = i
        if len(self.el2sub) != self.n_sub * phi(N):
            raise AssertionError("full-cycle bookkeeping")
        self.orbits = self._orbits()
        self.imu = [self._imu(orb[0]) for orb in self.orbits]

    def _gens(self):
        gens = [aff(1, 1, self.N)]
        for u in sorted({u for (u, b, p) in self.elems}):
            if u != 1:
                gens.append(aff(u, 0, self.N))
        return gens

    def _orbits(self):
        gens = self._gens()
        ginvs = [inverse(g) for g in gens]
        seen = [False] * self.n_sub
        orbits = []
        for i in range(self.n_sub):
            if seen[i]:
                continue
            orb = [i]
            seen[i] = True
            frontier = [i]
            while frontier:
                a = frontier.pop()
                h = self.sub_gen[a]
                for g, gi in zip(gens, ginvs):
                    img = compose(compose(g, h), gi)
                    j = self.el2sub[img]
                    if not seen[j]:
                        seen[j] = True
                        orb.append(j)
                        frontier.append(j)
            orbits.append(sorted(orb))
        orbits.sort(key=lambda o: (len(o), o))
        return orbits

    def _imu(self, idx):
        """K3260 LEM-MU: mu(g) = v with g h g^{-1} = h^v (conjugation
        exponent), NOT the affine multiplier of g."""
        h = self.sub_gen[idx]
        exp_of = {}
        for i, e in enumerate(self.sub_els[idx]):
            exp_of[e] = i + 1
        mus = set()
        for (u, b, g) in self.elems:
            gi = inverse(g)
            img = compose(compose(g, h), gi)
            v = exp_of.get(img)
            if v is not None:
                if gcd(v, self.N) != 1:
                    raise AssertionError("mu not a unit")
                mus.add(v)
        return mus

    def orbit_sizes(self):
        return sorted(len(o) for o in self.orbits)

    def thm_count(self):
        """( |G|/N ) * sum_O phi(N)/|im mu_O| (must equal n_full)."""
        ph = phi(self.N)
        total = 0
        for mus in self.imu:
            if ph % len(mus) != 0:
                raise AssertionError("phi not divisible by |im mu|")
            total += ph // len(mus)
        if self.size % self.N != 0:
            raise AssertionError("|G| not divisible by N")
        return (self.size // self.N) * total

    def ratio(self):
        q = self.size // self.N
        if self.n_full % q != 0:
            raise AssertionError("ratio not integral")
        return self.n_full // q


def build_affine_group(N, us):
    els = []
    for u in us:
        for b in range(N):
            els.append((u, b, aff(u, b, N)))
    return els


def build_even_group(N, fs):
    """Hol(C_N) ~ A_N for ANY N (sign filter on all affine maps)."""
    els = []
    for u in units(N):
        su = sgn_closed(u, N, fs)
        for b in range(N):
            st = 1 if (N - gcd(b, N)) % 2 == 0 else -1
            if su * st == 1:
                els.append((u, b, aff(u, b, N)))
    return els


# ---------- predictions ----------

def pred_orbits_G(N, fs):
    base = 1
    for p, k in fs.items():
        base *= k
    if is_square(fs):
        return base
    covered = 1
    for p, k in fs.items():
        covered *= (k - 1) if p in sf_primes(fs) else k
    return base + covered


def pred_ratio_G(N, fs):
    r = 1
    for p, k in fs.items():
        r *= p ** (k - 1)
    return r if is_square(fs) else 2 * r


def pred_full(N, fs):
    r = 1
    for p, k in fs.items():
        r *= (p - 1) * p ** (2 * k - 2)
    return r


def hol_orbit_type(fs, u_rep):
    """(j_p) from the representative multiplier u_rep."""
    jp = {}
    for p, k in fs.items():
        pe = p ** k
        o = mult_order(u_rep % pe, pe)
        j = 0
        while o % p == 0:
            o //= p
            j += 1
        if o != 1:
            raise AssertionError("orbit multiplier order not a p-power")
        jp[p] = j
    return jp


def mult_of(perm):
    return (perm[1] - perm[0]) % len(perm)


# ---------- checks ----------

CENSUS_N = [n for n in range(3, 50, 2)] + [63, 75, 81, 125]


@check("census_evenhol")
def c_census(out):
    bad = []
    details = {}
    for N in CENSUS_N:
        fs = factor(N)
        E = e_group(N, fs)
        U = units(N)
        G = Census(N, build_affine_group(N, E))
        H = Census(N, build_affine_group(N, U))
        square = is_square(fs)
        # (2) R(G) == R(Hol), same full cycles
        gs = {frozenset(e) for e in G.sub_els}
        hs = {frozenset(e) for e in H.sub_els}
        if gs != hs:
            bad.append((N, "R sets differ"))
            continue
        if G.n_full != H.n_full or G.n_full != pred_full(N, fs):
            bad.append((N, "n_full", G.n_full, H.n_full, pred_full(N, fs)))
            continue
        if G.thm_count() != G.n_full or H.thm_count() != H.n_full:
            bad.append((N, "THM-COUNT"))
            continue
        if G.size != N * len(E) or H.size != N * len(U):
            bad.append((N, "group sizes"))
            continue
        if G.n_sub != H.n_sub:
            bad.append((N, "n_sub", G.n_sub, H.n_sub))
            continue
        # (3)/(4) orbit count + ratio closed forms
        po, pr = pred_orbits_G(N, fs), pred_ratio_G(N, fs)
        if len(G.orbits) != po:
            bad.append((N, "orbits_G", len(G.orbits), po))
            continue
        if G.ratio() != pr:
            bad.append((N, "ratio_G", G.ratio(), pr))
            continue
        if sum(G.orbit_sizes()) != G.n_sub or sum(H.orbit_sizes()) != H.n_sub:
            bad.append((N, "orbit size sums"))
            continue
        # per-Hol-orbit bookkeeping: splitting + im mu
        Eset = set(E)
        sf = sf_primes(fs)
        g_orbit_of = {}
        for oi, orb in enumerate(G.orbits):
            for sidx in orb:
                g_orbit_of[frozenset(G.sub_els[sidx])] = oi
        for oi, orb in enumerate(H.orbits):
            hgen = H.sub_gen[orb[0]]
            jp = hol_orbit_type(fs, mult_of(hgen))
            covered = (not square) and all(jp[p] >= 1 for p in sf)
            expect_g = 2 if covered else 1
            gset = {g_orbit_of[frozenset(H.sub_els[s])] for s in orb}
            if len(gset) != expect_g:
                bad.append((N, "split", oi, sorted(jp.values()),
                            len(gset), expect_g))
                continue
            imu_h = H.imu[oi]
            if covered and not (imu_h <= Eset):
                bad.append((N, "covered imu not subset of E", oi))
                continue
            for gi in gset:
                imu_g = G.imu[gi]
                want = imu_h if covered else (imu_h & Eset)
                if imu_g != want:
                    bad.append((N, "imu", oi, gi, sorted(imu_g), sorted(want)))
                    continue
                if (not square) and (not covered) and len(imu_h) != 2 * len(imu_g):
                    bad.append((N, "imu index", oi, len(imu_h), len(imu_g)))
                    continue
        details[str(N)] = {
            "n_full": G.n_full, "orbits_G": len(G.orbits),
            "orbits_Hol": len(H.orbits), "ratio_G": G.ratio(),
            "ratio_Hol": H.ratio(), "sizes_G": G.orbit_sizes(),
            "imu_sizes_G": sorted(len(m) for m in G.imu),
        }
    out["census"] = details
    if bad:
        out["census_bad"] = bad
        return False
    return True


@check("pk_anchors")
def c_pk(out):
    ok = True
    res = {}
    # N = 27 = 3^3 (k odd): #orbits(G) = 2k-1 = 5, sizes [1,1,1,3,3]
    fs = factor(27)
    G = Census(27, build_affine_group(27, e_group(27, fs)))
    res["27"] = {"orbits": len(G.orbits), "sizes": G.orbit_sizes(),
                 "ratio": G.ratio()}
    if len(G.orbits) != 5 or G.orbit_sizes() != [1, 1, 1, 3, 3] or G.ratio() != 18:
        ok = False
    # N = 125 = 5^3: #orbits(G) = 5, sizes [1,2,2,10,10]
    fs = factor(125)
    G = Census(125, build_affine_group(125, e_group(125, fs)))
    res["125"] = {"orbits": len(G.orbits), "sizes": G.orbit_sizes(),
                  "ratio": G.ratio()}
    if len(G.orbits) != 5 or G.orbit_sizes() != [1, 2, 2, 10, 10] or G.ratio() != 50:
        ok = False
    # N = 81 = 3^4 (square): G == Hol, 4 orbits, same sizes
    fs = factor(81)
    G = Census(81, build_affine_group(81, e_group(81, fs)))
    H = Census(81, build_affine_group(81, units(81)))
    res["81"] = {"orbits": len(G.orbits), "sizes_G": G.orbit_sizes(),
                 "sizes_Hol": H.orbit_sizes()}
    if len(G.orbits) != 4 or G.orbit_sizes() != H.orbit_sizes():
        ok = False
    out["pk_anchors"] = res
    return ok


@check("composite_split")
def c_composite(out):
    """N = 675 = 27*25: smallest composite where sf-covered orbits exist.
    Class-space route: Hol-orbit of type (j_p) ~ X = prod_{j_p>=1} U(p^{j_p})
    (K3262 COR-PK class space); G-orbits inside = cosets of proj(E_N).
    Predicted #orbits(G) = prod k_p + prod_{sf}(k_p-1) * prod_{non-sf} k_p
    = 6 + 4 = 10."""
    N = 675
    fs = factor(N)  # {3:3, 5:2}
    E = e_group(N, fs)
    U = units(N)
    if len(E) != len(U) // 2:
        out["composite_split"] = "E index wrong"
        return False
    types = []
    for j3 in range(fs[3]):
        for j5 in range(fs[5]):
            types.append((j3, j5))
    total_orbits = 0
    per_type = {}
    for (j3, j5) in sorted(types):
        # class space X = U(3^{j3}) x U(5^{j5}) (trivial if j = 0)
        X = 1
        for (p, j) in ((3, j3), (5, j5)):
            X *= phi(p ** j) if j >= 1 else 1
        # image of E_N in X
        img = set()
        for u in E:
            img.add((u % (3 ** j3) if j3 >= 1 else 0,
                     u % (5 ** j5) if j5 >= 1 else 0))
        # orbits of image acting on X by multiplication = [X : image]
        # (image is a subgroup; for j=0 components the coordinate is trivial)
        if X % len(img) != 0:
            out["composite_split"] = "index not integral", (j3, j5)
            return False
        norb = X // len(img)
        per_type["%d,%d" % (j3, j5)] = {"X": X, "img": len(img),
                                       "orbits": norb}
        total_orbits += norb
    pred = pred_orbits_G(N, fs)
    good = total_orbits == pred == 10
    # covered types are exactly those with j3 >= 1 (sf(675) = {3})
    for key, v in per_type.items():
        j3 = int(key.split(",")[0])
        want = 2 if j3 >= 1 else 1
        if v["orbits"] != want:
            good = False
    out["composite_split"] = {"N": N, "per_type": per_type,
                              "total": total_orbits, "pred": pred,
                              "ok": good}
    return good


@check("even_n")
def c_even(out):
    """For even N, Hol(C_N) ~ A_N contains no full N-cycle."""
    bad = []
    for N in range(2, 21, 2):
        els = build_even_group(N, factor(N))
        nfull = sum(1 for (u, b, p) in els if is_full(p))
        if nfull != 0:
            bad.append((N, nfull))
    out["even_n"] = ("R(G) empty for all even N in 2..20"
                     if not bad else bad)
    return not bad


@check("k326x_regression")
def c_reg(out):
    ok = True
    res = {}
    # E_N spot values (K3261 COR-E)
    for N, want in [(9, sorted(units(9))),
                    (15, sorted(u for u in units(15) if jacobi(u, 15) == 1)),
                    (27, sorted(u for u in units(27) if jacobi(u, 3) == 1)),
                    (25, sorted(units(25)))]:
        got = sorted(e_group(N, factor(N)))
        good = got == want
        res["E_%d" % N] = {"ok": good, "size": len(got)}
        if not good:
            ok = False
    # Hol census spot values (K3262)
    for N, want_orbits, want_ratio, want_imu_sizes in [
            (9, 2, 3, [3, 6]), (25, 2, 5, [5, 20]),
            (27, 3, 9, [3, 9, 18])]:
        H = Census(N, build_affine_group(N, units(N)))
        imu_sizes = sorted(len(m) for m in H.imu)
        good = (len(H.orbits) == want_orbits and H.ratio() == want_ratio
                and imu_sizes == want_imu_sizes)
        res["Hol_%d" % N] = {"orbits": len(H.orbits), "ratio": H.ratio(),
                             "imu_sizes": imu_sizes, "ok": good}
        if not good:
            ok = False
    # Hol(C_9) im mu sets exactly (K3260 published value)
    H = Census(9, build_affine_group(9, units(9)))
    imus = sorted(sorted(m) for m in H.imu)
    good = imus == [[1, 2, 4, 5, 7, 8], [1, 4, 7]]
    res["Hol_9_imu_sets"] = {"ok": good}
    if not good:
        ok = False
    out["k326x_regression"] = res
    return ok


def main():
    out = {"meta": {"checks": [name for name, _ in CHECKS]}}
    all_pass = True
    lines = []
    for name, fn in CHECKS:
        sub = {}
        ok = False
        try:
            ok = fn(sub)
        except Exception as exc:  # noqa: BLE001
            sub["exception"] = repr(exc)
            ok = False
        out[name] = sub
        status = "PASS" if ok else "FAIL"
        lines.append("[%s] %s" % (status, name))
        if not ok:
            all_pass = False
            lines.append(json.dumps(sub, sort_keys=True)[:3000])
    lines.append("ALL PASS" if all_pass else "FAILED")
    sys.stdout.write("\n".join(lines) + "\n")
    out["meta"]["all_pass"] = all_pass
    with open("evhol_verify.json", "w") as f:
        json.dump(out, f, sort_keys=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""K3223 k-fold CRT product lemma — verifier.

LEMMA (proved in K3223; this script is the finite computed check):
  For pairwise coprime odd m_1..m_k, N = prod(m_r), the k-fold grid product
    C = { x[i_1..i_k] = a^1_{i_1} xor ... xor a^k_{i_k} : a^r in E_{m_r} }
  (E_m = even-weight code of length m) is, under the CRT relabel
    t = sum_r (N/m_r) * inv(N/m_r, m_r) * i_r  (mod N),
  a cyclic code of length N with defining set
    S = {0} u { t != 0 : #{r : t mod m_r = 0} <= k-2 },
  dim C = sum(m_r - 1) = N - |S|, and dual
    C^perp = { v : for each r, the fiber sums over the other k-1 coords
                     are constant across i_r }.
  k=1 recovers E_n = cyclic with defining set {0} (gen x+1);
  k=2 recovers K3222 (S = complement of the axes u {0}).

Boundary probes:
  (P1) gcd != 1: E_3 x E_3 (length 9, dim 4) — full Aut enumeration;
       C is permutation-equivalent to a cyclic code iff Aut(C) contains a
       9-cycle. Also compares weight distributions with the two cyclic
       [9,4] codes (g in {(x+1)^3(x^2+x+1), (x+1)(x^2+x+1)^2}).
  (P2) even factor: E_2 x E_n (n odd) == the antipodal-constant code
       {w : w_t = w_{t+n}} in CRT coordinates = cyclic with generator
       x^n + 1; verified for n = 3, 5 (set equality + shift invariance).
  (P3) E_2 x E_2 == repetition code {0000, 1111} (kernel = {(11,11)},
       both factors even).

All codes are constructed from first principles; no external data.
Deterministic pure Python 3. GF(2^L) built from an irreducible polynomial
found by Frobenius testing (no hardcoded polynomial).
"""

import itertools
import json
import time

OUT_JSON = "/home/user/work/product_kfold_lemma.json"
OUT_LOG = "/home/user/work/product_kfold_lemma.log"

log_lines = []


def log(s):
    print(s)
    log_lines.append(s)


def pc(x):
    return bin(x).count("1")


def prod(ms):
    r = 1
    for m in ms:
        r *= m
    return r


def inv(a, m):
    a %= m
    for b in range(m):
        if (a * b) % m == 1:
            return b
    raise ValueError("not invertible")


def even_words(m):
    return [w for w in range(1 << m) if pc(w) % 2 == 0]


# ---------------------------------------------------------------- GF(2^L)
def polymul_mod(a, b, L, mod):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> L) & 1:
            a ^= mod
    return r


def polypow_x(e, L, mod):
    result = 1
    base = 2
    while e:
        if e & 1:
            result = polymul_mod(result, base, L, mod)
        base = polymul_mod(base, base, L, mod)
        e >>= 1
    return result


def prime_factors(n):
    fs = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d)
            n //= d
        d += 1
    if n > 1:
        fs.add(n)
    return sorted(fs)


def find_irred(L):
    """smallest irreducible x^L + ... + 1 over GF(2) (Frobenius test)."""
    divs = [L // p for p in prime_factors(L)]
    for low in range(1, 1 << L, 2):  # constant term 1
        mod = (1 << L) | low
        if polypow_x(1 << L, L, mod) != 2:
            continue
        if all(polypow_x(1 << d, L, mod) != 2 for d in divs):
            return mod
    raise RuntimeError("no irreducible found")


class GF2:
    def __init__(self, L):
        self.L = L
        self.mod = find_irred(L)
        self.order = (1 << L) - 1
        self.pf = prime_factors(self.order)
        self._prim = self._find_primitive()
        n = self.order
        self.exp = [1] * (n + 1)
        x = 1
        for i in range(n):
            self.exp[i] = x
            x = self._mul(x, self._prim)
        assert x == 1
        self.exp[n] = 1
        self.log = [0] * (1 << L)
        for i in range(n):
            self.log[self.exp[i]] = i

    def _mul(self, a, b):
        return polymul_mod(a, b, self.L, self.mod)

    def _pow(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self._mul(r, a)
            a = self._mul(a, a)
            e >>= 1
        return r

    def _find_primitive(self):
        n = self.order
        for g in range(2, 1 << self.L):
            if all(self._pow(g, n // q) != 1 for q in self.pf):
                return g
        raise RuntimeError


# ------------------------------------------------------------ product code
def crt_coeffs(ms):
    N = prod(ms)
    return [(N // ms[r]) * inv(N // ms[r], ms[r]) % N for r in range(len(ms))]


def pos_map(ms, order="crt"):
    """map grid multi-index -> position (int index into the word)."""
    k = len(ms)
    strides = []
    if order == "rowmajor":
        s = 1
        for m in reversed(ms):
            strides.append(s)
            s *= m
        strides.reverse()
        return lambda idx: sum(strides[r] * idx[r] for r in range(k))
    coeffs = crt_coeffs(ms)
    N = prod(ms)
    return lambda idx: sum(coeffs[r] * idx[r] for r in range(k)) % N


def build_product_words(ms, order="crt"):
    """all words of the k-fold product code, as N-bit ints (bit = position)."""
    k = len(ms)
    N = prod(ms)
    t_of = pos_map(ms, order)
    ews = [even_words(m) for m in ms]
    words = set()
    for combo in itertools.product(*ews):
        sup = [frozenset(ir for ir in range(ms[r]) if (combo[r] >> ir) & 1)
               for r in range(k)]
        w = 0
        for idx in itertools.product(*[range(m) for m in ms]):
            c = 0
            for r in range(k):
                if idx[r] in sup[r]:
                    c ^= 1
            if c:
                w |= 1 << t_of(idx)
        words.add(w)
    return words


def basis_words(ms, order="crt"):
    """basis of the product code: (r, j) -> a^r = e_{0,j}, others 0."""
    k = len(ms)
    t_of = pos_map(ms, order)
    basis = []
    for r in range(k):
        for j in range(1, ms[r]):
            w = 0
            for idx in itertools.product(*[range(m) for m in ms]):
                if idx[r] in (0, j):
                    w |= 1 << t_of(idx)
            basis.append(w)
    return basis


def predicted_S(ms):
    k = len(ms)
    N = prod(ms)
    S = {0}
    for t in range(1, N):
        zeros = sum(1 for m in ms if t % m == 0)
        if zeros <= k - 2:
            S.add(t)
    return S


def eval_word_at(word, powtab_row):
    acc = 0
    wp = word
    while wp:
        low = wp & -wp
        acc ^= powtab_row[low.bit_length() - 1]
        wp ^= low
    return acc


def make_powtab(gf, alpha, N):
    la = gf.log[alpha]
    return [gf.exp[(la * ((t * tp) % N)) % gf.order] for t in range(N)
            for tp in range(N)] or None


def make_powtab2(gf, alpha, N):
    la = gf.log[alpha]
    tab = []
    for t in range(N):
        tab.append([gf.exp[(la * ((t * tp) % N)) % gf.order] for tp in range(N)])
    return tab


# ------------------------------------------------------------- GF(2) RREF
def rref_nullspace(rows, ncols):
    rows = list(rows)
    pivots = []
    r = 0
    for c in range(ncols):
        pr = None
        for i in range(r, len(rows)):
            if (rows[i] >> c) & 1:
                pr = i
                break
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
        pivots.append(c)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(ncols) if c not in set(pivots)]
    basis = []
    for f in free:
        v = 1 << f
        for i, c in enumerate(pivots):
            if (rows[i] >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return basis, pivots


def unit_test_rref():
    b, _ = rref_nullspace([0b11], 2)
    assert len(b) == 1 and b[0] == 0b11, b
    b, _ = rref_nullspace([0b01, 0b10], 2)
    assert b == []
    b, _ = rref_nullspace([0b011, 0b100], 3)
    assert len(b) == 1 and b[0] == 0b011, b
    return True


# ------------------------------------------------------------------ checks
def check_kfold(ms, full_words=False):
    k = len(ms)
    N = prod(ms)
    dim = sum(m - 1 for m in ms)
    res = {"ms": list(ms), "k": k, "N": N, "dim": dim}

    words = build_product_words(ms, order="crt")
    res["injective"] = len(words) == (1 << dim)
    res["n_words"] = len(words)

    mask = (1 << N) - 1

    def rot(w):
        return ((w << 1) & mask) | (w >> (N - 1))

    basis = basis_words(ms)
    assert len(basis) == dim
    res["shift_invariant_basis"] = all(rot(b) in words for b in basis)
    if len(words) <= 8192:
        res["shift_invariant_all_words"] = all(rot(w) in words for w in words)
        res["shift_invariant"] = res["shift_invariant_all_words"]
    else:
        res["shift_invariant"] = res["shift_invariant_basis"]

    S = predicted_S(ms)
    res["S_size"] = len(S)
    res["dim_counting_ok"] = (N - len(S)) == dim
    res["S_cyclotomic_closed"] = all(((2 * t) % N) in S for t in S)

    L = 1
    while pow(2, L, N) != 1:
        L += 1
        assert L < 64
    res["gf_degree"] = L

    t0 = time.time()
    gf = GF2(L)
    alpha = gf._pow(gf._prim, gf.order // N)
    assert gf._pow(alpha, N) == 1
    for q in prime_factors(N):
        assert gf._pow(alpha, N // q) != 1
    powtab = make_powtab2(gf, alpha, N)

    zeroset = set()
    for t in range(N):
        if all(eval_word_at(b, powtab[t]) == 0 for b in basis):
            zeroset.add(t)
    res["zeroset_from_basis_equals_S"] = (zeroset == S)

    if full_words and len(words) <= 8192:
        ok = True
        for t in S:
            row = powtab[t]
            for w in words:
                if eval_word_at(w, row) != 0:
                    ok = False
                    break
            if not ok:
                break
        res["all_words_vanish_on_S"] = ok
        wit = True
        for t in range(N):
            if t in S:
                continue
            row = powtab[t]
            if not any(eval_word_at(w, row) != 0 for w in words):
                wit = False
                break
        res["witness_outside_S_all"] = wit

    dual_basis, piv = rref_nullspace(basis, N)
    res["dual_dim"] = len(dual_basis)
    res["dual_dim_matches_S_size"] = len(dual_basis) == len(S)
    fiber_ok = True
    for v in dual_basis:
        sums = [{i: 0 for i in range(ms[r])} for r in range(k)]
        for t in range(N):
            if (v >> t) & 1:
                for r in range(k):
                    sums[r][t % ms[r]] ^= 1
        for r in range(k):
            if len(set(sums[r].values())) != 1:
                fiber_ok = False
    res["dual_fiber_char_ok"] = fiber_ok
    res["eval_time_s"] = round(time.time() - t0, 1)
    return res


# --------------------------------------------------- P1: E_3 x E_3 (gcd 3)
def probe_E3xE3():
    ms = (3, 3)
    N = 9
    words = build_product_words(ms, order="rowmajor")
    res = {"probe": "E3xE3_gcd_ne_1", "n_words": len(words), "dim": 4}
    wts = {}
    for w in words:
        wts[pc(w)] = wts.get(pc(w), 0) + 1
    res["weight_dist"] = {str(kk): v for kk, v in sorted(wts.items())}

    # Aut(C) by brute force over all 9! permutations (rare weights first)
    order = sorted(words, key=lambda w: (wts[pc(w)], w))
    wset = words
    aut = []
    for perm in itertools.permutations(range(9)):
        ok = True
        for w in order:
            nw = 0
            for src in range(9):
                if (w >> src) & 1:
                    nw |= 1 << perm[src]
            if nw not in wset:
                ok = False
                break
        if ok:
            aut.append(perm)
    res["aut_size"] = len(aut)

    def is_full_cycle(p):
        seen = {0}
        x = p[0]
        while x != 0:
            seen.add(x)
            x = p[x]
        return len(seen) == 9

    n9 = sum(1 for p in aut if is_full_cycle(p))
    res["aut_full_cycles_9"] = n9
    res["cyclic_equivalent"] = n9 > 0

    # the two cyclic [9,4] codes for weight-distribution comparison
    def polymul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
        return r

    x1 = 0b11   # x+1
    x2 = 0b111  # x^2+x+1
    g1 = polymul(polymul(polymul(x1, x1), x1), x2)   # (x+1)^3 (x^2+x+1)
    g2 = polymul(x1, polymul(x2, x2))                # (x+1)(x^2+x+1)^2
    assert pc(g1) >= 2 and g1 < (1 << 9) and bin(g1).count("1") >= 0

    def cyclic_words(g, N, deg_g):
        ws = set()
        for m in range(1 << (N - deg_g)):
            w = 0
            for i in range(N - deg_g):
                if (m >> i) & 1:
                    w ^= g << i
            w2 = 0
            for b in range(N * 2):
                if (w >> b) & 1:
                    w2 ^= 1 << (b % N)
            ws.add(w2)
        return ws

    for name, g in (("g1_(x+1)^3(x^2+x+1)", g1), ("g2_(x+1)(x^2+x+1)^2", g2)):
        deg_g = g.bit_length() - 1
        cw = cyclic_words(g, 9, deg_g)
        wd = {}
        for w in cw:
            wd[pc(w)] = wd.get(pc(w), 0) + 1
        res[f"cyclic9_{name}_size"] = len(cw)
        res[f"cyclic9_{name}_weight_dist"] = {str(kk): v for kk, v in sorted(wd.items())}
        res[f"cyclic9_{name}_wd_match_E3xE3"] = (wd == wts)
    return res


# --------------------------------------------------- P2: E_2 x E_n (n odd)
def probe_E2xEn(n):
    ms = (2, n)
    N = 2 * n
    words = build_product_words(ms, order="crt")
    # antipodal-constant code in CRT coordinates:
    # t(1,j) = t(0,j) + n (mod 2n), so column-constant == w_t = w_{t+n}
    anti = set()
    for u in range(1 << n):
        w = 0
        for j in range(n):
            if (u >> j) & 1:
                w |= 1 << j
                w |= 1 << (j + n)
        anti.add(w)
    mask = (1 << N) - 1
    shift_ok = all((((w << 1) & mask) | (w >> (N - 1))) in words for w in words)
    return {
        "probe": f"E2xE{n}",
        "n_words": len(words),
        "equals_antipodal_constant": words == anti,
        "dim": (len(words).bit_length() - 1),
        "expected_dim": n,
        "shift_invariant": shift_ok,
    }


def probe_E2xE2():
    # both factors even: kernel = {(11,11)} -> image = repetition
    words = set()
    for a in (0b00, 0b11):
        for b in (0b00, 0b11):
            w = 0
            for i in range(2):
                for j in range(2):
                    if (((a >> i) & 1) ^ ((b >> j) & 1)):
                        w |= 1 << (2 * i + j)
            words.add(w)
    return {"probe": "E2xE2", "words_sorted": sorted(words),
            "equals_repetition": words == {0, 0b1111}}


def main():
    assert unit_test_rref()
    log("RREF unit tests: PASS")
    results = {"lemma": ("E_{m1} x ... x E_{mk} (pairwise coprime odd) is cyclic of "
                         "length N with defining set {0} u {t != 0: at most k-2 of the "
                         "residues t mod m_r are 0}; dim = sum(m_r-1); dual = "
                         "fiber-sums constant per direction")}

    r53 = check_kfold((5, 3), full_words=True)
    log(f"(5,3) k=2 regression: N=15 dim={r53['dim']} shift={r53['shift_invariant']} "
        f"|S|={r53['S_size']} zeroset==S: {r53['zeroset_from_basis_equals_S']} "
        f"all_words_vanish={r53.get('all_words_vanish_on_S')} "
        f"witness_outside={r53.get('witness_outside_S_all')} "
        f"dual_char={r53['dual_fiber_char_ok']} dim_cnt={r53['dim_counting_ok']}")
    results["k2_regression_5_3"] = r53

    r357 = check_kfold((3, 5, 7), full_words=True)
    log(f"(3,5,7) k=3: N=105 dim={r357['dim']} shift={r357['shift_invariant']} "
        f"|S|={r357['S_size']} zeroset==S: {r357['zeroset_from_basis_equals_S']} "
        f"all_words_vanish={r357.get('all_words_vanish_on_S')} "
        f"witness_outside={r357.get('witness_outside_S_all')} "
        f"dual_char={r357['dual_fiber_char_ok']} dim_cnt={r357['dim_counting_ok']} "
        f"gf=L={r357['gf_degree']} eval={r357['eval_time_s']}s")
    results["k3_3_5_7"] = r357

    r3511 = check_kfold((3, 5, 11), full_words=False)
    log(f"(3,5,11) k=3: N=165 dim={r3511['dim']} shift(basis)={r3511['shift_invariant']} "
        f"|S|={r3511['S_size']} zeroset==S: {r3511['zeroset_from_basis_equals_S']} "
        f"dual_char={r3511['dual_fiber_char_ok']} dim_cnt={r3511['dim_counting_ok']} "
        f"gf=L={r3511['gf_degree']} eval={r3511['eval_time_s']}s")
    results["k3_3_5_11"] = r3511

    r3 = check_kfold((3,), full_words=True)
    log(f"(3,) k=1: N=3 dim={r3['dim']} |S|={r3['S_size']} "
        f"zeroset==S: {r3['zeroset_from_basis_equals_S']} shift={r3['shift_invariant']} "
        f"dual_char={r3['dual_fiber_char_ok']}")
    results["k1_3"] = r3

    p1 = probe_E3xE3()
    log(f"E3xE3 (gcd=3): words={p1['n_words']} Aut={p1['aut_size']} "
        f"full 9-cycles={p1['aut_full_cycles_9']} cyclic_equiv={p1['cyclic_equivalent']} "
        f"wd={p1['weight_dist']} "
        f"cyc9 g1 wd_match={p1['cyclic9_g1_(x+1)^3(x^2+x+1)_wd_match_E3xE3']} "
        f"cyc9 g2 wd_match={p1['cyclic9_g2_(x+1)(x^2+x+1)^2_wd_match_E3xE3']}")
    results["probe_E3xE3"] = p1

    p2a = probe_E2xEn(3)
    log(f"E2xE3: words={p2a['n_words']} equals_antipodal={p2a['equals_antipodal_constant']} "
        f"dim={p2a['dim']} shift={p2a['shift_invariant']}")
    p2b = probe_E2xEn(5)
    log(f"E2xE5: words={p2b['n_words']} equals_antipodal={p2b['equals_antipodal_constant']} "
        f"dim={p2b['dim']} shift={p2b['shift_invariant']}")
    results["probe_E2xEn"] = [p2a, p2b]

    p3 = probe_E2xE2()
    log(f"E2xE2: equals_repetition={p3['equals_repetition']}")
    results["probe_E2xE2"] = p3

    ok = (r53["zeroset_from_basis_equals_S"] and r53["shift_invariant"]
          and r53["dual_fiber_char_ok"] and r53["dim_counting_ok"]
          and r53.get("all_words_vanish_on_S") and r53.get("witness_outside_S_all")
          and r357["zeroset_from_basis_equals_S"] and r357["shift_invariant"]
          and r357["dual_fiber_char_ok"] and r357["dim_counting_ok"]
          and r357.get("all_words_vanish_on_S") and r357.get("witness_outside_S_all")
          and r3511["zeroset_from_basis_equals_S"] and r3511["shift_invariant"]
          and r3511["dual_fiber_char_ok"] and r3511["dim_counting_ok"]
          and r3["zeroset_from_basis_equals_S"] and r3["dual_fiber_char_ok"]
          and p2a["equals_antipodal_constant"] and p2a["shift_invariant"]
          and p2b["equals_antipodal_constant"] and p2b["shift_invariant"]
          and p3["equals_repetition"])
    log("ALL OK" if ok else "FAILURES PRESENT")
    results["all_ok"] = bool(ok)

    with open(OUT_JSON, "w") as f:
        json.dump(results, f, indent=1)
    with open(OUT_LOG, "w") as f:
        f.write("\n".join(log_lines) + "\n")
    log(f"-> {OUT_JSON}")


if __name__ == "__main__":
    main()

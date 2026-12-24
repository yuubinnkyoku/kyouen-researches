#!/usr/bin/env python3
"""K3225 even-factor products — verifier.

THEOREM (proved in K3225; this script is the finite computed check):
  For gcd(m,n) = 1 (ANY parity), the grid product E_m x E_n is
  permutation-equivalent to a cyclic code: the CRT diagonal shift
  (i,j) -> (i+1,j+1) is an N = mn cycle preserving the code.
  For m,n both odd this is K3222 (defining set = complement of axes).
  For even factors, N is even, x^N + 1 is a perfect 2^v power
  (v = v_2(N)), and the cyclic code is repeated-root: the generator
  must be computed directly (min-degree nonzero word).

Computed results verified here:
  (A) E_2 x E_n for n = 2..7 (ALL n, including gcd(2,n)=2):
      image == {(u,u) : u in E_n + span(1_n)}  (antipodal code),
      shift-invariant, generator = x^n + 1 (n odd, dim n) or
      (x^n+1)(x+1) (n even, dim n-1); every word is a multiple of g
      mod x^{2n}+1.
  (B) E_4 x E_3 (N=12, dim 5): shift-invariant under CRT relabel;
      generator g (deg 7) found as min-degree word; every word a
      multiple of g; g | x^12+1; g factored as (x+1)^a (x^2+x+1)^b.
  (C) E_4 x E_5 (N=20, dim 7): same; g (deg 13) vs
      (x+1)^a (x^4+x^3+x^2+x+1)^b.
  (D) E_6 x E_5 (N=30, dim 9): shift-invariance + g (deg 21) +
      g | x^30+1 + all words multiples (factorization reported as hex).

Deterministic pure Python 3, no external data, no kit imports.
"""

import itertools
import json

OUT_JSON = "/home/user/work/even_product_cyclic.json"
OUT_LOG = "/home/user/work/even_product_cyclic.log"

log_lines = []


def log(s):
    print(s)
    log_lines.append(s)


def pc(x):
    return bin(x).count("1")


def inv(a, m):
    a %= m
    for b in range(m):
        if (a * b) % m == 1:
            return b
    raise ValueError("not invertible (gcd != 1)")


def even_words(m):
    return [w for w in range(1 << m) if pc(w) % 2 == 0]


def crt_coeffs2(m, n):
    N = m * n
    return ((N // m) * inv(N // m, m) % N, (N // n) * inv(N // n, n) % N)


def build_product2(m, n, order="crt"):
    """words of E_m x E_n as N-bit ints."""
    N = m * n
    if order == "rowmajor":
        def t_of(i, j):
            return i * n + j
    else:
        c1, c2 = crt_coeffs2(m, n)

        def t_of(i, j):
            return (c1 * i + c2 * j) % N
    ews_m = even_words(m)
    ews_n = even_words(n)
    words = set()
    for a in ews_m:
        sa = frozenset(i for i in range(m) if (a >> i) & 1)
        for b in ews_n:
            sb = frozenset(j for j in range(n) if (b >> j) & 1)
            w = 0
            for i in range(m):
                ai = 1 if i in sa else 0
                for j in range(n):
                    if ai ^ (1 if j in sb else 0):
                        w |= 1 << t_of(i, j)
            words.add(w)
    return words


def polydivmod(num, den):
    """GF(2) polynomial division: (q, r) with num = q*den + r, deg r < deg den."""
    dn = den.bit_length() - 1
    r = num
    q = 0
    while r.bit_length() - 1 >= dn and r:
        d = r.bit_length() - 1 - dn
        q ^= 1 << d
        r ^= den << d
    return q, r


def polymul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def reduce_mod_xNp1(w, N):
    """w mod (x^N + 1): fold bit b -> b mod N (x^N = 1 in GF(2))."""
    w2 = 0
    for b in range(w.bit_length()):
        if (w >> b) & 1:
            w2 ^= 1 << (b % N)
    return w2


def unit_test_polydiv():
    # x^3+1 divided by x+1: q = x^2+x, r = 1? (x^3+1) = (x+1)(x^2+x+1) + 0
    q, r = polydivmod(0b1001, 0b11)
    assert r == 0 and q == 0b111, (bin(q), bin(r))
    # x^2+1 divided by x+1: (x+1)^2 = x^2+1 -> r = 0, q = x+1
    q, r = polydivmod(0b101, 0b11)
    assert r == 0 and q == 0b11
    # x^2+x divided by x+1: q = x, r = 0
    q, r = polydivmod(0b110, 0b11)
    assert r == 0 and q == 0b10
    # x^2 divided by x+1: q = x+1? x^2 = (x+1)x + x -> ... x^2 = (x+1)(x+1) + 1
    q, r = polydivmod(0b100, 0b11)
    assert r == 1, (bin(q), bin(r))
    return True


def find_generator(words, N):
    """min-degree nonzero word (monic by construction)."""
    best = None
    for w in words:
        if w == 0:
            continue
        if best is None or w.bit_length() < best.bit_length():
            best = w
    return best


def check_all_multiples(words, g, N):
    for w in words:
        _, r = polydivmod(reduce_mod_xNp1(w, N), g)
        if r != 0:
            return False
    return True


def factor_multiplicity(g, f):
    """largest e with f^e | g."""
    e = 0
    cur = g
    while True:
        q, r = polydivmod(cur, f)
        if r != 0:
            break
        cur = q
        e += 1
    return e


def check_e2xn(n):
    m = 2
    N = 2 * n
    words = build_product2(m, n, order="rowmajor")
    # predicted image: {(u,u) : u in E_n + span(1_n)} = doubling of
    # E_n + (1_n if n even else nothing) ... E_n + span(1_n):
    # n odd -> all words; n even -> E_n
    en = even_words(n)
    if n % 2 == 1:
        us = list(range(1 << n))
        g_pred = (1 << n) | 1          # x^n + 1
        dim_pred = n
    else:
        us = en
        g_pred = polymul((1 << n) | 1, 0b11)  # (x^n+1)(x+1)
        dim_pred = n - 1
    img_pred = set()
    for u in us:
        img_pred.add(u | (u << n))
    res = {"case": f"E2xE{n}", "N": N, "n_words": len(words),
           "dim": len(words).bit_length() - 1, "dim_pred": dim_pred,
           "image_equals_prediction": words == img_pred}
    mask = (1 << N) - 1
    res["shift_invariant"] = all(
        (((w << 1) & mask) | (w >> (N - 1))) in words for w in words)
    g = find_generator(words, N)
    res["generator_hex"] = hex(g)
    res["generator_degree"] = g.bit_length() - 1
    res["generator_matches_prediction"] = (g == g_pred)
    res["all_words_multiples_of_g"] = check_all_multiples(words, g, N)
    # g | x^N + 1
    xNp1 = (1 << N) | 1
    _, r = polydivmod(xNp1, g)
    res["g_divides_xNp1"] = (r == 0)
    return res


def check_even_product(m, n, factors):
    """factors: list of irreducible factor polys of x^N+1 (for reporting)."""
    N = m * n
    dim = (m - 1) + (n - 1)
    words = build_product2(m, n, order="crt")
    res = {"case": f"E{m}xE{n}", "N": N, "dim": dim,
           "n_words": len(words), "injective": len(words) == (1 << dim)}
    mask = (1 << N) - 1
    res["shift_invariant"] = all(
        (((w << 1) & mask) | (w >> (N - 1))) in words for w in words)
    g = find_generator(words, N)
    res["generator_hex"] = hex(g)
    res["generator_degree"] = g.bit_length() - 1
    res["degree_matches_N_minus_dim"] = (g.bit_length() - 1) == N - dim
    res["all_words_multiples_of_g"] = check_all_multiples(words, g, N)
    xNp1 = (1 << N) | 1
    _, r = polydivmod(xNp1, g)
    res["g_divides_xNp1"] = (r == 0)
    fac = {}
    for f, name in factors:
        fac[name] = factor_multiplicity(g, f)
    res["g_factor_multiplicities"] = fac
    return res


def main():
    assert unit_test_polydiv()
    log("polydiv unit tests: PASS")
    results = {"theorem": ("E_m x E_n with gcd(m,n)=1 is cyclic-equivalent for "
                           "ANY parity (CRT diagonal shift is an N-cycle "
                           "preserving the code). Odd-odd: K3222 defining set. "
                           "Even N: repeated-root cyclic; generator computed "
                           "directly.")}

    all_ok = True
    for n in range(2, 8):
        r = check_e2xn(n)
        ok = (r["image_equals_prediction"] and r["shift_invariant"]
              and r["generator_matches_prediction"]
              and r["all_words_multiples_of_g"] and r["g_divides_xNp1"]
              and r["dim"] == r["dim_pred"])
        all_ok = all_ok and ok
        log(f"E2xE{n}: N={r['N']} dim={r['dim']} (pred {r['dim_pred']}) "
            f"image==pred: {r['image_equals_prediction']} "
            f"shift={r['shift_invariant']} g={r['generator_hex']} "
            f"g==pred: {r['generator_matches_prediction']} "
            f"multiples={r['all_words_multiples_of_g']} g|x^N+1: {r['g_divides_xNp1']}")
        results[f"E2xE{n}"] = r

    x1 = 0b11          # x+1
    x2q = 0b111         # x^2+x+1
    phi5 = 0b11111      # x^4+x^3+x^2+x+1

    r43 = check_even_product(4, 3, [(x1, "x+1"), (x2q, "x2+x+1")])
    ok43 = (r43["injective"] and r43["shift_invariant"]
            and r43["all_words_multiples_of_g"] and r43["g_divides_xNp1"]
            and r43["degree_matches_N_minus_dim"])
    all_ok = all_ok and ok43
    log(f"E4xE3: N={r43['N']} dim={r43['dim']} shift={r43['shift_invariant']} "
        f"g={r43['generator_hex']} deg={r43['generator_degree']} "
        f"multiples={r43['all_words_multiples_of_g']} g|x^N+1: {r43['g_divides_xNp1']} "
        f"factors={r43['g_factor_multiplicities']}")
    results["E4xE3"] = r43

    r45 = check_even_product(4, 5, [(x1, "x+1"), (phi5, "x4+x3+x2+x+1")])
    ok45 = (r45["injective"] and r45["shift_invariant"]
            and r45["all_words_multiples_of_g"] and r45["g_divides_xNp1"]
            and r45["degree_matches_N_minus_dim"])
    all_ok = all_ok and ok45
    log(f"E4xE5: N={r45['N']} dim={r45['dim']} shift={r45['shift_invariant']} "
        f"g={r45['generator_hex']} deg={r45['generator_degree']} "
        f"multiples={r45['all_words_multiples_of_g']} g|x^N+1: {r45['g_divides_xNp1']} "
        f"factors={r45['g_factor_multiplicities']}")
    results["E4xE5"] = r45

    r65 = check_even_product(6, 5, [(x1, "x+1"), (x2q, "x2+x+1"), (phi5, "x4+x3+x2+x+1")])
    ok65 = (r65["injective"] and r65["shift_invariant"]
            and r65["all_words_multiples_of_g"] and r65["g_divides_xNp1"]
            and r65["degree_matches_N_minus_dim"])
    all_ok = all_ok and ok65
    log(f"E6xE5: N={r65['N']} dim={r65['dim']} shift={r65['shift_invariant']} "
        f"g={r65['generator_hex']} deg={r65['generator_degree']} "
        f"multiples={r65['all_words_multiples_of_g']} g|x^N+1: {r65['g_divides_xNp1']} "
        f"factors={r65['g_factor_multiplicities']}")
    results["E6xE5"] = r65

    log("ALL OK" if all_ok else "FAILURES PRESENT")
    results["all_ok"] = bool(all_ok)

    with open(OUT_JSON, "w") as f:
        json.dump(results, f, indent=1)
    with open(OUT_LOG, "w") as f:
        f.write("\n".join(log_lines) + "\n")
    log(f"-> {OUT_JSON}")


if __name__ == "__main__":
    main()

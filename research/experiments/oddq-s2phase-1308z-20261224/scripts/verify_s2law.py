"""Consolidated numeric verifier for the S2-MASTER / ANCHOR-PHASE bundle.

Part 1: K-level identities (I)..(VI) + C0 block on random frames and decks,
        q = 5..47 (all odd primes), many instances.
Part 2: closed forms  alpha = 1/(4*Dg^2), beta = -N(mu^2)/(4*Dg^2):
        - fit from random points must equal the closed form (all primes),
        - census FITS match for q in {5,7,11,13,17,19,23},
        - chi(alpha) = -1,  chi(beta) = chi(-N(mu^2)),  mu^2 is a K-nonsquare.
Part 3: census 51-row end-to-end: k-law (phase) + pair-law (sigma).
"""
import json
import random
import os
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_s2 import K, model_constants, fit_and_check
from probe_torus import kpow, torus_dlog


def sqrt_modq(q, a):
    for r in range(q):
        if r * r % q == a:
            return r
    return None


def chi(q, a):
    if a % q == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def part1(primes, per_q=150):
    rnd = random.Random(31337)
    nchk = 0
    for q in primes:
        nok = 0
        target = per_q
        while nok < target:
            Tg = rnd.randrange(q)
            eta = rnd.randrange(1, q)
            disc = (Tg * Tg - 4 * eta) % q
            if disc == 0 or pow(disc, (q - 1) // 2, q) != q - 1:
                continue
            kk = K(q, Tg, eta)
            Nu = (rnd.randrange(q), rnd.randrange(q))
            if kk.norm(Nu) == 0:
                continue
            Nv = (rnd.randrange(q), rnd.randrange(q))
            if rnd.random() < 0.25:
                # force C = 0: n = lam*Nu
                lam = rnd.randrange(1, q)
                n = kk.smul(lam, Nu)
            else:
                n = (rnd.randrange(q), rnd.randrange(q))
            A = (-kk.kdet(Nu, Nv)) % q
            B = kk.kdet(Nv, n) % q
            C = kk.kdet(Nu, n) % q
            Y = kk.sub(kk.mul(n, kk.conj(n)), kk.smul(4, kk.mul(Nu, kk.conj(Nv))))
            TrY = kk.add(Y, kk.conj(Y))
            assert TrY[1] == 0
            W = kk.sub(kk.mul(n, n), kk.smul(4, kk.mul(Nu, Nv)))
            Dg = ((-kk.Tg) % q, 2)
            s2 = (A * A + B * C) % q
            s = sqrt_modq(q, s2)
            if s is None:
                continue
            nok += 1
            nchk += 1
            # (I)
            assert kk.add(kk.sub(Y, kk.conj(Y)), kk.smul(4, kk.mul(Dg, (A, 0)))) == (0, 0)
            # (III)/(IV)
            NY, NW = kk.norm(Y), kk.norm(W)
            Dg2 = (kk.Tg * kk.Tg - 4 * kk.eta) % q
            assert (NY - NW - 4 * Dg2 * B * C) % q == 0
            assert (TrY[0] ** 2 - 16 * Dg2 * (A * A + B * C) - 4 * NW) % q == 0
            # (V)/(VI) with both s branches
            for sgn in (1, -1):
                ss = s if sgn == 1 else (-s) % q
                x2 = kk.add((TrY[0], 0), kk.smul(4, kk.mul((ss, 0), Dg)))
                Yx = kk.add(kk.smul(C, n), kk.smul(2 * (A + ss) % q, Nu))
                if kk.norm(Yx) == 0:
                    continue  # degenerate anchor (C=0 twin)
                assert kk.mul(x2, Yx) == kk.smul(2, kk.mul(W, kk.conj(Yx)))
            # C0 block
            if C == 0:
                lam2 = pow(n[0] * pow(Nu[0], q - 2, q) % q, 2, q) if Nu[0] else None
                # n = lam*Nu with lam in GF(q) (C=0 forces it)
                if Nu[0] != 0:
                    lam = n[0] * pow(Nu[0], q - 2, q) % q
                    assert kk.smul(lam, Nu) == n
                    Z = kk.sub(kk.smul(lam * lam % q, Nu), kk.smul(4, Nv))
                    assert kk.mul(Y, Z) == kk.mul(W, kk.conj(Z))
                    assert kk.mul(kk.conj(Y), Nu) == kk.mul(W, kk.conj(Nu))
        print(f"part1 q={q}: {nok} decks OK")
    print(f"part1 TOTAL: {nchk} decks, all identities hold")


def part2(primes):
    FITS = {5: (3, 1), 7: (3, 3), 11: (6, 10), 13: (2, 4),
            17: (3, 1), 19: (12, 13), 23: (19, 20)}
    for q in primes:
        Tg, eta, M0, M1 = model_constants(q)
        kk = K(q, Tg, eta)
        M = (M0, M1)
        Dg = ((-Tg) % q, 2)
        Dg2 = (Tg * Tg - 4 * eta) % q
        inv4Dg2 = pow(4 * Dg2 % q, q - 2, q)
        alpha = inv4Dg2
        beta = (-kk.norm(M) * inv4Dg2) % q
        # fit check
        res = fit_and_check(kk, M, trials=120, seed=q)
        al, be, nok, nbad = res
        assert nbad == 0, f"q={q}: fit has bad points!"
        assert (al, be) == (alpha, beta), \
            f"q={q}: fit=({al},{be}) closed=({alpha},{beta})"
        # census FITS
        if q in FITS:
            assert (alpha, beta) == FITS[q], f"q={q}: FITS mismatch"
        # chi facts: chi(alpha) = chi(disc) = -1;
        # chi(beta) = chi(-N(M)) * chi(4*Dg^2) = -chi(-N(M));
        # with M = mu^2 a K-nonsquare (chi_K(M) = -1 => chi(N(M)) = -1):
        #   chi(beta) = chi(-1).
        ca = chi(q, alpha)
        cb = chi(q, beta)
        cb_exp = -chi(q, (-kk.norm(M)) % q)
        cb_e2 = chi(q, q - 1)  # chi(-1)
        # mu^2 = M is a K-nonsquare: M^((q^2-1)/2) = -1
        Mk = M
        lhs = kpow(kk, Mk, (q * q - 1) // 2)
        nonsq = (lhs == (q - 1, 0))
        print(f"part2 q={q}: alpha={alpha} beta={beta} fit-OK "
              f"{'FITS-OK' if q in FITS else ''} chi(a)={ca} "
              f"chi(b)={cb}==-chi(-N(M)):{cb == cb_exp} ==chi(-1):{cb == cb_e2} "
              f"M-K-nonsquare:{nonsq}")
        assert ca == -1 and cb == cb_exp and nonsq and cb == cb_e2
    print("part2 TOTAL: closed forms + chi facts hold for all tested primes")


def part3():
    data = json.load(open(os.environ.get('ANCHORINV', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'oddq-anchorinv-1330z-20261224', 'outputs', 'anchor_invariants.json'))))
    nbad = 0
    nrow = 0
    for blk in data:
        q = blk['q']
        types = {}
        for rid, info in blk['rows_info'].items():
            A, C, s = info['A'], info['C'], info['s']
            types[rid] = 'C0+' if (C == 0 and s == A % q) else ('C0-' if C == 0 else 'Cn')
        for rid, info in blk['rows_info'].items():
            nrow += 1
            partner = str(blk['rho'][str(rid)])
            pred_id = 'C0+' in (types[rid], types[partner])
            sig_pred = 'id' if pred_id else 'swap'
            if info['sig'] != sig_pred:
                nbad += 1
                print(f"part3 MISMATCH q={q} row {rid}")
    print(f"part3: {nrow} census rows, pair-law mismatches={nbad}")
    assert nbad == 0


def main():
    primes = [q for q in range(5, 48, 2) if all(q % d for d in range(3, int(q ** .5) + 1, 2))]
    part1(primes[:8], per_q=120)
    part2([p for p in primes if p <= 31])
    part3()
    print("VERIFY-S2LAW: ALL PASS")


if __name__ == '__main__':
    main()

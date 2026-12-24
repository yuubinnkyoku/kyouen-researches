"""Extended structure probe for the TDEC deck identity (0630z lead 1).

Tests on RANDOM deck data in GF(q^2)^3 (no line origin):
  P1: C != 0, chi(A^2+BC) = +1  (s in GF(q)):  the deck identity
      Tr(n n^q - 4 Nu Nv^q) = Tr(m2 (W - 2s Nu)^(q-1))  and sign-independence.
  P2: C != 0, chi(A^2+BC) = -1  (s in GF(q^2)\\GF(q), s^2 = A^2+BC):
      does the identity still hold? (would extend the identity to
      twin-type decks, s the GF(q^2) square root)
  P3: C == 0 (n = lambda Nu):  t = Tr(m2 Nu^(q-1))/2 and
      Tr(m2 (lambda^2 Nu - 4 Nv)^(q-1))/2 against the deck t-value.
Basis {1, w}, w^2 = d nonresidue (identity is basis-independent).

Usage: python3 scripts/probe_deck_identity2.py q ntrials
"""
import sys, random

def build(q):
    d = next(x for x in range(2, q) if pow(x, (q-1)//2, q) == q-1)
    def mul(x, y):
        a, b = x; c, e = y
        return ((a*c + b*e*d) % q, (a*e + b*c) % q)
    def conj(x): return (x[0], (-x[1]) % q)
    return d, mul, conj

def main():
    q = int(sys.argv[1]); ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    d, mul, conj = build(q)
    def add(x, y): return ((x[0]+y[0]) % q, (x[1]+y[1]) % q)
    def sm(k, x): return (k*x[0] % q, k*x[1] % q)
    def det(x, y): return (x[0]*y[1] - x[1]*y[0]) % q
    def tr(x): return (2*x[0]) % q
    def inv(x):
        nrm = mul(x, conj(x)); assert nrm[1] == 0
        return sm(pow(nrm[0], -1, q), conj(x))
    def xq1(x):  # x^(q-1) = conj(x)/x
        return mul(conj(x), inv(x))
    rng = random.Random(999 + q)
    res = {'P1': [0, 0], 'P1s': [0, 0], 'P2': [0, 0], 'P3': [0, 0], 'P3b': [0, 0]}
    for _ in range(ntr):
        Nu = (rng.randrange(q), rng.randrange(q))
        n  = (rng.randrange(q), rng.randrange(q))
        Nv = (rng.randrange(q), rng.randrange(q))
        C = det(Nu, n)
        A = (-det(Nu, Nv)) % q
        B = det(Nv, n)
        D = (A*A + B*C) % q
        m2 = add(mul(n, n), sm(-4 % q, mul(Nu, Nv)))
        lhs = tr(add(mul(n, conj(n)), sm(-4 % q, mul(Nu, conj(Nv)))))
        if C == 0:
            # P3: n = lambda Nu, lambda in GF(q): find lambda s.t. n = lambda*Nu
            # (random data may not satisfy; force by constructing)
            lam = rng.randrange(q)
            n = sm(lam, Nu)
            C = det(Nu, n)  # = 0
            m2 = add(mul(n, n), sm(-4 % q, mul(Nu, Nv)))
            lhs = tr(add(mul(n, conj(n)), sm(-4 % q, mul(Nu, conj(Nv)))))
            if Nu == (0, 0) or m2 == (0, 0):
                continue
            r1 = tr(mul(m2, xq1(Nu)))
            y = add(sm(lam*lam % q, Nu), sm(-4 % q, Nv))
            if y == (0, 0):
                continue
            r2 = tr(mul(m2, xq1(y)))
            res['P3'][0 if r1 == lhs else 1] += 1
            res['P3b'][0 if r2 == lhs else 1] += 1
            continue
        if D == 0:
            continue
        chi = pow(D, (q-1)//2, q)
        # sqrt of D in GF(q^2): solve (u+v w)^2 = D
        # u^2 + d v^2 = D, 2uv = 0 -> u=0: d v^2 = D -> v^2 = D/d
        dd = pow(d, -1, q)
        if chi == 1:
            s = next(r for r in range(1, q) if r*r % q == D)
            s2 = (s, 0)
        else:
            # v^2 = D * dd  (D nonresidue, dd nonresidue -> product residue)
            Ddd = D*dd % q
            v = next(r for r in range(1, q) if r*r % q == Ddd)
            s2 = (0, v)
            assert mul(s2, s2) == (D, 0), (mul(s2, s2), D)
        W = add(sm(C, n), sm(2*A % q, Nu))
        xm = add(W, sm((-2 % q), mul(s2, Nu)))
        xp = add(W, sm(2, mul(s2, Nu)))
        if xm == (0, 0) or xp == (0, 0):
            continue
        rm = tr(mul(m2, xq1(xm)))
        rp = tr(mul(m2, xq1(xp)))
        key = 'P1' if chi == 1 else 'P2'
        res[key][0 if rm == lhs else 1] += 1
        if rm == lhs:
            res[key + 's' if key == 'P1' else key][0 if rp == lhs else 1] += 1 if key == 'P1' else 0
            if key == 'P1':
                pass
        # sign check separately
        if rm == lhs:
            skey = 'P1s' if key == 'P1' else 'P2s'
            if skey not in res: res[skey] = [0, 0]
            res[skey][0 if rp == lhs else 1] += 1
    for k in sorted(res):
        ok, bad = res[k]
        print('q=%d %s: ok=%d bad=%d' % (q, k, ok, bad))

if __name__ == '__main__':
    main()

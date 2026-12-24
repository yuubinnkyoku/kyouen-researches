"""Structure probe for the TDEC deck identity (0630z lead 1).

Question: does the deck identity
    Tr(n n^q - 4 Nu Nv^q) = Tr(m2 (W - 2s Nu)^(q-1))
(m2 = n^2 - 4 Nu Nv, W = C n + 2 A Nu, s^2 = A^2 + BC,
 A = -det(Nu,Nv), B = det(Nv,n), C = det(Nu,n)) hold for RANDOM deck
data in GF(q^2)^3 with C != 0 and chi(A^2+BC) = +1, i.e. with NO line
origin?  If yes, a direct proof is a pure GF(q)^6 polynomial identity
and the line geometry is dispensable; if no, the line constraints are
essential and a direct proof must use them.

The identity is basis-independent (a basis change of GF(q)/GF(q)-basis
scales A,B,C,s,W together and (.)^(q-1) kills GF(q)* factors), so we use
the basis {1, w}, w^2 = d = a fixed nonresidue.

Usage: python3 scripts/probe_deck_identity.py q ntrials
"""
import sys, random

def build(q):
    d = next(x for x in range(2, q) if pow(x, (q-1)//2, q) == q-1)
    def mul(x, y):
        a, b = x; c, e = y
        return ((a*c + b*e*d) % q, (a*e + b*c) % q)
    def conj(x):
        return (x[0], (-x[1]) % q)
    return d, mul, conj

def main():
    q = int(sys.argv[1]); ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    d, mul, conj = build(q)
    inv2 = pow(2, -1, q)
    def add(x, y): return ((x[0]+y[0]) % q, (x[1]+y[1]) % q)
    def sm(k, x): return (k*x[0] % q, k*x[1] % q)
    def det(x, y): return (x[0]*y[1] - x[1]*y[0]) % q
    def tr(x): return (2*x[0]) % q
    def powe(x, e):
        r = (1, 0); b = x
        while e:
            if e & 1: r = mul(r, b)
            b = mul(b, b); e >>= 1
        return r
    rng = random.Random(12345 + q)
    ok = 0; bad = 0; skip = 0; signok = 0
    for _ in range(ntr):
        Nu = (rng.randrange(q), rng.randrange(q))
        n  = (rng.randrange(q), rng.randrange(q))
        Nv = (rng.randrange(q), rng.randrange(q))
        C = det(Nu, n)
        if C == 0:
            skip += 1; continue
        A = (-det(Nu, Nv)) % q
        B = det(Nv, n)
        D = (A*A + B*C) % q
        if D == 0 or pow(D, (q-1)//2, q) != 1:
            skip += 1; continue
        s = pow(D, (q+1)//4, q)  # sqrt in GF(q), q odd prime (works if q%4==3 or via exponent? use table)
        # robust sqrt: table
        s = None
        for r in range(1, q):
            if r*r % q == D: s = r; break
        assert s is not None
        m2 = add(smul := sm(1, mul(n, n)), sm(-4 % q, mul(Nu, Nv)))
        W = add(sm(C, n), sm(2*A % q, Nu))
        xm = add(W, sm((-2*s) % q, Nu))
        xp = add(W, sm((2*s) % q, Nu))
        if xm == (0, 0) or xp == (0, 0):
            skip += 1; continue
        lhs = tr(add(mul(n, conj(n)), sm(-4 % q, mul(Nu, conj(Nv)))))
        # x^(q-1) = conj(x)/x ; need inverse
        def inv(x):
            nn = mul(x, conj(x))  # norm -> in GF(q), x=(a,b): a^2 - b^2 d
            nrm = (nn[0] - 0) % q  # conj product has b=0
            assert nn[1] == 0
            ni = pow(nrm, -1, q)
            return sm(ni, conj(x))
        rhs_m = tr(mul(m2, mul(conj(xm), inv(xm))))
        rhs_p = tr(mul(m2, mul(conj(xp), inv(xp))))
        if lhs == rhs_m:
            ok += 1
            if rhs_m == rhs_p: signok += 1
        else:
            bad += 1
            if bad <= 3:
                print('COUNTEREXAMPLE q=%d: Nu=%s n=%s Nv=%s lhs=%d rhs-=%d rhs+=%d' %
                      (q, Nu, n, Nv, lhs, rhs_m, rhs_p))
    print('q=%d trials=%d ok=%d bad=%d skip=%d sign-consistent=%d' % (q, ntr, ok, bad, skip, signok))

if __name__ == '__main__':
    main()

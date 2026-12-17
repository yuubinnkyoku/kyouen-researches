"""Self-tests of the scratch code itself (imports only my own w_c.py / w_d.py)."""

import itertools

import w_c
import w_d


def field_axioms(m):
    f = w_c.GF(m)
    elts = list(range(f.q))
    ok = True
    for a in elts:
        for b in elts:
            if f.mul(a, b) != f.mul(b, a):
                ok = False
            for c in elts:
                if f.mul(a, f.add(b, c)) != f.add(f.mul(a, b), f.mul(a, c)):
                    ok = False
                if f.mul(f.mul(a, b), c) != f.mul(a, f.mul(b, c)):
                    ok = False
    for a in elts[1:]:
        if f.mul(a, f.inv(a)) != 1:
            ok = False
    if m <= 3:                     # exhaustive: a^n runs through all nonzero elements
        a = 2 if f.q > 2 else 1
        if f.q > 2:
            vals = {f.pw(a, e) for e in range(f.q - 1)}
            if len(vals) != f.q - 1:
                ok = False
    return ok


def main():
    print("GF(2^m) axioms, m = 1..6:",
          {m: field_axioms(m) for m in range(1, 7)})
    for m in range(1, 7):
        f = w_c.GF(m)
        n = len(w_c.pg2(f))
        print("  |PG(2,F_%d)| = %d  (expected %d) %s"
              % (2 ** m, n, f.q * f.q + f.q + 1, "OK" if n == f.q * f.q + f.q + 1 else "BAD"))
    # Frobenius orbit sizes in PG(2,F_4)
    f = w_c.GF(2)
    seen, sizes = set(), {}
    for P in w_c.pg2(f):
        if P in seen:
            continue
        o = w_c.orbit(f, P)
        seen.update(o)
        sizes[len(o)] = sizes.get(len(o), 0) + 1
    print("PG(2,F_4) Frobenius orbit sizes:", sizes, "points covered:", len(seen))
    # enumerator test on PG(3,F_q): the linear form x+y+z+w must vanish on q^2+q+1 points
    for m in (1, 2, 3):
        g = w_d.GF(m)
        pts = w_d.pg3(g)
        lin = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
        zeros = sum(1 for P in pts if w_d.eval_poly(g, lin, P) == 0)
        exp = g.q * g.q + g.q + 1
        print("  |PG(3,F_%d)| = %d (expected %d); zeros of x+y+z+w = %d (expected %d) %s"
              % (2 ** m, len(pts), (g.q ** 4 - 1) // (g.q - 1), zeros, exp,
                 "OK" if zeros == exp and len(pts) == (g.q ** 4 - 1) // (g.q - 1) else "BAD"))


if __name__ == "__main__":
    main()

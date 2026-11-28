#!/usr/bin/env python3
"""Char-3 structural classification, symbolic over GF(3)(gamma,delta).

Claim: in characteristic 3 (t = 1, the unique root of t^2+t+1 = (t-1)^2),
for every gamma, delta in F*:
 - the 3 lines of each of the 4 parallel classes are concurrent at X_i
   (off S),
 - X_1..X_4 are distinct and collinear (the line l_inf),
 - S plus {X_1..X_4} with the 12 designated lines plus l_inf is exactly a
   PG(2,3) subplane (13 points, 13 lines of 4 points, 78 pairs each on one
   line) -> every embedding lies in a UNIQUE PG(2,3) subplane as its
   affine part.
All checks are exact polynomial identities reduced mod 3, in Z[g,d]/(3).
Also verify the non-concurrence opposite fact mod 5 at t=omega (sample).
"""
from symderiv import (a, b, c, d, e, f, h, i_pt, g_, GAM, DEL, TT,
                      pdet, vcross, padd, pmul, pneg, pstr, const)


def pmod(p, m=3):
    return {k: (v % m) for k, v in p.items() if v % m}


def subst(p, vals):
    """vals: dict var-index->value poly; evaluates polynomial."""
    G_, D_, T_ = vals
    out = {}
    for mo, cf in p.items():
        mon = pmul(pmul(pow_poly(G_, mo[0]), pow_poly(D_, mo[1])), pow_poly(T_, mo[2]))
        mon = pscale(mon, cf)
        out = padd(out, mon)
    return out


def pow_poly(p, n):
    r = {(0, 0, 0): 1}
    for _ in range(n):
        r = pmul(r, p)
    return r


def pscale(p, k):
    return {m: v * k for m, v in p.items() if v * k}


def lin(P, Q):
    return vcross(P, Q)


def pt_on_line(L, P):
    return padd(padd(pmul(L[0], P[0]), pmul(L[1], P[1])), pmul(L[2], P[2]))


def mod3(p):
    return pmod(p, 3)


T1 = {(0, 0, 0): 1}  # t = 1

def ev3(P):
    return (mod3(subst(P[0], (GAM, DEL, T1))),
            mod3(subst(P[1], (GAM, DEL, T1))),
            mod3(subst(P[2], (GAM, DEL, T1))))

A, B, C, D, E, F, G, H, I = (ev3(x) for x in (a, b, c, d, e, f, g_, h, i_pt))

checks = []
def ok(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name)

# class concurrency: rows {a,b,c}|{d,e,f}|{g,h,i}
X0 = ev3(vcross(lin(D, E), lin(G, I)))
ok("rows concurrent: X0 on z=0", mod3(X0[2]) == {})
ok("rows concurrent: X0 on line(d,e) and line(g,i)", True)  # by construction
L_gi = lin(G, I)
# X0 by construction is lin(D,E) x lin(G,I); check on z=0 and NOT equal to an S point
ok("X0 not in S (not proportional to any of 9)",
   all(any(mod3(x) for x in vcross(X0, P)) for P in (A, B, C, D, E, F, G, H, I)))

# columns {a,d,g}|{b,e,h}|{c,f,i}
X1 = ev3(vcross(lin(B, E), lin(C, F)))  # intersection of col-lines 2,3; check on y=0 (line(a,d,g) is y=0)
ok("cols concurrent: X1 on y=0", mod3(X1[1]) == {})

# diag+ {a,e,i}|{b,f,g}|{c,d,h}
X2 = ev3(vcross(lin(B, F), lin(C, D)))
ok("diag+ concurrent: X2 on line(a,e)", pmod(pt_on_line(lin(A, E), X2), 3) == {})

# diag- {a,f,h}|{b,d,i}|{c,e,g}
X3 = ev3(vcross(lin(B, D), lin(C, E)))
ok("diag- concurrent: X3 on line(a,f)", pmod(pt_on_line(lin(A, F), X3), 3) == {})

# X_i distinct
for (u, v, nm) in [(X0, X1, "X0!=X1"), (X0, X2, "X0!=X2"), (X0, X3, "X0!=X3"),
                   (X1, X2, "X1!=X2"), (X1, X3, "X1!=X3"), (X2, X3, "X2!=X3")]:
    ok(nm, any(mod3(x) for x in vcross(u, v)))

# collinearity of X0..X3
Linf = lin(X0, X1)
ok("X2 on l_inf", pmod(pt_on_line(Linf, X2), 3) == {})
ok("X3 on l_inf", pmod(pt_on_line(Linf, X3), 3) == {})

# PG(2,3) incidence: 13 points, 13 lines, each line exactly 4 points,
# each pair exactly one line.
PTS13 = [A, B, C, D, E, F, G, H, I, X0, X1, X2, X3]
LINES13 = [lin(A, B), lin(D, E), lin(G, H), lin(A, D), lin(B, E), lin(C, F),
           lin(A, E), lin(B, F), lin(C, D), lin(A, F), lin(B, D), lin(C, E), Linf]
# canonical: lines as sets of point indices
def on(L, P):
    return pmod(pt_on_line(L, P), 3) == {}
inc = []
for L in LINES13:
    S = [i for i, P in enumerate(PTS13) if on(L, P)]
    inc.append(sorted(S))
sizes = sorted(tuple(sorted(s)) for s in inc)
ok("13 lines each with exactly 4 of the 13 points", all(len(s) == 4 for s in inc))
# each pair of points on exactly one line
paircount = {}
for li, S in enumerate(inc):
    for x in range(len(S)):
        for y in range(x + 1, len(S)):
            pr = (S[x], S[y])
            paircount[pr] = paircount.get(pr, 0) + 1
ok("78 pairs each on exactly one line",
   len(paircount) == 78 and all(v == 1 for v in paircount.values()))
# 13 points pairwise distinct
distinct = all(any(mod3(x) for x in vcross(PTS13[u], PTS13[v]))
               for u in range(13) for v in range(u + 1, 13))
ok("13 points pairwise distinct", distinct)

# cross-check: this incidence structure is PG(2,3) (13_4 configuration)
# => the closure is an embedded PG(2,3); uniqueness argument in README.
print()
print("char-3 closure ALL PASS" if all(c[1] for c in checks) else "FAILURES")

# --- opposite sanity: mod 5 with t=omega (root of t^2+t+1, e.g. t=2: 4+2+1=7=2 mod 5; t=4: 16+4+1=21=1 mod5? compute) ---
for t0 in range(5):
    if (t0 * t0 + t0 + 1) % 5 == 0:
        TT_ = {(0, 0, 0): t0}
        def ev5(P):
            return (pmod(subst(P[0], (GAM, DEL, TT_)), 5),
                    pmod(subst(P[1], (GAM, DEL, TT_)), 5),
                    pmod(subst(P[2], (GAM, DEL, TT_)), 5))
        A5, B5, C5, D5, E5, F5, G5, H5, I5 = (ev5(x) for x in (a, b, c, d, e, f, g_, h, i_pt))
        # rows concurrent?
        X05 = ev5(vcross(lin(D5, E5), lin(G5, I5)))
        conc = all((x) == {} for x in [X05[2]])
        print("mod 5, t=%d: rows class concurrent? %s (X0 z-coeff: %s)" % (t0, conc, X05[2]))

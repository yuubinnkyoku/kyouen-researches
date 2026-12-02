"""Arithmetic / symbolic audit of K1524 Thm R, S and the K1518 4-ovoid orbit claims."""
import json, sympy as sp
from math import comb
from fractions import Fraction

R = {}
def log(*a): print(*a, flush=True)

q, m, v, N, d, NL = 7, 3, 400, 150, 16, 2450
e = N * d // 2
t = 400                      # triangles = lines (every edge lies on exactly one line)

# ---- moment conditions forced by the design -----------------------------------
S1 = -d                       # sum_{i>=2} lambda
S2 = 2 * e - d * d            # sum lambda^2
S3 = 6 * t - d ** 3           # sum lambda^3
log("forced moments: S1=%d S2=%d S3=%d" % (S1, S2, S3))
assert (S1, S2, S3) == (-16, 2144, -1696)

# ---- Thm Q coefficients at m=3 ------------------------------------------------
coef = [comb(j, 2) * comb(2 * m - j, 2) if j <= 2 * m else 0 for j in range(2 * m + 1)]
log("Thm Q coefficients j=0..6:", coef)

# ---- ghost family: n_j = n_{6-j}, moments -------------------------------------
a, b, c, ee = sp.symbols('n0 n1 n2 n3')
n = [a, b, c, ee, c, b, a]
eq_sum = sp.Eq(sum(n), NL)
eq_m1 = sp.Eq(sum(j * n[j] for j in range(2 * m + 1)), N * (q + 1) * (q - 1) // 2 * 2)
# sum j n_j = N * (# non-isotropic lines through a point) = N*((q^3-1)/(q-1) - (q+1))
nl_through = (q ** 3 - 1) // (q - 1) - (q + 1)
eq_m1 = sp.Eq(sum(j * n[j] for j in range(2 * m + 1)), N * nl_through)
eq_m2 = sp.Eq(sum(comb(j, 2) * n[j] for j in range(2 * m + 1)), comb(N, 2) - e)
sol = sp.solve([eq_sum, eq_m1, eq_m2], [c, ee], dict=True)[0]
log("solutions:", sol, "nl_through", nl_through)
c_s, e_s = sp.expand(sol[c]), sp.expand(sol[ee])

K4 = sp.expand(sum(comb(j, 4) * n[j] for j in range(2 * m + 1)))
c4 = sp.expand(sum(coef[j] * n[j] for j in range(2 * m + 1)))
K4_sub = sp.expand(K4.subs({c: c_s, ee: e_s}))
c4_sub = sp.expand(c4.subs({c: c_s, ee: e_s}))
log("K4 =", K4, "->", K4_sub, " (2625+6n0+n1 =", sp.expand(2625 + 6 * a + b), ")")
log("c4 =", c4, "->", c4_sub)
diff_R = sp.expand(c4_sub - (6 * K4_sub - 9450))
log("c4 - (6K4-9450) =", diff_R)
R["thmR_c4_minus_6K4"] = str(diff_R)

# tr A^4 = N d^2 + 2 sum_{x<y} c_xy + 4 sum_{x<y} C(c_xy,2); sum c_xy = N*C(d,2)
sum_c = N * comb(d, 2)
tr4 = N * d * d + 2 * sum_c + 4 * c4_sub
S4 = sp.expand(tr4 - 16 ** 4)
log("trA4 = 4c4 + 74400 =", sp.expand(4 * c4_sub + 74400), "; sum lambda^4 =", S4)
log("24K4-28936 =", sp.expand(24 * K4_sub - 28936), " equal:", sp.simplify(S4 - (24 * K4_sub - 28936)) == 0)
log("D = 17246775+7K4 =", sp.expand(17246775 + 7 * K4_sub))
R["S4_equals_24K4_minus"] = str(sp.expand(S4 - (24 * K4_sub - 28936)))
R["D_expr"] = str(sp.expand(17246775 + 7 * K4_sub))

# ---- exact enumeration of the integer ghost family ----------------------------
Ks, ghosts = [], 0
for n0 in range(0, 3000):
    for n1 in range(0, 3000):
        n2 = 2625 - 9 * n0 - 4 * n1
        if n2 < 0:
            continue
        n3 = 2450 - 2 * (n0 + n1 + n2)
        if n3 < 0:
            continue
        ghosts += 1
        K = 15 * n0 + 5 * n1 + n2
        assert K == 2625 + 6 * n0 + n1
        cc4 = 12 * n2 + 9 * n3
        assert cc4 == 6 * K - 9450, (n0, n1, n2, n3, cc4, K)
        Ks.append(K)
log("ghost family: %d points, K4 in [%d,%d], distinct %d" % (ghosts, min(Ks), max(Ks), len(set(Ks))))
log("=> sum lambda^4 in [%d,%d]" % (24 * min(Ks) - 28936, 24 * max(Ks) - 28936))
log("=> D in [%d,%d]" % (17246775 + 7 * min(Ks), 17246775 + 7 * max(Ks)))
R["ghost_count"] = ghosts
R["K4_range"] = [min(Ks), max(Ks)]
R["K4_distinct"] = len(set(Ks))
R["S4_range"] = [24 * min(Ks) - 28936, 24 * max(Ks) - 28936]
R["D_range"] = [17246775 + 7 * min(Ks), 17246775 + 7 * max(Ks)]

# c4 both ways on ghost vectors, incl. the certificate ghost
ghosts_to_test = {
    "certificate (231,134,10,1700,10,134,231)": (231, 134, 10, 1700, 10, 134, 231),
    "K4_min ghost": None, "K4_max ghost": None,
}
best = {}
for n0 in range(0, 3000):
    for n1 in range(0, 3000):
        n2 = 2625 - 9 * n0 - 4 * n1
        if n2 < 0: continue
        n3 = 2450 - 2 * (n0 + n1 + n2)
        if n3 < 0: continue
        K = 15 * n0 + 5 * n1 + n2
        if "min" not in best or K < best["min"][0]: best["min"] = (K, (n0, n1, n2, n3))
        if "max" not in best or K > best["max"][0]: best["max"] = (K, (n0, n1, n2, n3))
log("K4 min ghost", best["min"], " K4 max ghost", best["max"])
ghosts_to_test["K4_min ghost"] = best["min"][1]
ghosts_to_test["K4_max ghost"] = best["max"][1]
ghost_checks = {}
for tag, gh in ghosts_to_test.items():
    if len(gh) == 7:
        n0, n1, n2, n3 = gh[0], gh[1], gh[2], gh[3]
    else:
        n0, n1, n2, n3 = gh
    vec = [n0, n1, n2, n3, n2, n1, n0]
    s_n = sum(vec)
    s_j = sum(j * vec[j] for j in range(7))
    s_c2 = sum(comb(j, 2) * vec[j] for j in range(7))
    c4a = sum(coef[j] * vec[j] for j in range(7))
    K4a = sum(comb(j, 4) * vec[j] for j in range(7))
    ghost_checks[tag] = dict(vec=vec, sum_n=s_n, sum_j=s_j, sum_C2=s_c2, c4=c4a,
                             c4_minus_6K4=c4a - (6 * K4a - 9450), K4=K4a,
                             palindromic=all(vec[j] == vec[6 - j] for j in range(7)))
    log(tag, ghost_checks[tag])
R["ghost_checks"] = ghost_checks

# ---- Thm S: the explicit spectrum --------------------------------------------
mult = {-6: 32, -1: 22, 0: 38, 1: 25, 4: 1, 5: 17, 6: 14}
tot = sum(mult.values())
mom = [sum(k ** p * mm for k, mm in mult.items()) for p in range(1, 5)]
log("multiplicities sum=%d (need 149) moments=%s" % (tot, mom))
assert tot == 149 and mom == [-16, 2144, -1696, 70544]
c4_S = Fraction(mom[3] - 8864, 4)
K4_S = Fraction(mom[3] + 28936, 24)
D_S = 17246775 + 7 * K4_S
log("c4=%s K4=%s D=%s ; mod24=%d ; in windows: c4 %s K4 %s D %s" % (
    c4_S, K4_S, D_S, mom[3] % 24,
    9102 <= c4_S <= 16782, 3092 <= K4_S <= 4372, 17268419 <= D_S <= 17277379))
log("tr A^4 = 16^4 + %d = %d = 74400 + 4*%s" % (mom[3], 16 ** 4 + mom[3], c4_S))
R["thmS"] = dict(mult={str(k): v for k, v in mult.items()}, sum_mult=tot, moments=mom,
                 c4=int(c4_S), K4=int(K4_S), D=int(D_S), mod24=mom[3] % 24)

# ---- K1518 orbit arithmetic --------------------------------------------------
order_Sp = q ** 4 * (q ** 2 - 1) * (q ** 4 - 1)
order_PSp = order_Sp // 2
log("|Sp(4,7)| = %d ; 400*2058*48*7 = %d ; |PSp| = %d" % (
    order_Sp, 400 * 2058 * 48 * 7, order_PSp))
for name, stab, claimed_orbit in [("A", 1, 138297600), ("B", 1, 138297600), ("C", 30, 4609920)]:
    orb = Fraction(order_PSp, stab)
    log("class %s: |Stab_PSp|=%d -> orbit %s (claimed %d) %s" % (
        name, stab, orb, claimed_orbit, orb == claimed_orbit))
    assert orb == claimed_orbit
log("sum of orbit sizes = %d (= 2*|PSp| + 4609920 = %d)" % (
    sum([138297600, 138297600, 4609920]), 2 * order_PSp + 4609920))
R["group"] = dict(Sp=order_Sp, PSp=order_PSp,
                  orbits={"A": [1, 138297600], "B": [1, 138297600], "C": [30, 4609920]},
                  sum_orbits=281205120)

json.dump(R, open("audit107_arithmetic.json", "w"), indent=1, default=str)
log("written audit107_arithmetic.json")



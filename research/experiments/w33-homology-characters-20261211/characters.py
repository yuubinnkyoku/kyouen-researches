"""Round 82: the homology characters of the maximum-cap complex.

Round 80 counted how many classes the defect adds; round 81 identified one module
by hand and recorded two characters it did not compute.  This round computes
them, and the route is dual to every earlier round: no boundary matrix at all,
only fixed simplices.

Hopf's trace formula, for a simplicial automorphism g of a finite simplicial
complex K with the standard oriented chains,

    sum_k (-1)^k tr(g | C_k(K)) = sum_k (-1)^k tr(g | H_k(K; Q)),

and tr(g | C_k) is the *signed* number of k-simplices fixed by g: a fixed simplex
contributes +1, or -1 when g reverses the order of its vertices.  Therefore, when
H_*(K; Q) is concentrated in degrees 0 and d,

    tr(g | H_d(K)) = (-1)^d (L_K(g) - 1),
    L_K(g) = sum_k (-1)^k (signed fixed k-simplices).

The input is not a matrix but the Betti vector (which degree survives) and
counts of fixed simplices.  Two boards have a two-degree M and a two-degree
Delta: the doily (d = 1 for M, d = 2 for Delta) and GQ(2,4) (d = 3 and d = 4).
W(3,3) has four Betti degrees, so the formula does not apply -- but the four are
all even, so L_M(g) = 1 + eps_2 + eps_4 + eps_6 with each eps a sign, and the
measurement L_M(g) = 4 on all 20 classes forces every eps to be +1.  Round 81
*asserted* that triviality; here it is proved.

Two corrections to round 81 fall out, both measured here:

  * the relative module C_k(Delta, M) is a *signed* permutation module.  A fixed
    defect cell contributes its orientation sign, so tr(g | Z^n) is the signed
    fixed count, not the number of fixed cells; the long exact sequence's
    character identity closes only in the signed reading.  On the doily the
    unsigned reading fails on 3 of the 11 classes (a transposition fixes 8
    defect triangles, of which 4 carry a minus sign).
  * consequently "the defect classes form one G-orbit" holds only up to the sign
    character: the connecting map satisfies [d(g.sigma)] = sign(g, sigma) g[d.sigma].

`assert` disappears under `python -O`, so every gate raises.
"""

import importlib.util
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)

BOARDS = ("doily", "GQ(2,4)", "W(3,3)")
EXACT_BUDGET = 1200  # simplices; the exact route runs only under this


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


R80 = os.path.join(EXP, "w33-purity-defect-20261211")
R63 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R81 = os.path.join(EXP, "w33-defect-augmentation-20261211")
D80 = _load("defect80_for82", os.path.join(R80, "defect.py"))
CAP = _load("capchar82", os.path.join(R63, "capchar.py"))
AUG = _load("augment81_for82", os.path.join(R81, "augment.py"))

M65 = D80.M65
image_mask = AUG.image_mask
orientation_sign = AUG.orientation_sign


def fail(message, *args):
    """Gates raise: `assert` vanishes under `python -O`, so a gate is not one."""
    raise RuntimeError("%s: %r" % (message, args))


# --------------------------------------------------------------- fixed cells

def unsigned_fixed_counts(levels, g):
    """Number of k-simplices fixed setwise by `g`, per dimension."""
    return [sum(1 for c in lev if image_mask(g, c) == c) for lev in levels]


def signed_fixed_counts(levels, g):
    """tr(g | C_k) = fixed k-simplices, each weighted by its orientation sign."""
    out = []
    for lev in levels:
        total = 0
        for cell in lev:
            if image_mask(g, cell) == cell:
                total += orientation_sign(g, cell)
        out.append(total)
    return out


def lefschetz(levels, g):
    """sum_k (-1)^k tr(g | C_k), which equals sum_k (-1)^k tr(g | H_k)."""
    return sum((-1) ** k * v for k, v in enumerate(signed_fixed_counts(levels, g)))


def euler_characteristic(levels):
    return sum((-1) ** k * len(lev) for k, lev in enumerate(levels))


# ------------------------------------------------------------- the characters

def positive_degrees(beta):
    return [k for k, b in enumerate(beta) if b]


def two_degree(beta):
    """The degree d when H_* is concentrated in degrees 0 and d, else raise."""
    if beta[0] != 1:
        fail("H_0 is not one-dimensional", beta)
    deg = positive_degrees(beta)
    if len(deg) != 2 or deg[0] != 0:
        fail("the Betti vector is not of two-degree type", deg, beta)
    return deg[1]


def is_two_degree(beta):
    return beta and beta[0] == 1 and len(positive_degrees(beta)) == 2


def character_value(levels, beta, g):
    """tr(g | H_d) from fixed simplices alone, d the surviving positive degree."""
    d = two_degree(beta)
    return (-1) ** d * (lefschetz(levels, g) - 1)


def euler(beta):
    return sum((-1) ** k * b for k, b in enumerate(beta))


# ------------------------------------------------------------------- the group

def group_data(name):
    """Complexes, group elements acting on the board's own points, and classes."""
    if name not in BOARDS:
        fail("unknown board", name)
    delta, m = M65.board_complexes(name)
    elems, n, label = AUG.group_for(name)
    gens = CAP.generators_for(elems, n)
    classes = CAP.conjugacy_classes(elems, gens, n)
    return {"delta": delta, "m": m, "elems": elems, "gens": gens,
            "classes": classes, "n": n, "label": label}


def element_order(g):
    n = len(g)
    ident = CAP.identity(n)
    if g == ident:
        return 1
    current, k = g, 1
    while current != ident:
        current = CAP.compose(g, current)
        k += 1
        if k > 10 ** 6:
            fail("element order did not terminate", n)
    return k


def primes_of(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def power(g, k, n):
    out = CAP.identity(n)
    for _ in range(k):
        out = CAP.compose(g, out)
    return out


def commutator(g, h, n):
    """g h g^-1 h^-1."""
    return CAP.compose(CAP.compose(g, h), CAP.compose(CAP.inverse(g), CAP.inverse(h)))


def is_perfect(elems, gens, n):
    """True when the derived subgroup is everything, i.e. no map onto {+-1}.

    The derived subgroup is generated by the commutators of a generating set, so
    the closure of those commutators is the whole group exactly when G is perfect.
    """
    seeds = [commutator(s, t, n) for s in gens for t in gens]
    seeds = [g for g in seeds if g != CAP.identity(n)]
    if not seeds:
        return len(elems) == 1
    return CAP.closure(seeds, n) == set(elems)


# ------------------------------------------------------- exact linear algebra

def _rref(matrix):
    """Reduced row echelon form over Q, with the pivot columns."""
    a = [[Fraction(x) for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    pivots = []
    r = 0
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if a[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        inv = a[r][c]
        a[r] = [x / inv for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c] != 0:
                f = a[i][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    return a, pivots


def _rank(matrix):
    return len(_rref(matrix)[1])


def _nullspace(matrix, cols):
    red, pivots = _rref(matrix)
    out = []
    for free in [c for c in range(cols) if c not in pivots]:
        v = [Fraction(0)] * cols
        v[free] = Fraction(1)
        for i, c in enumerate(pivots):
            v[c] = -red[i][free]
        out.append(v)
    return out


def boundary_matrices(levels):
    """Index maps and integer boundary matrices, rows = dimension d-1."""
    index = [{f: i for i, f in enumerate(lev)} for lev in levels]
    mats = {}
    for d in range(1, len(levels)):
        rows, cols = len(levels[d - 1]), len(levels[d])
        mat = [[0] * cols for _ in range(rows)]
        for j, cell in enumerate(levels[d]):
            for sign, face in D80.boundary(cell):
                mat[index[d - 1][face]][j] += sign
        mats[d] = mat
    return index, mats


def homology_basis(levels, d):
    """Boundaries and a set of cycles whose classes are a basis of H_d."""
    index, mats = boundary_matrices(levels)
    cycles = _nullspace(mats[d], len(levels[d]))
    above = len(levels[d + 1]) if d + 1 < len(levels) else 0
    bounds = []
    for j in range(above):
        v = [Fraction(row[j]) for row in mats[d + 1]]
        if _rank(bounds + [v]) > len(bounds):
            bounds.append(v)
    chosen = list(bounds)
    reps = []
    for v in cycles:
        if _rank(chosen + [v]) > len(chosen):
            chosen.append(v)
            reps.append(v)
    if len(reps) != len(cycles) - len(bounds):
        fail("the homology basis has the wrong size", len(reps), len(cycles), len(bounds))
    return index, bounds, reps


def _solve(columns, rhs):
    """Coefficients expressing `rhs` in `columns`, which must be independent."""
    rows = len(rhs)
    cols = len(columns)
    aug = [[columns[j][i] for j in range(cols)] + [rhs[i]] for i in range(rows)]
    red, pivots = _rref(aug)
    out = [Fraction(0)] * cols
    for r, c in enumerate(pivots):
        if c < cols:
            out[c] = red[r][cols]
        elif red[r][cols] != 0:
            fail("the cycle is not in the span of the homology basis")
    return out


def trace_on(levels, d, g, index, bounds, reps):
    """tr(g | H_d) by rational elimination -- the exact route, used as a check."""
    cells = levels[d]
    pos = index[d]
    basis = reps + bounds

    def action(vector):
        out = [Fraction(0)] * len(cells)
        for j, cell in enumerate(cells):
            if vector[j]:
                out[pos[image_mask(g, cell)]] += orientation_sign(g, cell) * vector[j]
        return out

    total = Fraction(0)
    for i in range(len(reps)):
        coeffs = _solve(basis, action(reps[i]))
        total += coeffs[i]
    return total


def exact_rows(name, data, rows, d_m, d_delta, beta_m, beta_delta):
    """The exact route on one board; refuses boards above the simplex budget."""
    total = sum(len(lev) for lev in data["m"]) + sum(len(lev) for lev in data["delta"])
    if total > EXACT_BUDGET:
        fail("the exact route was asked for a board above its budget", name, total)
    delta, m = data["delta"], data["m"]
    index_m, bounds_m, reps_m = homology_basis(m, d_m)
    index_d, bounds_d, reps_d = homology_basis(delta, d_delta)
    if len(reps_m) != beta_m[d_m] or len(reps_d) != beta_delta[d_delta]:
        fail("the exact homology basis has the wrong dimension", name,
             len(reps_m), beta_m[d_m], len(reps_d), beta_delta[d_delta])
    out = []
    for row in rows:
        g = row["element"]
        a = trace_on(m, d_m, g, index_m, bounds_m, reps_m)
        b = trace_on(delta, d_delta, g, index_d, bounds_d, reps_d)
        if a.denominator != 1 or b.denominator != 1:
            fail("a rational trace is not an integer", name, a, b)
        if int(a) != row["char_m"] or int(b) != row["char_delta"]:
            fail("the exact route and the fixed-simplex route disagree", name,
                 row["size"], int(a), row["char_m"], int(b), row["char_delta"])
        out.append({"size": row["size"], "char_m_exact": int(a), "char_delta_exact": int(b)})
    return out


# ---------------------------------------------------- the signed defect module

def defect_cells(delta, m):
    """The cells of Delta outside M, by dimension (round 80's defect family)."""
    out = {}
    for d in range(max(len(delta), len(m))):
        a = set(delta[d]) if d < len(delta) else set()
        b = set(m[d]) if d < len(m) else set()
        if a - b:
            out[d] = sorted(a - b)
    return out


def defect_character(cells, g, signed):
    total = 0
    for cell in cells:
        if image_mask(g, cell) == cell:
            total += orientation_sign(g, cell) if signed else 1
    return total


# ------------------------------------------------------------------ the boards

# The two-degree hypothesis is a hypothesis about the *integral* Betti vector.
# Only three boards have one: round 78 computed it by Smith normal form.  H(3,4)
# has only the mod 2 vector, so it is excluded for that reason -- not because the
# shape fails.  M(H(3,4)) is in fact concentrated in degrees 0 and 3.
INTEGRAL_BETTI = ("doily", "GQ(2,4)", "W(3,3)")


def analyse(name):
    if name not in INTEGRAL_BETTI:
        fail("no integral Betti vector for this board: only the mod 2 one is known, "
             "and the two-degree hypothesis is about the integral vector", name)
    data = group_data(name)
    delta, m = data["delta"], data["m"]
    elems, classes = data["elems"], data["classes"]
    index = {p: i for i, p in enumerate(elems)}
    class_of = [None] * len(elems)
    for ci, cls in enumerate(classes):
        for j in cls:
            class_of[j] = ci

    beta_m = D80.CP3.analyse(name, "M")["betti"]
    beta_delta = D80.CP3.analyse(name, "delta")["betti"]
    for tag, beta, levels in (("M", beta_m, m), ("Delta", beta_delta, delta)):
        if euler(beta) != euler_characteristic(levels):
            fail("the Betti vector and the f-vector disagree", name, tag)
    two_m = two_degree(beta_m) if is_two_degree(beta_m) else None
    two_d = two_degree(beta_delta) if is_two_degree(beta_delta) else None

    out = {"board": name, "group": data["label"], "order": len(elems),
           "beta_m": beta_m, "beta_delta": beta_delta,
           "f_m": [len(x) for x in m], "f_delta": [len(x) for x in delta],
           "degree_m": two_m, "degree_delta": two_d, "classes": []}

    rows = []
    for cls in classes:
        g = elems[cls[0]]
        row = {"size": len(cls), "order": element_order(g), "element": g,
               "unsigned_fix_m": unsigned_fixed_counts(m, g),
               "signed_fix_m": signed_fixed_counts(m, g),
               "lefschetz_m": lefschetz(m, g),
               "lefschetz_delta": lefschetz(delta, g)}
        if two_m is not None:
            row["char_m"] = character_value(m, beta_m, g)
        if two_d is not None:
            row["char_delta"] = character_value(delta, beta_delta, g)
        rows.append(row)

    # At the identity every simplex is fixed with a positive sign, so L_K(1) = chi(K)
    # and the two-degree formula returns exactly beta_d as soon as the Euler gate
    # above holds.  It is therefore NOT an independent check of the hypothesis, and
    # round 82's text presented it as one.  What does check the hypothesis is that
    # beta_m and beta_delta come from round 78's Smith normal form, not from a table.

    # The character is a class function: check it on elements off the class list.
    sampled, sample_ok = 0, 0
    step = max(1, len(elems) // 11)
    for j in range(step, len(elems), step):
        g = elems[j]
        ci = class_of[j]
        if lefschetz(m, g) != rows[ci]["lefschetz_m"]:
            fail("the sampled element contradicts the class Lefschetz number", name, j)
        if lefschetz(delta, g) != rows[ci]["lefschetz_delta"]:
            fail("the sampled element contradicts the class Delta Lefschetz number", name, j)
        sample_ok += 1
        for key, levels, beta in (("char_m", m, beta_m), ("char_delta", delta, beta_delta)):
            if key not in rows[ci]:
                continue
            if character_value(levels, beta, g) != rows[ci][key]:
                fail("the sampled element contradicts the class value", name, key, j)
            sample_ok += 1
        sampled += 1
        if sampled >= 6:
            break
    if sampled < 3:
        fail("too few sampled elements to call this a class-function check", name, sampled)

    # Congruence gate: an element of order p acting on a free lattice of rank r
    # has trace congruent to r modulo p, for every prime p dividing its order.
    congruent = 0
    for row in rows:
        g, order = row["element"], row["order"]
        for p in primes_of(order):
            h = power(g, order // p, data["n"])
            target = rows[class_of[index[h]]]
            for key in ("char_m", "char_delta"):
                if key in target:
                    if (target[key] - rows[0][key]) % p != 0:
                        fail("the congruence gate fired", name, key, p, target[key])
                    congruent += 1

    out["class_function_samples"] = {"elements": sampled, "checks": sample_ok}
    out["congruences"] = {"checks": congruent}

    # A board whose positive Betti degrees are all even and whose action is
    # trivial has L(g) = sum of the Betti numbers for every g.  The measurement
    # forces the triviality, it does not assume it.
    positive = positive_degrees(beta_m)
    # The triviality inference needs one thing more than "all degrees even": each
    # positive degree must have rank one, so that a nontrivial action would show as
    # -1 in L and break the constant prediction.  Both premises are recorded.
    trivial = {"applies": bool(positive) and all(k % 2 == 0 for k in positive),
               "ranks": [beta_m[k] for k in positive],
               "ranks_one": all(beta_m[k] == 1 for k in positive),
               "predicted": sum(beta_m)}
    if trivial["applies"]:
        values = [row["lefschetz_m"] for row in rows]
        trivial["observed"] = sorted(set(values))
        if set(values) != {sum(beta_m)}:
            fail("the constant-Lefschetz prediction failed", name, trivial["observed"])
        if not trivial["ranks_one"]:
            fail("a positive-degree H_k(M) has rank above one, so the constant "
                 "prediction does not force triviality", name, trivial["ranks"])
        trivial["proves"] = ("trivial action on every positive-degree H_k(M): each has "
                             "rank one, so a nontrivial action would contribute -1 to L "
                             "and break the constant value")
    else:
        trivial["observed"] = sorted({row["lefschetz_m"] for row in rows})
    out["trivial_action"] = trivial

    if two_m is not None:
        out["norm_m"] = norm_squared([(r["size"], r["char_m"]) for r in rows])
    if two_d is not None:
        out["norm_delta"] = norm_squared([(r["size"], r["char_delta"]) for r in rows])

    if name == "doily":
        pairs, raw = CAP.doily_model()
        to6 = {p15: sig for p15, sig in raw}
        table, cls6 = CAP.s6_table()
        chi_m = {CAP.cycle_type(to6[r["element"]]): r["char_m"] for r in rows}
        chi_d = {CAP.cycle_type(to6[r["element"]]): r["char_delta"] for r in rows}
        for mu in chi_m:
            if mu not in chi_d:
                fail("the two doily characters disagree on the class set", mu)
        out["decomposition_m"] = {"+".join(str(x) for x in k): v for k, v in
                                  CAP.decompose_s6(chi_m, cls6, table).items() if v}
        out["decomposition_delta"] = {"+".join(str(x) for x in k): v for k, v in
                                      CAP.decompose_s6(chi_d, cls6, table).items() if v}
        out["inner_m"] = CAP.inner_s6(chi_m, cls6)
        out["inner_delta"] = CAP.inner_s6(chi_d, cls6)

    # The defect module is signed; the exact sequence's identity is a two-term
    # statement only when the defect sits in one degree.
    cells = defect_cells(delta, m)
    if len(cells) == 1:
        k = next(iter(cells))
        fam = cells[k]
        unsigned, signed, failures = [], [], []
        unchecked, differing = [], []
        for ci, row in enumerate(rows):
            g = row["element"]
            u = defect_character(fam, g, signed=False)
            s = defect_character(fam, g, signed=True)
            unsigned.append(u)
            signed.append(s)
            if u != s:
                differing.append(ci)
            if "char_m" in row and "char_delta" in row:
                total = row["char_m"] + row["char_delta"]
                if total != s:
                    fail("the signed defect identity failed", name, ci, total, s)
                if total != u:
                    failures.append(ci)
            else:
                unchecked.append(ci)
        # Burnside's lemma: sum_g #fix(g) is |G| times the number of orbits, so the
        # division below is an identity, not a check.  It is kept because the
        # quotient is an output (the orbit count), not because the remainder gates.
        burnside = sum(row["size"] * u for row, u in zip(rows, unsigned))
        out["defect"] = {"dimension": k, "cells": len(fam), "unsigned": unsigned,
                         "signed": signed,
                         # classes are identified by index: sizes repeat (the doily has
                         # two classes of size 15 and two of 120), so a size is not a key
                         "unsigned_identity_fails_on": failures,
                         "signed_identity_fails_on": [],
                         "readings_differ_on": differing,
                         "identity_unchecked_on": unchecked,
                         "orbits_by_burnside": burnside // len(elems)}
        if name == "doily":
            # The audit of round 82 found the module decomposition stated but
            # never computed.  It is computed here, from the two readings.
            _pairs, raw = CAP.doily_model()
            to6 = {p15: sig for p15, sig in raw}
            table, cls6 = CAP.s6_table()
            mu = [CAP.cycle_type(to6[row["element"]]) for row in rows]
            for tag, values in (("signed", signed), ("unsigned", unsigned)):
                chi = dict(zip(mu, values))
                out["defect"]["decomposition_" + tag] = {
                    "+".join(str(x) for x in key): value
                    for key, value in CAP.decompose_s6(chi, cls6, table).items() if value}
                out["defect"]["inner_" + tag] = CAP.inner_s6(chi, cls6)
    else:
        out["defect"] = {"dimensions": sorted(cells),
                         "cells": sum(len(v) for v in cells.values()),
                         "note": "the defect is spread over several degrees"}

    # Where the defect is single-size, H_k(M) = 0, the target H_{k-1}(M) has rank
    # one and the group is perfect, the connecting map's coefficients cannot vary:
    # the target line has trivial action (a map to {+-1} from a perfect group), so
    # eps_{g sigma} = eps_sigma, and one orbit makes eps constant.  Then the kernel
    # is the augmentation ideal -- the step round 81 took over F_2, where c and -c
    # are indistinguishable.
    perfect = is_perfect(elems, data["gens"], data["n"]) if len(elems) <= 60000 else None
    out["perfect"] = perfect
    if len(cells) == 1 and two_m is None:
        k = next(iter(cells))
        rank_target = beta_m[k - 1] if k - 1 < len(beta_m) else 0
        holds = (bool(perfect) and rank_target == 1 and beta_m[k] == 0
                 and out["defect"]["orbits_by_burnside"] == 1)
        out["augmentation"] = {
            "killed_degree": k, "rank_h_k_minus_1_m": rank_target,
            "h_k_m_rank": beta_m[k],
            "defect_orbits": out["defect"]["orbits_by_burnside"],
            "group_perfect": perfect, "kernel_is_augmentation": holds,
            "character": [s - 1 for s in out["defect"]["signed"]],
            "note": ("tr(g | H_k(Delta)) = #fix(g) - 1; the identification of the kernel "
                     "as the augmentation ideal needs the perfectness argument, not the "
                     "class count"),
        }
        if not holds:
            fail("the augmentation identification did not assemble", name, out["augmentation"])

    # The exact route, wherever the board is small enough for rational elimination.
    total_simplices = sum(len(lev) for lev in m) + sum(len(lev) for lev in delta)
    if two_m is not None and two_d is not None and total_simplices <= EXACT_BUDGET:
        out["exact"] = {"applied": True, "simplices": total_simplices,
                        "rows": exact_rows(name, data, rows, two_m, two_d, beta_m, beta_delta)}
    else:
        out["exact"] = {"applied": False, "simplices": total_simplices,
                        "reason": "rational elimination above the simplex budget, or no "
                                  "two-degree pair of characters"}

    out["classes"] = [{key: value for key, value in row.items() if key != "element"}
                      for row in rows]
    return out


def betti_census():
    """Both sides of all four boards: shape, and where the vector comes from.

    Round 82 wrote that H(3,4) fails the two-degree hypothesis on both sides.
    It fails on Delta only: M(H(3,4)) is concentrated in degrees 0 and 3.  The
    board is still out of scope, because the only vector available for it is the
    mod 2 one and the hypothesis is about the integral vector.
    """
    rows = []
    for name in D80.BOARDS:
        entry = {"board": name}
        for side, table in (("M", M65.EXPECTED_M_BETTI), ("delta", M65.EXPECTED_BETTI)):
            vector = table[name]
            entry[side] = {
                "betti_mod2": list(vector),
                "two_degree_mod2": bool(is_two_degree(vector)),
                "degree_mod2": two_degree(vector) if is_two_degree(vector) else None,
                "integral": list(D80.CP3.analyse(name, side)["betti"])
                            if name in INTEGRAL_BETTI else None,
            }
            if entry[side]["integral"] is not None:
                entry[side]["two_degree_integral"] = bool(
                    is_two_degree(entry[side]["integral"]))
        rows.append(entry)
    return rows


def norm_squared(pairs):
    """(1/|G|) sum |C| chi(C)^2 for an integer-valued class function."""
    total = sum(size * value * value for size, value in pairs)
    order = sum(size for size, _ in pairs)
    if total % order:
        fail("the norm is not integral", total, order)
    return total // order

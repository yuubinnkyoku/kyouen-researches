"""Round 81: the new homology of Delta is an augmentation module.

Round 80 answered *how many* new classes appear when M is replaced by Delta:
the defect sits in one degree k, and rank H_k(Delta) = n - b_{k-1}(M) + b_{k-1}(Delta).
It recorded two things it could not do: the group orbits of the defect caps, and
any statement in the multi-size case.

This round answers the first, and the answer changes the reading of the second
number.  For the three single-size boards the defect caps are a *single orbit* of
the collineation group.  Transitivity plus equivariance then forces every defect
boundary to carry the *same* class in H_{k-1}(M) (constants: a G-map from a
transitive G-set to a trivial module).  When that target has rank one, the exact
sequence splits, and H_k(Delta) is the kernel of the augmentation map -- the
"n - 1" of round 80 is the rank of an augmentation ideal, and the "-1" is the
trivial summand.  Its character is tr(g) = #{defect cells fixed by g} - 1.

That is testable without any boundary matrix: round 63's signed Hopf trace gives
psi(g) = sum_i (-1)^i tr(g | H_i(Delta)) by counting invariant caps.  Combining
the two rounds predicts psi(g) = 3 - #fix(g) on W(3,3), and the prediction is
checked here on all 20 conjugacy classes of PSp(4,3).

`assert` disappears under `python -O`, so every gate here raises.
"""

import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


R80 = os.path.join(EXP, "w33-purity-defect-20261211")
R63 = os.path.join(EXP, "cap-complex-equivariant-20261209")
D80 = _load("defect80_for81", os.path.join(R80, "defect.py"))
CAP = _load("capchar81", os.path.join(R63, "capchar.py"))
M65 = D80.M65
A = CAP.A


def fail(message, *args):
    """Gates raise: `assert` vanishes under `python -O`, so a gate is not one."""
    raise RuntimeError("%s: %r" % (message, args))


# --------------------------------------------------------------- the defect

def defect_by_dim(name):
    """(delta_levels, m_levels, {dim: sorted defect cells})."""
    delta_levels, m_levels = M65.board_complexes(name)
    out = {}
    for d in range(len(delta_levels)):
        a = set(delta_levels[d])
        b = set(m_levels[d]) if d < len(m_levels) else set()
        if a - b:
            out[d] = sorted(a - b)
    if not out:
        fail("no defect on this board", name)
    return delta_levels, m_levels, out


# ---------------------------------------------------------------- the group

def group_for(name):
    """(elements, n_points, label).  Elements act on the board's own points."""
    if name == "doily":
        pairs = [(a, b) for a in range(6) for b in range(a + 1, 6)]
        pos = {p: i for i, p in enumerate(pairs)}
        elems = []
        for sig in itertools.permutations(range(6)):
            elems.append(tuple(pos[tuple(sorted((sig[a], sig[b])))] for a, b in pairs))
        return sorted(set(elems)), len(pairs), "S_6 on the 15 points"
    U = A.unitary45()
    if name == "GQ(2,4)":
        return (sorted(set(U["line_perms"])), len(U["lines"]),
                "PGammaU(4,2) on the 27 lines")
    if name == "H(3,4)":
        return (sorted(set(U["point_perms"])), U["n_points"],
                "PGammaU(4,2) on the 45 points")
    if name == "W(3,3)":
        P = A.psp33()
        return sorted(set(P["point_perms"])), P["n_points"], "PSp(4,3) on the 40 points"
    raise KeyError(name)


def image_mask(perm, mask):
    out = 0
    i = 0
    while mask:
        if mask & 1:
            out |= 1 << perm[i]
        mask >>= 1
        i += 1
    return out


def orbit_census(name):
    """Orbit sizes of the defect cells, per dimension, under the collineation group.

    This is the hypothesis of the theorem, not a decoration: the code refuses to
    report a count if an image of a defect cell leaves the defect family.
    """
    _, _, by_dim = defect_by_dim(name)
    elems, n, label = group_for(name)
    gens = CAP.generators_for(elems, n)
    out = {"board": name, "group": label, "order": len(elems), "n_generators": len(gens),
           "by_dim": {}}
    for d in sorted(by_dim):
        cells = by_dim[d]
        cellset = set(cells)
        seen, sizes = set(), []
        for c in cells:
            if c in seen:
                continue
            comp, frontier = [c], [c]
            seen.add(c)
            while frontier:
                x = frontier.pop()
                for g in gens:
                    y = image_mask(g, x)
                    if y not in cellset:
                        fail("an orbit left the defect family", name, d, x)
                    if y not in seen:
                        seen.add(y)
                        frontier.append(y)
                        comp.append(y)
            sizes.append(len(comp))
        if sum(sizes) != len(cells):
            fail("orbit sizes do not add up", name, d, sizes, len(cells))
        out["by_dim"][str(d)] = sorted(sizes)
    return out


# -------------------------------------------------- constancy of the class

class F2Basis:
    """A basis of a subspace of F_2^rows, kept in row-echelon order."""

    def __init__(self):
        self.basis = {}

    def reduce(self, vector):
        v = vector
        while v:
            top = v.bit_length() - 1
            if top in self.basis:
                v ^= self.basis[top]
            else:
                self.basis[top] = v
                return 0
        return 0

    def normal_form(self, vector):
        v = vector
        while v:
            top = v.bit_length() - 1
            if top in self.basis:
                v ^= self.basis[top]
            else:
                return v
        return 0

    def rank(self):
        return len(self.basis)


def f2_columns(levels, d, cells):
    """Boundary columns mod 2, as bitmasks over the (d-1)-faces of `levels`."""
    index = {c: i for i, c in enumerate(levels[d - 1])}
    cols = []
    for c in cells:
        v = 0
        for sign, face in D80.boundary(c):
            if face in index:
                v ^= 1 << index[face]
        cols.append(v)
    return cols


def defect_class_structure(name, d):
    """The classes of the defect d-cells in H_{d-1}(M), mod 2.

    B_{d-1}(M) is spanned by the boundaries of M's d-cells.  Reducing each defect
    cycle against that span gives its class; the *number of distinct* classes
    tells which regime holds, and the rank of their span is rank(d) mod 2, so
    rank H_d(Delta) = n - span_rank (H_d(M) = 0 on these boards -- round 80).

    Transitivity alone does NOT force the classes to coincide: it makes
    sigma -> [d sigma] a map of G-sets, so the classes are one orbit in
    H_{d-1}(M), which is a point only when the action on that module is trivial.
    """
    _, m_levels, by_dim = defect_by_dim(name)
    if d not in by_dim:
        fail("no defect cells in this dimension", name, d)
    basis = F2Basis()
    for col in f2_columns(m_levels, d, m_levels[d]):
        basis.reduce(col)
    rank_boundaries = basis.rank()
    forms = {}
    for col in f2_columns(m_levels, d, by_dim[d]):
        form = basis.normal_form(col)
        forms[form] = forms.get(form, 0) + 1
    span = F2Basis()
    for col in f2_columns(m_levels, d, m_levels[d]):
        span.reduce(col)
    for col in f2_columns(m_levels, d, by_dim[d]):
        span.reduce(col)
    return {"board": name, "dim": d, "n_defect": len(by_dim[d]),
            "rank_boundaries": rank_boundaries,
            "n_classes": len(forms), "class_multiplicities": sorted(forms.values()),
            "constant": len(forms) == 1,
            "class_norm_zero": (len(forms) == 1 and next(iter(forms)) == 0),
            "span_rank": span.rank() - rank_boundaries,
            "rank_H_delta_predicted": len(by_dim[d]) - (span.rank() - rank_boundaries)}


# ------------------------------------------------------------- the character

def conjugacy_classes(elems, n):
    """Class representatives and sizes, by a conjugation BFS on a generating set."""
    gens = CAP.generators_for(elems, n)

    def inverse(p):
        q = [0] * n
        for i, v in enumerate(p):
            q[v] = i
        return tuple(q)

    inverses = [inverse(s) for s in gens]
    elemset = set(elems)
    seen, out = set(), []
    for x in elems:
        if x in seen:
            continue
        comp, stack = {x}, [x]
        while stack:
            y = stack.pop()
            for s, si in zip(gens, inverses):
                z = tuple(si[y[s[i]]] for i in range(n))
                if z not in comp:
                    if z not in elemset:
                        fail("conjugation left the group", n)
                    comp.add(z)
                    stack.append(z)
        seen |= comp
        out.append({"rep": min(comp), "size": len(comp)})
    if sum(c["size"] for c in out) != len(elems):
        fail("classes do not cover the group", len(elems))
    return out


def fixed_masks(masks, g, n):
    """How many of `masks` are fixed by g."""
    return sum(1 for c in masks if image_mask(g, c) == c)


def character_rows(name):
    """Per conjugacy class: #fixed defect cells, psi from cap counts, prediction.

    psi is round 63's signed Hopf trace, computed by counting invariant caps --
    no boundary matrix anywhere.  The prediction comes from this round: on a
    rank-one target, tr(g | H_k(Delta)) = #fix - 1, and the remaining classes of
    Delta are the trivial ones inherited from M, so
        psi(g) = (-1)^k (#fix(g) - 1) + (-1)^{k-1} + (-1)^{top}.
    """
    delta_levels, m_levels, by_dim = defect_by_dim(name)
    if len(by_dim) != 1:
        fail("this routine is for the single-size boards", name)
    k = next(iter(by_dim))
    caps = by_dim[k]
    top = len(delta_levels) - 1
    elems, n, label = group_for(name)
    adj = CAP.board(name)["adj"]
    rows = []
    for cls in conjugacy_classes(elems, n):
        g = cls["rep"]
        fix = fixed_masks(caps, g, n)
        sfix = signed_fixed_count(caps, g, n)
        psi = CAP.signed_orbit_sum(g, adj, n)
        rows.append({"size": cls["size"], "fix": fix, "signed_fix": sfix, "psi": psi})
    return {"board": name, "k": k, "top": top, "n": len(caps), "group": label,
            "order": len(elems), "rows": rows}


def burnside_gate(census):
    """(1/|G|) sum_g #fix(g) must be the number of defect orbits."""
    total = sum(row["size"] * row["fix"] for row in census["rows"])
    if total % census["order"]:
        fail("Burnside sum is not divisible by the group order", total, census["order"])
    orbits = total // census["order"]
    if orbits != 1:
        fail("Burnside says the defect is not a single orbit", orbits)
    return {"sum_size_fix": total, "orbits": orbits}


def augmentation_check(name, beta_delta=None):
    """Predict psi(g) on every class; one global sign is calibrated at the identity.

    Setup: the defect is a single G-orbit in one degree k, H_k(M) = 0 and
    H_{k-1}(M) = Z with trivial action, H_{k-1}(Delta) = 0.  Then the pair
    sequence is 0 -> H_k(Delta) -> Z^n -> Z -> 0, which splits because Z is free,
    so tr(g | H_k(Delta)) = #fix(g) - 1, and every other nonzero class of Delta is
    inherited from M.  Hence

        psi(g) = (-1)^k (#fix(g) - 1) + sum_{j not in {k-1, k}, beta_j != 0} (-1)^j

    up to one global sign.  That sign is the convention of `signed_orbit_sum`; it
    is fixed at the identity, where psi(1) = sum_i (-1)^i beta_i is the Euler
    characteristic and owes nothing to this round.  The other classes are then
    *predicted*.  The prediction fails if the action on an inherited class is not
    trivial, or if the defect is not a single orbit.
    """
    census = character_rows(name)
    k, top = census["k"], census["top"]
    if beta_delta is None:
        beta_delta = D80.CP3.analyse(name, "delta")["betti"]
    inherited = [j for j, b in enumerate(beta_delta)
                 if j not in (k - 1, k) and b and j >= 1]
    for j in inherited:
        if beta_delta[j] != 1:
            fail("an inherited class has rank > 1, so its character is not forced "
                 "to be trivial", name, j, beta_delta[j])
    if beta_delta[k - 1] != 0:
        fail("H_{k-1}(Delta) must vanish for the split used here", name, beta_delta[k - 1])

    def predicted_psi(fix):
        total = (-1) ** k * (fix - 1)
        for j in inherited:
            total += (-1) ** j
        return total

    alternating = sum((-1) ** i * b for i, b in enumerate(beta_delta) if i >= 1)
    identity_rows = [row for row in census["rows"] if row["fix"] == census["n"]]
    if len(identity_rows) != 1:
        fail("expected exactly one class fixing every defect cell", len(identity_rows))
    psi_identity = identity_rows[0]["psi"]
    if abs(psi_identity) != abs(alternating):
        fail("psi(1) disagrees with the Euler characteristic", psi_identity, alternating)
    if psi_identity == 0:
        fail("the identity value is zero, so the sign cannot be calibrated")
    sign = psi_identity // alternating

    # The trace of g on the chain group is a *signed* fixed count.  The whole
    # derivation runs on #fix, so the two must agree; if a fixed defect cap ever
    # carried the orientation sign -1, the prediction below would be wrong.
    for row in census["rows"]:
        if row["signed_fix"] != row["fix"]:
            fail("a fixed defect cell carries the orientation sign -1", name, row)

    rows = []
    for row in census["rows"]:
        predicted = sign * predicted_psi(row["fix"])
        rows.append({"size": row["size"], "fix": row["fix"],
                     "signed_fix": row["signed_fix"], "psi": row["psi"],
                     "predicted": predicted, "agrees": row["psi"] == predicted})
    mismatches = [row for row in rows if not row["agrees"]]
    return {"board": name, "k": k, "top": top, "n": census["n"],
            "group": census["group"], "order": census["order"],
            "beta_delta": list(beta_delta), "inherited_degrees": inherited,
            "alternating_betti": alternating, "sign": sign,
            "n_classes": len(rows), "n_agree": len(rows) - len(mismatches),
            "mismatches": len(mismatches), "rows": rows}


# ---------------------------------------------------------------- the control

def two_cell_control():
    """Transitivity is load-bearing: without it the classes need not be equal.

    An abstract chain complex (not a simplicial complex: two 2-cells on the same
    boundary cannot both be simplices).  M has C_2 = 0, C_1 = Z, C_0 = Z and
    zero differential, so H_1(M) = Z.  Two 2-cells are attached with D(e1) = h
    and D(e2) = 0: their classes in H_1(M) are 1 and 0, so they are not constant,
    and no group transitive on both can preserve the boundary map.  The rank
    formula still holds -- rank H_2(Delta) = 1 = n - b_1(M) -- which is why the
    rank identity alone cannot see this.
    """
    # D as a 1 x 2 matrix over Z: columns are the images of e1, e2 in C_1.
    columns = [(1,), (0,)]
    kernel = [(0, 1)]  # a * 1 + b * 0 = 0  =>  a = 0
    return {"n_cells": len(columns), "columns": [c[0] for c in columns],
            "classes": [c[0] for c in columns],
            "constant": len(set(c[0] for c in columns)) == 1,
            "rank_H2_delta": len(kernel), "n_minus_b1": len(columns) - 1,
            "rank_formula_holds": len(kernel) == len(columns) - 1}


def orientation_sign(g, mask):
    """The sign of g on the oriented simplex [v_0 ... v_k], vertices ascending."""
    verts = [i for i in range(mask.bit_length()) if mask >> i & 1]
    image = [g[i] for i in verts]
    order = sorted(range(len(verts)), key=lambda t: image[t])
    seen = [False] * len(order)
    sign = 1
    for start in range(len(order)):
        if seen[start]:
            continue
        node, length = start, 0
        while not seen[node]:
            seen[node] = True
            node = order[node]
            length += 1
        if length % 2 == 0:
            sign = -sign
    return sign


def signed_fixed_count(caps, g, n):
    """The trace of g on the permutation module, i.e. fixed cells counted with sign."""
    return sum(orientation_sign(g, c) for c in caps if image_mask(g, c) == c)

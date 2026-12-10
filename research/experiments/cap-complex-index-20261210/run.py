"""Round 74 -- the index, and the primitive generator.

Round 73 computed `<z^3,[M]> = -1728` for the PSp(4,3)-invariant integral
2-cocycle `z` of the maximum-cap complex `M = M(W(3,3))` and left the index
`k` open, where `[z] = k*a` and `a` generates the free part of `H^2(M;Z)`.

`k` is pinned here from two sides, and neither side can be fooled into
producing the other's answer:

  * LOWER bound, by p-adic lifting.  If `z - delta(b) = p^e w` holds in exact
    integers, then `[z]` is divisible by `p^e` in cohomology.  The lifting walks
    `e = 0, 1, 2, ...`, each step one sparse elimination of a 3240 x 540 system
    over `F_p`, and every step is checked as an integer identity (`exact_check`)
    before it is used.

  * UPPER bound, from the top class.  `[z^3] = k^3 [a^3]`, so
    `<z^3,[M]> = k^3 * iota` with `iota = <a^3,[M]>` an integer.  Hence
    `k^3 | 1728`, hence `k | 12`.  This is a statement about the *top*
    self-intersection, computed by the Alexander-Whitney cube and the
    fundamental cycle -- independent of the lattice and lifting code, but
    reusing round 73's product implementation.

The lifting reaches `4 | k` and `3 | k`; the cube relation caps `k` at 12; so
`k = 12` and `iota = -1728/1728 = -1`.

Two follow-up checks, both weaker than they look.

First, the lift also produces `w = (z - delta(b))/12`, an integral 2-cocycle
whose class is primitive, and `<w^3,[M]>` evaluated directly by
Alexander-Whitney gives `-1`.  That is a **consistency check, not an
independent test of the index**: for any integral `b` and any `k` dividing
`z - delta(b)` entrywise,

    (z - delta b)^3 = z^3 + (terms carrying a delta factor),

and a term with a coboundary factor pairs to zero against a cycle, because
`<delta(phi), C> = <phi, dC> = 0`.  So `<w^3,[M]> = <z^3,[M]>/k^3` holds for
*every* admissible `k`: had the ladder stopped at `k = 6`, this check would
have reported `-8` and passed.  What it does catch is a `b` that leaves
`z - delta(b)` indivisible, or a `w` that is not a cocycle.

Second, a **negative** note: the mod-p witness returned when a lift fails is a
2-cycle only *mod p*, so `<y, delta(b)>` is divisible by `p` but not by `p^e`,
and the integral identity `<y,z> = p^e <y,w>` fails for `e >= 1`.  What the
witness does establish is the mod-p statement: `w` is not a coboundary over
`F_p`, so `[z] = p^e [w]` with `[w] != 0`, and `v_p(k) = e` exactly.  The
upper bound still comes from the cube relation, which needs no witness.

Run: python run.py
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
HOM = os.path.join(EXP, "cap-complex-homology-20261209")
EQV = os.path.join(EXP, "cap-complex-equivariant-20261209")
R73 = os.path.join(EXP, "cap-complex-degree-obstruction-20261210")
OUT = os.path.join(HERE, "output")

sys.path.insert(0, HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


CC = _load("cc74", os.path.join(HOM, "capcomplex.py"))
CH = _load("ch74", os.path.join(EQV, "capchar.py"))
PREV = _load("r73_74", os.path.join(R73, "run.py"))
L = _load("lat74", os.path.join(HERE, "lattice.py"))

EXPECTED_F_M = [40, 540, 3240, 9360, 13824, 10080, 2880]
EXPECTED_D = -1728
# 2^6 * 3^3 * 5 * 7: a safety stop only, wide enough that all four primes
# probe at least one level.
BOUND = 60480
MAX_E = 8
PRIMES = (2, 3, 5, 7)


def build_cocycle():
    """The round-73 pipeline, re-run: M, the orientation twist, and z."""
    b = CC.board("W(3,3)")
    levels, _ = CC.cap_levels(b)
    alpha = b["alpha"]
    maxcaps = levels[alpha - 1]
    m_levels = CC.subcomplex_generated(maxcaps, alpha)
    f_vector = [len(level) for level in m_levels]
    assert f_vector == EXPECTED_F_M, f_vector
    CC.check_closure(m_levels, "M")
    faces = [[tuple(PREV.bits(mk)) for mk in level] for level in m_levels]

    P = CH.A.psp33()
    gens = P["generators"]
    tri_orbits = PREV.orbits(m_levels[2], gens)
    quad_orbits = PREV.orbits(m_levels[3], gens)
    tri_orbit_of = {}
    for i, orb in enumerate(tri_orbits):
        for mk in orb:
            tri_orbit_of[mk] = i
    sign_of, forced = PREV.twist_labels(tri_orbits, gens)
    assert not forced, ("forced-zero triangle orbits", forced)
    rows = []
    for orb in quad_orbits:
        rep = orb[0]
        row = [0] * len(tri_orbits)
        for pos, v in enumerate(PREV.bits(rep)):
            sub = rep ^ (1 << v)
            row[tri_orbit_of[sub]] += ((-1) ** pos) * sign_of[sub]
        rows.append(row)
    basis = PREV.null_space(rows, len(tri_orbits))
    assert len(basis) == 1, ("invariant cocycle space", len(basis))

    z = None
    for coeffs in basis:
        values = PREV.clear_denominators(coeffs)
        candidate = {}
        for orb, value in zip(tri_orbits, values):
            for mk in orb:
                candidate[tuple(PREV.bits(mk))] = value * sign_of[mk]
        if len(set(candidate.values())) == 1:
            continue
        if all(v % 2 == 0 for v in candidate.values()):
            continue
        z = candidate
        break
    assert z is not None, "no nontrivial invariant cocycle"
    assert sorted(set(z.values())) == [-3, -1, 1, 3], sorted(set(z.values()))

    dz = PREV.delta_on(faces[3], z, 2)
    assert not {f: v for f, v in dz.items() if v}, "z is not a cocycle"

    sign = PREV.orient_signs(faces[alpha - 1])
    D = PREV.evaluate(PREV.aw_cube_on(faces[alpha - 1], z), sign)
    assert D == EXPECTED_D, ("<z^3,[M]>", D)
    return {"faces": faces, "z": z, "D": D, "sign": sign,
            "group_order": P["group_order"], "f_vector": f_vector,
            "triangle_orbits": tri_orbits}


def ladder(zvec, rows, primes=PRIMES):
    """The p-adic lift for each prime: how far `[z]` is divisible."""
    out = {}
    for p in primes:
        res = L.index_valuation(zvec, rows, p, BOUND, MAX_E)
        assert L.exact_check(zvec, rows, res, p), ("lift identity fails", p)
        out[p] = res
    return out


def lower_bound(ladders, primes=PRIMES):
    return math.prod(p ** ladders[p]["e"] for p in primes)


def crt_lift(b2, b3, m2, m3):
    """Combine a solution mod ``m2`` and one mod ``m3``, coprime, into one mod m2*m3."""
    if math.gcd(m2, m3) != 1:
        raise ValueError("moduli not coprime")
    inv = pow(m2 % m3, -1, m3)
    return [(u + m2 * (((v - u) * inv) % m3)) % (m2 * m3)
            for u, v in zip(b2, b3)]


def main():
    os.makedirs(OUT, exist_ok=True)
    report = {}
    built = build_cocycle()
    faces, z, D = built["faces"], built["z"], built["D"]
    report["f_vector_M"] = built["f_vector"]
    report["D"] = D
    report["group_order"] = built["group_order"]
    report["triangle_orbits"] = [len(o) for o in built["triangle_orbits"]]

    tris, edges = faces[2], faces[1]
    rows = L.delta_rows(tris, edges, 1)
    report["delta_rows"] = len(rows)
    report["delta_cols"] = L._ncols(rows)
    zvec = [z[face] for face in tris]
    report["cocycle_values"] = sorted(set(zvec))
    report["cocycle_content"] = math.gcd(*[abs(v) for v in zvec])

    # ---- lower bound: the lifting
    lads = ladder(zvec, rows)
    for p in PRIMES:
        report["valuation_%d" % p] = lads[p]["e"]
        report["lift_stopped_by_%d" % p] = (
            "witness" if lads[p]["witness"] is not None else "bound"
        )
        if lads[p]["witness"] is not None:
            report["mod_p_witness_pairing_%d" % p] = lads[p]["witness_pairing"]
    k_low = lower_bound(lads)
    report["index_lower_bound"] = k_low

    # ---- upper bound: the cube relation, and the meeting point
    cube_root = round(abs(D) ** (1.0 / 3.0))
    assert cube_root ** 3 == abs(D), ("D is not a cube", D)
    k_high = cube_root
    report["index_upper_bound_from_cube"] = k_high
    assert k_low == k_high, ("the two bounds disagree", k_low, k_high)
    k = k_low
    report["index"] = k
    quotient, remainder = divmod(D, k ** 3)
    assert remainder == 0, ("k^3 does not divide D", k, D, remainder)
    iota = quotient
    report["iota"] = iota
    report["k_cubed"] = k ** 3

    # ---- the combined lift, and the primitive generator it produces
    b2, b3 = lads[2]["lift"], lads[3]["lift"]
    m2, m3 = 2 ** lads[2]["e"], 3 ** lads[3]["e"]
    assert m2 * m3 == k, ("the primes present in k", m2 * m3, k)
    b = crt_lift(b2, b3, m2, m3)
    delta_b = L.apply_rows(rows, {j: v for j, v in enumerate(b) if v})
    resid = [zvec[i] - delta_b[i] for i in range(len(zvec))]
    assert all(v % k == 0 for v in resid), "the combined lift is not divisible by k"
    w = [v // k for v in resid]
    report["combined_lift_verified"] = True
    report["w_values"] = sorted(set(w))
    report["w_content"] = math.gcd(*[abs(v) for v in w])
    report["w_support"] = sum(1 for v in w if v)

    # w must be a cocycle: delta(w) = (delta(z) - delta^2(b))/k = 0
    wcoch = {tris[i]: w[i] for i in range(len(tris))}
    dw = PREV.delta_on(faces[3], wcoch, 2)
    report["w_cocycle_checks"] = len(dw)
    bad = {f: v for f, v in dw.items() if v}
    assert not bad, ("w is not a cocycle", len(bad))

    # ---- <w^3,[M]>: a consistency check, NOT an independent test of k.
    # Any term of (z - delta b)^3 - z^3 carries a delta factor and pairs to
    # zero against the cycle [M], so this identity holds for every k that
    # divides z - delta(b) entrywise; a wrong k would not be caught here.
    D_w = PREV.evaluate(PREV.aw_cube_on(faces[6], wcoch), built["sign"])
    report["D_of_w"] = D_w
    assert D_w == iota, ("<w^3,[M]> disagrees with D/k^3", D_w, iota)

    # ---- invariance: only the class can matter
    const_edge = {face: 1 for face in edges}
    dconst = PREV.delta_on(tris, const_edge, 1)
    assert set(dconst.values()) == {1}
    shift = [zvec[i] + dconst[tris[i]] for i in range(len(tris))]
    k_shift = lower_bound(ladder(shift, rows))
    report["index_after_coboundary_shift"] = k_shift
    assert k_shift == k, ("index moved under a coboundary shift", k, k_shift)

    # ---- scaling: the index must scale, in the lift and in the cube
    k2 = lower_bound(ladder([2 * v for v in zvec], rows))
    k3 = lower_bound(ladder([3 * v for v in zvec], rows))
    report["index_of_2z"] = k2
    report["index_of_3z"] = k3
    assert k2 == 2 * k, ("index of 2z", k2, 2 * k)
    assert k3 == 3 * k, ("index of 3z", k3, 3 * k)

    # ---- verdict
    if abs(iota) == 1:
        verdict = ("index %d, iota %d: the invariant class is 12 times the "
                   "primitive generator, and the classifying map M -> CP^3 has "
                   "degree -1" % (k, iota))
    else:
        verdict = ("index %d, iota %d: no degree-1 map M -> CP^3" % (k, iota))
    report["verdict"] = verdict

    text = json.dumps(report, sort_keys=True, indent=2)
    digest = hashlib.sha256(text.encode()).hexdigest()
    report["artifact_sha256"] = digest
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(report, sort_keys=True, indent=2) + "\n")
    with open(os.path.join(OUT, "index.sha256"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(digest + "\n")

    for key in ("D", "index_lower_bound", "index_upper_bound_from_cube", "index",
                "valuation_2", "valuation_3", "valuation_5", "valuation_7",
                "iota", "D_of_w", "w_content", "w_support",
                "index_after_coboundary_shift", "index_of_2z", "index_of_3z",
                "verdict", "artifact_sha256"):
        print(key, "=", report[key])
    return report


if __name__ == "__main__":
    main()

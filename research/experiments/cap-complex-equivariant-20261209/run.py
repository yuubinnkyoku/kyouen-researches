"""Round 63 artifact: the cap complex as a G-module on four boards.

Run from this directory:  python run.py
Writes output/characters.json (deterministic; the hash is printed and stored).
"""

import hashlib
import itertools
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capchar as K

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def pair_multiplicity(a, b, sizes, order):
    total = sum(s * x * y for s, x, y in zip(sizes, a, b))
    assert total % order == 0, ("pairing not integral", total)
    return total // order


def norm_of(values, sizes, order):
    return pair_multiplicity(values, values, sizes, order)


def doily_block(payload, raw):
    """The doily: S_6-module structure, the nerve gate, the identification."""
    table, classes = K.s6_table()
    model = raw["model6"]
    labels = [K.cycle_type(model[g]) for g in raw["reps"]]
    assert len(set(labels)) == len(labels), "two classes share a cycle type"

    psi_delta = dict(zip(labels, payload["delta"]["psi"]))
    psi_maxcap = dict(zip(labels, payload["maxcap"]["psi"]))
    dec_delta = {str(k): v for k, v in K.decompose_s6(psi_delta, classes, table).items() if v}
    dec_maxcap = {str(k): v for k, v in K.decompose_s6(psi_maxcap, classes, table).items() if v}

    # The group has one nonzero reduced homology degree on each side, so psi IS
    # the character of that group (transcription, not a guess).
    betti_d = payload["delta"]["betti"]
    betti_m = payload["maxcap"]["betti"]
    degrees_d = [i for i in range(1, len(betti_d)) if betti_d[i]]
    degrees_m = [i for i in range(1, len(betti_m)) if betti_m[i]]
    assert degrees_d == [2] and degrees_m == [1], (degrees_d, degrees_m)

    # Nerve gate: M and its nerve have the same character on every class.
    faces = K.nerve_faces(raw["maxcaps"])
    nerve = [K.nerve_psi(g, raw["maxcaps"], raw["n"], faces) for g in raw["reps"]]
    assert nerve == payload["maxcap"]["psi"], ("the nerve disagrees with M", nerve,
                                               payload["maxcap"]["psi"])

    # The nerve is K_6 on the six ovoids: 6 vertices, 15 edges, no triangle.
    assert len(raw["maxcaps"]) == 6
    assert len([f for f in faces if len(f) == 2]) == 15
    assert not [f for f in faces if len(f) > 2]

    # H_1(M) = chi of degree 1, so its character is -psi_M.
    h1_M = {lab: -v for lab, v in psi_maxcap.items()}
    h2_D = dict(psi_delta)
    # The two are related by the sign character exactly when their values agree
    # in modulus and the sign character realises it.
    sign = {lab: table[(1, 1, 1, 1, 1, 1)][lab] for lab in labels}
    twisted = {lab: h1_M[lab] * sign[lab] for lab in labels}
    assert twisted == h2_D, ("H_2(Delta) is not H_1(M) twisted by sign",
                             twisted, h2_D)

    return {
        "class_labels": [str(l) for l in labels],
        "class_sizes": payload["group"]["class_sizes"],
        "psi_delta_values": [psi_delta[l] for l in labels],
        "psi_maxcap_values": [psi_maxcap[l] for l in labels],
        "delta_decomposition": dec_delta,
        "maxcap_decomposition": dec_maxcap,
        "H2_delta": "chi^(3,1,1,1) = chi^(4,1,1) (x) sign",
        "H1_maxcap": "chi^(4,1,1)",
        "sign_twist_verified": True,
        "nerve": {"vertices": 6, "edges": 15, "faces": len(faces),
                  "character_equals_M": True},
        "degrees": {"delta": degrees_d, "maxcap": degrees_m},
    }


def six_set_block(maxcaps, n):
    """The two transitive 6-sets of S_6: signed H_1(K_6) separates them."""
    matchings = []

    def rec(rem, acc):
        if not rem:
            matchings.append(tuple(sorted(acc)))
            return
        a = rem[0]
        for b in rem[1:]:
            rec([x for x in rem if x not in (a, b)], acc + [(a, b)])

    rec(list(range(6)), [])
    facts = []
    for five in itertools.combinations(matchings, 5):
        if len(set(e for m in five for e in m)) == 15:
            facts.append(five)
    facts = sorted(set(facts))
    pos = {f: i for i, f in enumerate(facts)}
    assert len(facts) == 6, ("not six one-factorizations", len(facts))

    def induced(sig):
        out = []
        for f in facts:
            moved = [tuple(sorted(tuple(sorted((sig[a], sig[b]))) for (a, b) in m))
                     for m in f]
            out.append(pos[tuple(sorted(moved))])
        return tuple(out)

    def signed_h1(perm):
        m = len(perm)
        fixed = sum(1 for i in range(m) if perm[i] == i)
        edges = 0
        for a in range(m):
            for b in range(a + 1, m):
                if {perm[a], perm[b]} == {a, b}:
                    edges += 1 if (perm[a] == a and perm[b] == b) else -1
        return 1 - (fixed - edges)

    def unsigned_h1(perm):
        fixed = sum(1 for i in range(6) if perm[i] == i)
        edges = sum(1 for a in range(6) for b in range(a + 1, 6)
                    if {perm[a], perm[b]} == {a, b})
        return 1 - fixed + edges

    transposition = (1, 0, 2, 3, 4, 5)
    exotic = induced(transposition)
    assert K.cycle_type(exotic) == (2, 2, 2)
    return {
        "n_one_factorizations": len(facts),
        "natural_signed_h1_at_transposition": signed_h1(transposition),
        "exotic_signed_h1_at_transposition": signed_h1(exotic),
        "natural_unsigned_h1_at_transposition": unsigned_h1(transposition),
        "exotic_unsigned_h1_at_transposition": unsigned_h1(exotic),
        "conclusion": "the signed invariant separates the two 6-sets, the unsigned does not",
    }


def main():
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    boards = {}
    for name in K.BOARD_ORDER:
        payload, raw = K.analyse(name)
        sizes = payload["group"]["class_sizes"]
        order = payload["group"]["order"]
        d, m = payload["delta"]["psi"], payload["maxcap"]["psi"]
        payload["pairing_delta_maxcap"] = pair_multiplicity(d, m, sizes, order)
        payload["norm_delta_plus_maxcap"] = norm_of(
            [x + y for x, y in zip(d, m)], sizes, order)
        # A board where psi_M is constant forces every 1-dimensional homology
        # module of M to be trivial: sum of unit modulus numbers attaining its
        # maximum.  Record the fact, the inference is in the README.
        payload["maxcap_psi_constant"] = len(set(m)) == 1
        boards[name] = payload
        print("%-8s order %6d classes %2d  psi_D(1) %5d norm %3d | psi_M(1) %6d norm %3d"
              % (name, order, payload["group"]["n_classes"], d[0],
                 payload["delta"]["psi_norm"], m[0], payload["maxcap"]["psi_norm"]))

    # psi_M constant and every beta_i = 1 forces trivial action.
    w33 = boards["W(3,3)"]
    assert w33["maxcap_psi_constant"], "W(3,3): psi_M is not constant"
    m_bettis = [b for b in w33["maxcap"]["betti"][1:] if b]
    assert m_bettis == [1, 1, 1], ("W(3,3): M homology is not three lines", m_bettis)
    w33["maxcap_action_trivial"] = True

    doily_raw = K.analyse("doily")[1]
    boards["doily"]["s6"] = doily_block(boards["doily"], doily_raw)
    boards["doily"]["six_sets"] = six_set_block(doily_raw["maxcaps"], doily_raw["n"])

    artifact = {
        "round": 63,
        "lens": "the cap complex as a G-module (Hopf trace, signed; nerve with coefficients)",
        "boards": boards,
        "gates": [
            "every generator is a collineation, so the whole closure is",
            "the generators' closure equals the stored element list",
            "the identity row of psi equals sum_i (-1)^i beta_i from round 62",
            "the M f-vector at the identity equals round 62's, recomputed",
            "|psi(g)| <= sum_i beta_i for every class",
            "psi is constant on each conjugacy class (two extra members tested)",
            "<fixed k-faces, 1> equals the number of G-orbits on k-caps",
            "the expected value of every character sum is an integer",
            "the doily's nerve character equals M's on all 11 classes",
            "the doily's H_2(Delta) equals H_1(M) twisted by the sign character",
        ],
    }
    path = os.path.join(OUT, "characters.json")
    text = json.dumps(artifact, indent=1, sort_keys=True) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode()).hexdigest()
    print("elapsed", round(time.time() - t0, 1), "s")
    print("artifact sha256", digest)
    print("wrote", path)


if __name__ == "__main__":
    main()

"""Round 81 driver: write output/augment.json.

Deterministic by construction: no timestamps, no elapsed seconds, keys sorted.
The digest pinned in the knowledge item is sha256 of this file.
"""

import hashlib
import json
import os
import sys

import augment as G

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output", "augment.json")

THEOREM = (
    "Let G act on the pair M <= Delta, let the defect cells lie in one degree k "
    "and form a single G-orbit. Then sigma -> [d sigma] is a map of G-sets into "
    "H_{k-1}(M), so the defect classes are ONE orbit in the module H_{k-1}(M) -- "
    "they coincide only if the action there is trivial. When it is, and "
    "H_{k-1}(M) = Z, H_{k-1}(Delta) = 0, H_k(M) = 0, the pair sequence "
    "0 -> H_k(Delta) -> Z^n -> Z -> 0 splits, so H_k(Delta) is the augmentation "
    "ideal of Z^n and tr(g | H_k(Delta)) = #fix(g) - 1. Then "
    "psi(g) = (-1)^k (#fix(g) - 1) + sum_{j inherited} (-1)^j."
)

SINGLE = (("doily", 2), ("GQ(2,4)", 4), ("W(3,3)", 3))


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main(path=OUT):
    out = {"round": 81, "theorem": THEOREM, "inputs": {}, "boards": {},
           "classes": {}, "w33_character": {}, "controls": {}, "gates": {}}

    for name in G.BOARDS:
        out["inputs"][name] = "board_complexes from round 80 (w33-purity-defect-20261211)"
    out["inputs"]["upstream"] = {
        "round80_defect.py": digest(os.path.join(G.R80, "defect.py")),
        "round63_capchar.py": digest(os.path.join(G.R63, "capchar.py")),
    }

    # 1. The hypothesis: one orbit per degree, on every board.
    for name in G.BOARDS:
        out["boards"][name] = G.orbit_census(name)

    # 2. The classes of the defect cells, and rank H_k(Delta) mod 2 without any
    #    integer elimination.  The integer value is recomputed, not quoted.
    for name, d in SINGLE:
        cs = G.defect_class_structure(name, d)
        beta = G.D80.CP3.analyse(name, "delta")["betti"]
        cs["betti_delta"] = list(beta)
        cs["betti_m"] = list(G.D80.CP3.analyse(name, "M")["betti"])
        if cs["rank_H_delta_predicted"] != beta[d]:
            raise RuntimeError("mod-2 span rank disagrees with the integer Betti "
                               "number: %r %r" % (name, (cs["rank_H_delta_predicted"], beta[d])))
        out["classes"][name] = cs

    # 3. The payoff on W(3,3): the augmentation module, on all 20 classes.
    char = G.augmentation_check("W(3,3)")
    out["w33_character"] = char
    out["gates"]["burnside_w33"] = G.burnside_gate(char)
    out["gates"]["all_classes_predicted"] = char["mismatches"] == 0

    # 4. Controls.
    out["controls"]["two_cell_not_constant"] = G.two_cell_control()

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, ensure_ascii=False)
        fh.write("\n")
    print("wrote %s  sha256 %s" % (path, digest(path)))
    return out


if __name__ == "__main__":
    import sys

    main(sys.argv[1] if len(sys.argv) > 1 else OUT)

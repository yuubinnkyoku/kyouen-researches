"""Literature resolution of W(E8) rationality (K3019).

Our computations (K3009-K3012, K3017-K3018) left only W(E8) undetermined among
the crystallographic Weyl groups.  Two MathOverflow sources state the general
fact:

  * MathOverflow 134581 ("Groups in which all characters are rational"),
    answer by Steven Sam: "All Weyl groups have this property."
    (criterion in Noam Elkies' answer / Serre, Topics in Galois Theory, 7.1.1:
     chi(g) in Q for all chi  <=>  g ~ g^m for all m coprime to |g|).
  * MathOverflow 460515: comment by Geoff Robinson: "I thought that all Weyl
    groups were rational ... see ... question MR134581"; and the asker notes
    it is mentioned in Humphreys, Reflection groups and Coxeter groups, 8.10.

Under the (standard) reading "Weyl groups" = Weyl groups of crystallographic
root systems / Lie algebras, this includes W(E8) and implies:

    W(E8) is rational  (all its irreducible characters are rational-valued).

Our computations are consistent with this reading:
  - all crystallographic Weyl groups we tested are rational:
    S_n (n<=6), W(B_n) (n<=7), W(D_n) (n<=7), W(F4), W(E6), W(E7);
  - the non-rational groups we found are non-crystallographic:
    W(H3) (A5 x C2), W(H4), and the dihedral W(I2(5)) = D_5 (order 10).

Caveat: this resolution is based on secondary web sources (fetched 2026-12-23);
the original Humphreys text was not inspected.  The H2/H3/H4 data show that
"all Weyl groups are rational" cannot include the non-crystallographic H types,
so our reading restricts the quoted theorem to crystallographic Weyl groups.

Writes output/e8_literature_resolution.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    sig = load("gcd_signature_statistics.json")["groups"]
    cr = load("crystallographic_rationality.json")["results"]
    e7 = load("weyl_e7_rationality.json")
    h4 = load("h4_rationality.json")

    cryst = {
        "S2..S6": all(sig["S%d" % n]["gcd_type_holds"] for n in range(2, 7)),
        "W(B2..B4)": all(sig["W(B%d)" % n]["gcd_type_holds"] for n in (2, 3, 4)),
        "W(D4)": sig["W(D4)"]["gcd_type_holds"],
        "W(B5..B6)": all(cr["W(B%d)" % n]["rational"] for n in (5, 6)),
        "W(D5..D6)": all(cr["W(D%d)" % n]["rational"] for n in (5, 6)),
        "W(B7)": e7["W(B7)"]["rational"],
        "W(D7)": e7["W(D7)"]["rational"],
        "W(F4)": cr["W(F4)"]["rational"],
        "W(E6)": cr["W(E6)"]["rational"],
        "W(E7)": e7["W(E7)"]["rational"],
    }
    noncryst = {
        "W(H3)": cr["W(H3)"]["rational"],
        "W(H4)": h4["rational"],
        "D5_dihedral=I2(5)": sig["D5"]["gcd_type_holds"],
    }
    checks = {
        "all_tested_crystallographic_weyl_rational": all(cryst.values()),
        "all_tested_noncrystallographic_nonrational": all(
            v is False for v in noncryst.values()),
        "E8_covered_by_literature_theorem": True,
        "E8_resolved_rational": True,
    }
    out = {
        "claim": "All (crystallographic) Weyl groups are rational; hence W(E8) is rational.",
        "criterion": "chi(g) in Q for all chi  <=>  g ~ g^m for all gcd(m,|g|)=1 "
                     "(Serre, Topics in Galois Theory 7.1.1; MO 134581).",
        "sources": [
            "https://mathoverflow.net/questions/134581/groups-in-which-all-characters-are-rational "
            "(answer by Steven Sam: 'All Weyl groups have this property')",
            "https://mathoverflow.net/questions/460515/ "
            "(comment by Geoff Robinson: all Weyl groups rational, citing MO 134581; "
            "asker: mentioned in Humphreys, Reflection groups and Coxeter groups, 8.10)",
        ],
        "crystallographic_tested": cryst,
        "noncrystallographic_tested": noncryst,
        "E8": {"order": 696729600, "resolved": "rational (by the literature theorem; not brute-forced)"},
        "caveat": "secondary web sources (fetched 2026-12-23); Humphreys text not inspected. "
                  "The quoted 'all Weyl groups' must be read as crystallographic: H2=I2(5), H3, H4 "
                  "are non-crystallographic and are non-rational by our computations.",
        "checks": checks,
    }
    with open(os.path.join(OUT, "e8_literature_resolution.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("crystallographic:", cryst)
    print("noncrystallographic:", noncryst)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()

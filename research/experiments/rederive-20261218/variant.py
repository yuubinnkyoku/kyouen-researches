"""Robustness check: rebuild the char-2 tables with DIFFERENT irreducible moduli for GF(2^m),
and re-count the surface of CLAIM D over alternative models of F_4, F_8, F_16.

Every F_{2^m} is unique up to isomorphism, so all claimed numbers must be unchanged.
"""

import w_c
import w_d


def alt_moduli():
    """For each m, the smallest irreducible modulus different from the standard one."""
    out = {}
    for m in range(2, 7):
        for cand in range((1 << m) | 1, 1 << (m + 1), 2):
            if cand.bit_length() != m + 1 or cand == w_c.MODS[m]:
                continue
            if w_c.is_irreducible(m, cand)[0]:
                out[m] = cand
                break
    return out


def main():
    alts = alt_moduli()
    print("alternative (irreducible) moduli:", {m: (bin(w_c.MODS[m]), bin(alts[m]))
                                               for m in alts})
    claimed = w_c.CLAIMED
    ok = True
    for m in sorted(alts):
        types = [lam for lam in w_c.TYPES if w_c.lcm_of(lam) == m]
        w_c.MODS[m] = alts[m]
        for lam in types:
            r = w_c.type_census(lam)
            good = (r["sets"] == claimed[lam][0] and
                    r["general_position"] == claimed[lam][1])
            ok = ok and good
            print("  m=%d alt=%s  type %-14s sets=%4d gp=%3d  matches claim: %s"
                  % (m, bin(alts[m]), str(lam), r["sets"], r["general_position"], good))
        w_c.MODS[m] = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101,
                       6: 0b1000011}[m]
    print("all alternative-modulus results agree with the claim:", ok)

    # CLAIM D over alternative models of F_4, F_8, F_16
    print()
    for m in (2, 3, 4):
        w_d.MODS[m] = alts[m]
        n, total = w_d.count_points(m)
        s = w_d.singular_points(m)
        print("  q=%2d with modulus %s: #X(F_q)=%5d  singular=%d"
              % (2 ** m, bin(alts[m]), n, len(s)))
        w_d.MODS[m] = {2: 0b111, 3: 0b1011, 4: 0b10011}[m]


if __name__ == "__main__":
    main()

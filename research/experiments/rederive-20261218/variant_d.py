"""CLAIM D re-counted over alternative models of the fields (different irreducible moduli).

GF(4) has a unique irreducible quadratic (x^2+x+1) so there is nothing to vary for m = 2;
for m = 3 and m = 4 the reciprocal alternatives x^3+x^2+1 and x^4+x^3+1 are used.
"""

import w_d

ALT = {3: 0b1101, 4: 0b11001}          # x^3+x^2+1, x^4+x^3+1 (both irreducible)
STD = {2: 0b111, 3: 0b1011, 4: 0b10011}


def main():
    for m, mod in ALT.items():
        w_d.MODS[m] = mod
        n, total = w_d.count_points(m)
        s = w_d.singular_points(m)
        print("q=%2d  modulus %s : #X(F_q) = %5d (of %5d), singular points = %d"
              % (2 ** m, bin(mod), n, total, len(s)))
        w_d.MODS[m] = STD[m]
    # restore/confirm the standard model numbers for q = 4, 8, 16
    for m in (2, 3, 4):
        n, total = w_d.count_points(m)
        s = w_d.singular_points(m)
        print("q=%2d  modulus %s : #X(F_q) = %5d (of %5d), singular points = %d  [standard]"
              % (2 ** m, bin(STD[m]), n, total, len(s)))


if __name__ == "__main__":
    main()

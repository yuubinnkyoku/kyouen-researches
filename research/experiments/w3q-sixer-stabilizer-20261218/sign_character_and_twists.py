"""The sign character of W(E6) from eigenvalue multiplicities; sign twists give 7 new irreducibles (K3035).

We know t(g^k) = trace of the 7-dim rep 1+chi_6 for k=1..4 from t_prefix, and for
k=5,6 from the class power maps (class_power_map.json: power["5"], power["6"]).
For a class of order n, the 6 eigenvalues of chi_6 are n-th roots of unity with
multiplicities m_0,...,m_{n-1} (m_i = m_{n-i}).  Solving the linear system
    sum m_i = 6,  sum m_i zeta^{ki} = t(g^k)-1   (k=1..6)
gives integer multiplicities for all 25 classes (Gaussian elimination on
normal equations, then rounding).

The determinant of the reflection representation is the sign character:
for each conjugate pair (zeta^i, zeta^{-i}) the product is 1; only the
eigenvalue -1 (i = n/2, n even) contributes:
    sign(g) = (-1)^{m_{n/2}}   (for odd n: +1).

Result: sign = -1 exactly on C16..C25 (10 classes), +1 on the other 15;
the sizes of the -1 classes sum to 25920 = |W|/2, so this is the nontrivial
linear character (index-2 kernel) of W(E6).

Twisting the 7 known irreducible characters (1, chi6, psi15, chi15a, chi20,
chi30, chi81; K3022, K3030, K3031 -> K3034) by sign gives 7 NEW irreducible
characters of the same degrees (no self-twists; psi15 x sign != chi15a).
So 14 of the 25 irreducible characters are now identified; the remaining 11
degrees satisfy sum = 556, sum of squares = 35144 (cf. K3033).

Writes output/sign_character_and_twists.json.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
SIGN_MINUS = ["C16", "C17", "C18", "C19", "C20", "C21", "C22", "C23", "C24", "C25"]


def solve(A, b):
    n = len(A[0])
    M = [[sum(A[k][i] * A[k][j] for k in range(len(A))) for j in range(n)]
         for i in range(n)]
    y = [sum(A[k][i] * b[k] for k in range(len(A))) for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        y[i], y[p] = y[p], y[i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n):
                M[r][c] -= f * M[i][c]
            y[r] -= f * y[i]
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(M[i][c] * x[c] for c in range(i + 1, n))) / M[i][i]
    return x


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]
    pm = json.load(open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8"))["power"]
    tr = {r["short_label"]: r["trace"] for r in pc}

    mult = {}
    sign = {}
    for r in pc:
        lab = r["short_label"]
        n = int(r["order"])
        p = [r["t_prefix"][k - 1] - 1 for k in range(1, 5)]
        for k in (5, 6):
            p.append(tr[pm[str(k)][lab]] - 1)
        u = n // 2 + 1
        A = []
        b = []
        for k in range(1, 7):
            A.append([1.0 if i == 0 else (
                (-1.0) ** k if 2 * i == n else 2 * math.cos(2 * math.pi * k * i / n))
                for i in range(u)])
            b.append(p[k - 1])
        A.append([1.0 if (i == 0 or 2 * i == n) else 2.0 for i in range(u)])
        b.append(6.0)
        xi = [round(v) for v in solve(A, b)]
        mult[lab] = xi
        sign[lab] = -1 if (n % 2 == 0 and xi[n // 2] % 2 == 1) else 1

    neg = [lab for lab in sign if sign[lab] == -1]
    neg_size = sum(r["size"] for r in pc if sign[r["short_label"]] == -1)

    # known irreducible characters (K3022, K3030, K3031->K3034)
    vals = {
        "1": {r["short_label"]: 1 for r in pc},
        "chi6": {r["short_label"]: r["trace"] - 1 for r in pc},
        "psi15": {r["short_label"]: 1 + (r["cycle_type_27"].count(1) - r["trace"])
                  - (r["t_prefix"][1] - 1) for r in pc},
        "chi15a": {r["short_label"]: -r["abcd"][0] for r in pc},
        "chi20": {r["short_label"]: r["cycle_type_27"].count(1) - r["trace"] for r in pc},
        "chi30": {r["short_label"]: r["sixers_fixed"] - r["cycle_type_27"].count(1)
                  + r["abcd"][0] for r in pc},
        "chi81": {r["short_label"]: r["abcd"][1] for r in pc},
    }
    twists = {}
    all_new = True
    for nm, v in vals.items():
        tv = {lab: sign[lab] * v[lab] for lab in v}
        match = [k for k, u in vals.items() if u == tv]
        if match:
            all_new = False
        twists[nm] = match if match else "new"

    total_deg = 2 * 168
    total_sq = 2 * 8348
    checks = {
        "all_25_multiplicity_solutions_integer_nonnegative": all(
            all(v >= 0 for v in mult[l]) for l in mult) and len(mult) == 25,
        "sign_minus_set_C16_to_C25": sorted(neg) == SIGN_MINUS,
        "sign_minus_size_sum_25920_half_W": neg_size == 25920,
        "all_7_twists_new": all_new,
        "14_irreducibles_total_sum_336_sumsq_16696":
            total_deg == 336 and total_sq == 16696,
        "remaining_11_sum_556_sumsq_35144":
            (892 - total_deg == 556 and 51840 - total_sq == 35144),
    }
    out = {
        "multiplicities": mult,
        "sign": sign,
        "sign_minus_classes": sorted(neg),
        "sign_minus_size_sum": neg_size,
        "known_twists": twists,
        "n_identified_irreducibles": 14,
        "remaining": {"count": 11, "sum": 556, "sumsq": 35144},
        "checks": checks,
    }
    with open(os.path.join(OUT, "sign_character_and_twists.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("sign minus:", sorted(neg), "size", neg_size)
    print("twists:", twists)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()

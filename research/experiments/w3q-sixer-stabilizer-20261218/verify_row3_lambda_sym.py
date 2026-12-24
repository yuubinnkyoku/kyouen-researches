"""Step 3: independently compute Lambda^k V and Sym^k V (V = row3 reflection rep)
from eigenvalues/power sums in the reconstructed W(E6); compare K3112 JSON.
"""
import json, os, sys, math
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w3q_lib as L

EXP = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218"
OUT = os.path.join(EXP, "output")
SCR = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    ct = load("w_e6_character_table.json")
    labels, cv, deg = ct["labels"], ct["character_values"], ct["degrees"]
    n = 25
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    sizes = [pc[c]["size"] for c in labels]
    W = 51840
    s1 = json.load(open(os.path.join(SCR, "step1_group.json"), encoding="utf-8"))
    traceV = [s1["traceV"][c] for c in labels]

    # rebuild group and class map
    ls = L.lines27()
    gens, mats = L.generator_data(ls)
    parent, gen_of, order = L.enumerate_group(gens)
    classes = L.conjugacy_classes(order, gens)
    sig2lab = {}
    for c in labels:
        e = pc[c]
        sig2lab[(e["size"], e["order"], tuple(e["cycle_type_27"]))] = c
    lab2class = {}
    for members in classes:
        rep = members[0]
        sig = (len(members), L.perm_order(rep), L.cycle_type(rep))
        lab2class[sig2lab[sig]] = members
    reps = [lab2class[c][0] for c in labels]
    # map every perm -> label index
    lab_index = {}
    for li, c in enumerate(labels):
        for x in lab2class[c]:
            lab_index[x] = li

    # ---- class of g^d for d=1..6, power sums p_d = chi_V(g^d)
    pd = [[None] * 7 for _ in range(n)]
    for li in range(n):
        for d in range(1, 7):
            gd = L.perm_power(reps[li], d)
            pd[li][d] = traceV[lab_index[gd]]
    # consistency: p_1 must equal traceV
    assert all(pd[i][1] == traceV[i] for i in range(n))

    def newton(p, kmax):
        """Return e[1..kmax], h[1..kmax] as Fractions."""
        e = [Fraction(0)] * (kmax + 1)
        h = [Fraction(0)] * (kmax + 1)
        e[0] = h[0] = Fraction(1)
        for m in range(1, kmax + 1):
            se = sum((-1) ** (d - 1) * e[m - d] * p[d] for d in range(1, m + 1))
            sh = sum(h[m - d] * p[d] for d in range(1, m + 1))
            e[m] = se / m
            h[m] = sh / m
        return e, h

    lam = {}
    sym = {}
    for li in range(n):
        p = [None] + [pd[li][d] for d in range(1, 7)]
        e, h = newton(p, 6)
        for k in range(1, 7):
            lam.setdefault(k, [0] * n)[li] = e[k]
            sym.setdefault(k, [0] * n)[li] = h[k]

    def decomp(v):
        out = {}
        for i in range(n):
            m = Fraction(sum(sizes[j] * v[j] * cv[i][j] for j in range(n)), W)
            assert m.denominator == 1, (i, m)
            if m:
                out[i] = int(m)
        return out

    lam_dec = {k: decomp([int(x) for x in lam[k]]) for k in range(1, 7)}
    sym_dec = {k: decomp([int(x) for x in sym[k]]) for k in range(1, 7)}
    print("independent Lambda:", {k: {str(a): b for a, b in v.items()} for k, v in lam_dec.items()})
    print("independent Sym:", {k: {str(a): b for a, b in v.items()} for k, v in sym_dec.items()})

    ring = load("reflection_lambda_ring.json")
    json_lam = {int(k): {int(a): b for a, b in v.items()} for k, v in ring["lambda_powers"].items()}
    json_sym = {int(k): {int(a): b for a, b in v.items()} for k, v in ring["symmetric_powers"].items()}
    print("lambda JSON == independent:", json_lam == lam_dec)
    print("sym JSON == independent:", json_sym == sym_dec)
    if json_lam != lam_dec:
        for k in range(1, 7):
            if json_lam[k] != lam_dec[k]:
                print(" lam diff k", k, json_lam[k], lam_dec[k])
    if json_sym != sym_dec:
        for k in range(1, 7):
            if json_sym[k] != sym_dec[k]:
                print(" sym diff k", k, json_sym[k], sym_dec[k])

    lam_dims_j = [sum(deg[i] * m for i, m in json_lam[k].items()) for k in range(1, 7)]
    sym_dims_j = [sum(deg[i] * m for i, m in json_sym[k].items()) for k in range(1, 7)]
    exp_lam_dims = [math.comb(6, k) for k in range(1, 7)]
    exp_sym_dims = [math.comb(5 + k, k) for k in range(1, 7)]
    print("lambda dims JSON:", lam_dims_j, "expected", exp_lam_dims,
          "match", lam_dims_j == exp_lam_dims == ring["lambda_dims"])
    print("sym dims JSON:", sym_dims_j, "expected", exp_sym_dims,
          "match", sym_dims_j == exp_sym_dims == ring["symmetric_dims"])

    # rows of Lambda powers
    lam_rows = [list(json_lam[k].keys()) for k in range(1, 7)]
    print("lambda rows (min row index; all single):", lam_rows)
    print("lambda all irreducible:", all(len(v) == 1 for v in lam_dec.values()))
    print("Lambda^6 == sign row0:", json_lam[6] == {0: 1})

    # ---- 27 lines permutation character: fixed point counts from our cycle types
    ours_ct = s1["our_cycle_types"]
    pi_lines = [ours_ct[c]["lines27"].count(1) for c in labels]
    pi_dec = decomp(pi_lines)
    print("pi_lines27 independent decomp:", pi_dec)
    print("pi_lines27 JSON:", ring["pi_lines27"])
    pi_ok = ({str(k): v for k, v in pi_dec.items()} == ring["pi_lines27"])
    print("pi_lines27 JSON matches independent:", pi_ok)
    # V + Sym^2 V identity at character level
    ident_ok = all(pi_lines[j] == cv[1][j] + cv[3][j] + cv[11][j] for j in range(n))
    ident_ok2 = all(pi_lines[j] == (cv[3][j] + sum(cv[i][j] * m for i, m in sym_dec[2].items()))
                    for j in range(n))
    print("pi_lines == 1(row1)+row3+row11 :", ident_ok)
    print("pi_lines == V + Sym^2V :", ident_ok2)
    print("Sym^2 rows:", sym_dec[2])

    # ---- tensor identity V x V = Sym^2 + Lambda^2
    vv = [cv[3][j] ** 2 for j in range(n)]
    vv_dec = decomp(vv)
    print("V x V decomp:", vv_dec)
    sum_dec = {}
    for k in (sym_dec[2], lam_dec[2]):
        for i, m in k.items():
            sum_dec[i] = sum_dec.get(i, 0) + m
    print("V x V == Sym2 + Lambda2:", vv_dec == sum_dec)

    # ---- compare old row2 JSON: even powers unchanged; odd powers sign-twisted
    old = json.load(open(os.path.join(SCR, "old_row2_reflection_lambda_ring.json"), encoding="utf-8"))
    old_lam = {int(k): {int(a): b for a, b in v.items()} for k, v in old["lambda_powers"].items()}
    old_sym = {int(k): {int(a): b for a, b in v.items()} for k, v in old["symmetric_powers"].items()}
    even_lam = all(old_lam[k] == lam_dec[k] for k in (2, 4, 6))
    even_sym = all(old_sym[k] == sym_dec[k] for k in (2, 4, 6))
    print("old row2 JSON even-k lambda identical:", even_lam)
    print("old row2 JSON even-k sym identical:", even_sym)
    # sign twist permutation of rows
    sign = cv[0]
    twist = {}
    for i in range(n):
        tgt = [j for j in range(n) if [sign[k] * cv[i][k] for k in range(n)] == cv[j]]
        assert len(tgt) == 1, (i, tgt)
        twist[i] = tgt[0]
    def twist_dec(d):
        return {twist[i]: m for i, m in d.items()}
    odd_lam = all(old_lam[k] == twist_dec(lam_dec[k]) for k in (1, 3, 5))
    odd_sym = all(old_sym[k] == twist_dec(sym_dec[k]) for k in (1, 3, 5))
    print("old row2 JSON odd-k lambda == sign-twisted row3:", odd_lam)
    print("old row2 JSON odd-k sym == sign-twisted row3:", odd_sym)

    # delta check: row2 == sign*row3
    print("row2 == sign row3:", [sign[j] * cv[3][j] for j in range(n)] == cv[2])

    res = {
        "pd": pd,
        "traceV": traceV,
        "lambda_independent": {str(k): {str(a): b for a, b in v.items()} for k, v in lam_dec.items()},
        "sym_independent": {str(k): {str(a): b for a, b in v.items()} for k, v in sym_dec.items()},
        "json_lambda_matches": json_lam == lam_dec,
        "json_sym_matches": json_sym == sym_dec,
        "lambda_dims_match": lam_dims_j == exp_lam_dims == ring["lambda_dims"],
        "sym_dims_match": sym_dims_j == exp_sym_dims == ring["symmetric_dims"],
        "pi_lines_decomp": pi_dec,
        "pi_lines_identity_ok": ident_ok and ident_ok2,
        "old_even_lam": even_lam, "old_even_sym": even_sym,
        "old_odd_lam_sign_twist": odd_lam, "old_odd_sym_sign_twist": odd_sym,
        "sign_twist_row_map": twist,
    }
    with open(os.path.join(SCR, "step3_result.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print("saved step3_result.json")


if __name__ == "__main__":
    main()

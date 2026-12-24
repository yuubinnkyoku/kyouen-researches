"""Step 4: independently compute Schur functors S_lambda(V) for lambda |- 2,3,4
via Jacobi-Trudi on power sums p_d=chi_V(g^d); compare K3117 JSON.
"""
import json, os, sys, ast, math
from fractions import Fraction
from itertools import permutations

SCR = os.path.dirname(os.path.abspath(__file__))
EXP = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218"
OUT = os.path.join(EXP, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def det_frac(M):
    n = len(M)
    tot = Fraction(0)
    for perm in permutations(range(n)):
        # sign
        sgn = 1
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    sgn = -sgn
        prod = Fraction(1)
        for i in range(n):
            prod *= M[i][perm[i]]
        tot += sgn * prod
    return tot


def hook_content_dim(lam, n=6):
    conj = [sum(1 for x in lam if x > j) for j in range(max(lam))]
    prod = Fraction(1)
    for i, rowlen in enumerate(lam):
        for j in range(rowlen):
            hook = rowlen - j - 1 + conj[j] - i - 1 + 1
            prod *= Fraction(n + j - i, hook)
    return prod


def main():
    ct = load("w_e6_character_table.json")
    labels, cv, deg = ct["labels"], ct["character_values"], ct["degrees"]
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    sizes = [pc[c]["size"] for c in labels]
    W = 51840
    s3 = json.load(open(os.path.join(SCR, "step3_result.json"), encoding="utf-8"))
    pd = s3["pd"]  # n x 7

    n = 25

    def h_from_p(p, kmax=4):
        h = [Fraction(0)] * (kmax + 1)
        h[0] = Fraction(1)
        for m in range(1, kmax + 1):
            h[m] = sum(h[m - d] * p[d] for d in range(1, m + 1)) / m
        return h

    def decomp(v):
        out = {}
        for i in range(n):
            m = Fraction(sum(sizes[j] * v[j] * cv[i][j] for j in range(n)), W)
            assert m.denominator == 1, (i, m)
            if m:
                out[i] = int(m)
        return out

    partitions = [(2,), (1, 1), (3,), (2, 1), (1, 1, 1),
                  (4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
    computed = {}
    for lam in partitions:
        vals = []
        for li in range(n):
            p = [None] + [pd[li][d] for d in range(1, 5)]
            h = h_from_p(p, 4)
            L = len(lam)
            M = [[h[lam[i] - i + j] if 0 <= lam[i] - i + j <= 4 else Fraction(0)
                  for j in range(L)] for i in range(L)]
            s = det_frac(M)
            assert s.denominator == 1, (lam, li, s)
            vals.append(int(s))
        dec = decomp(vals)
        dim = sum(deg[i] * m for i, m in dec.items())
        hc = hook_content_dim(lam, 6)
        computed[lam] = {"decomposition": dec, "dim": dim, "identity_value": vals[0],
                         "hook_content_dim": hc}
        print(lam, "dec", dec, "dim", dim, "id", vals[0], "hc", hc)

    js = load("reflection_schur_functors.json")
    results = js["results"]
    all_ok = True
    for key, r in sorted(results.items()):
        lam = tuple(r["partition"])
        comp = computed.get(lam)
        if comp is None:
            print("partition in JSON not computed:", lam)
            all_ok = False
            continue
        jd = {int(k): v for k, v in r["decomposition"].items()}
        match = (jd == comp["decomposition"] and r["dim"] == comp["dim"]
                 and r["hook_content_dim"] == comp["hook_content_dim"]
                 and comp["hook_content_dim"] == comp["dim"])
        print("JSON", key, "matches:", match,
              "" if match else (jd, r["dim"], r["hook_content_dim"], comp))
        if not match:
            all_ok = False
    print("all 10 JSON Schur entries match independent computation:", all_ok)
    print("JSON checks block:", js["checks"])

    # n=3 headline claims
    n3 = {lam: computed[lam]["decomposition"] for lam in [(3,), (2, 1), (1, 1, 1)]}
    print("n=3:", n3)
    print("n=4:", {lam: computed[lam]["decomposition"] for lam in [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]})
    print("dims n3:", [computed[l]["dim"] for l in [(3,), (2, 1), (1, 1, 1)]])
    print("dims n4:", [computed[l]["dim"] for l in [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]])

    # cross-checks against step3 Sym/Lambda
    s3res = s3
    sym_cross = all(
        computed[(k,)]["decomposition"] == {int(a): b for a, b in s3res["sym_independent"][str(k)].items()}
        for k in (2, 3, 4))
    lam_cross = all(
        computed[(1,) * k]["decomposition"] == {int(a): b for a, b in s3res["lambda_independent"][str(k)].items()}
        for k in (2, 3, 4))
    print("S_(k) == Sym^k for k=2,3,4:", sym_cross)
    print("S_(1^k) == Lambda^k k=2,3,4:", lam_cross)

    out = {"computed": {str(k): {"decomposition": {str(a): b for a, b in v["decomposition"].items()},
                                 "dim": v["dim"], "hook_content_dim": int(v["hook_content_dim"])}
                        for k, v in computed.items()},
           "all_json_matches": all_ok, "sym_cross": sym_cross, "lam_cross": lam_cross}
    with open(os.path.join(SCR, "step4_result.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("saved step4_result.json")


if __name__ == "__main__":
    main()

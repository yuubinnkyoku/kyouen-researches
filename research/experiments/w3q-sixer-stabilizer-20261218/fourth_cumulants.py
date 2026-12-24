"""Mixed fourth cumulants of configuration counts: all 715 positive (K3123).

K3121 found all single kappa3, kappa4 and all 220 mixed third cumulants
positive at Haar and q=2.  Here we compute all 715 mixed fourth cumulants
(10 schemes, multisets of size 4) exactly:

  kappa(X_a,X_b,X_c,X_d) = sum_{pi partition of 4 positions}
      (|pi|-1)! (-1)^{|pi|-1} prod_{B in pi} E[prod_{i in B} X_i].

Result: all 715 mixed fourth cumulants are STRICTLY POSITIVE at Haar and q=2
(no zeros, no negatives).

Writes output/fourth_cumulants.json.
"""
import itertools
import json
import math
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def set_partitions(seq):
    if not seq:
        yield []
        return
    first = seq[0]
    for rest in set_partitions(seq[1:]):
        yield [[first]] + rest
        for i in range(len(rest)):
            yield rest[:i] + [[first] + rest[i]] + rest[i + 1:]


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    def P(c, q):
        a, b, cc, d = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d

    weights = {
        "Haar": {c: Fraction(pc[c]["size"], W) for c in labels},
        "q2": {c: Fraction(pc[c]["size"] * P(c, 2), W * 16) for c in labels},
    }
    mixed = {}
    minmax = {}
    for reg, w in weights.items():
        cache = {}

        def moment(tup):
            if tup not in cache:
                cache[tup] = sum(
                    w[c] * math.prod(pi(S, c) for S in tup)
                    for c in labels)
            return cache[tup]

        def kappa(tup):
            tot = Fraction(0)
            for part in set_partitions(list(tup)):
                coeff = math.factorial(len(part) - 1) * (
                    (-1) ** (len(part) - 1))
                prod = Fraction(1)
                for block in part:
                    prod *= moment(tuple(sorted(block)))
                tot += coeff * prod
            return tot

        mm = {}
        vals = []
        for tup in itertools.combinations_with_replacement(schemes, 4):
            k = kappa(tup)
            mm["|".join(tup)] = str(k)
            vals.append(k)
        mixed[reg] = mm
        minmax[reg] = {
            "min": str(min(vals)), "min_float": float(min(vals)),
            "max": str(max(vals)), "max_float": float(max(vals)),
            "positive": sum(1 for v in vals if v > 0),
            "zero": sum(1 for v in vals if v == 0),
            "negative": sum(1 for v in vals if v < 0),
        }

    exp_single_k4 = {
        "lines27": "59", "ds36": "91", "tri45": "133", "sixers72": "1104",
        "int135": "9249", "skew216": "54464", "pairs351": "392273",
        "flags135": "9249", "sixerline432": "811530",
        "dsline432": "811530"}
    checks = {
        "counts_715_both": (len(mixed["Haar"]) == 715
                            and len(mixed["q2"]) == 715),
        "all_715_positive_Haar": minmax["Haar"]["positive"] == 715,
        "all_715_positive_q2": minmax["q2"]["positive"] == 715,
        "no_zero_negative": all(
            minmax[reg]["zero"] == 0 and minmax[reg]["negative"] == 0
            for reg in ("Haar", "q2")),
        "single_kappa4_positive_expected": all(
            mixed["Haar"][f"{S}|{S}|{S}|{S}"] == exp_single_k4[S]
            for S in schemes),
    }
    out = {
        "title": "Mixed fourth cumulants of configuration counts: all 715 positive",
        "mixed_fourth_cumulants": mixed,
        "summary": minmax,
        "checks": checks,
    }
    with open(os.path.join(OUT, "fourth_cumulants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for reg in ("Haar", "q2"):
        print(reg, minmax[reg])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()

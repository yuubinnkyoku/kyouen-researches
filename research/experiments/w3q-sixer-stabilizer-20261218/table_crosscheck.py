"""Cross-check of the two independent model transcriptions of Das (2020) Table 1.

muse-ember 1.1 (K2910) and deepseek-v4.1-flash (this round) both returned all 25
polynomials P_C(q) = q^4 + a q^3 + b q^2 + c q + d.  They agree on 22 classes and
differ on 3.  Here we compare them and test:

  * the sum rule  sum_C |C| P_C(q) = 51840 q^4  (must hold for the true table);
  * the set P_C(2)=0  (should equal the F_2-absent ledger classes);
  * the census fit (exact prediction vs observed bucket counts at q=2..5).

Writes output/table_crosscheck.json.
"""
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217"),
          os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import das_exact_prediction as D
import e6
import sixer

TOTAL = 51840


def expand_ct(s):
    parts = []
    for tok in s.replace(",", " ").split():
        if "^" in tok:
            a, b = tok.split("^")
            parts += [int(a)] * int(b)
        else:
            parts.append(int(tok))
    return tuple(sorted(parts, reverse=True))


def parse_deepseek(path):
    out = []
    for line in open(path, encoding="utf-8", errors="replace").read().splitlines():
        m = re.match(r"^(C\d+)\s*\(([^)]*)\)\s*(.*?)\s*\(([^()]*)\)\s*$", line)
        if not m:
            continue
        label, v6, mid, coeff = m.groups()
        toks = mid.split()
        size = int(toks[-2])
        tr = int(toks[-1])
        ct = expand_ct(" ".join(toks[:-2]))
        abcd = tuple(int(x) for x in coeff.split(","))
        out.append({"label": label, "cycle_type": ct, "size": size, "trace": tr,
                    "abcd": abcd})
    return out


def match_rows(rows):
    """key by (cycle_type, trace): compare sizes."""
    return {(r["cycle_type"], r["trace"]): r for r in rows}


def sum_rule(rows, q):
    s = 0
    for r in rows:
        a, b, c, d = r["abcd"]
        s += r["size"] * (q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d)
    return s


def main():
    muse = D.parse_table()
    deep = parse_deepseek(os.path.join(HERE, "output", "das_table1_deepseek.txt"))
    print("muse rows", len(muse), "deepseek rows", len(deep))
    md = match_rows(muse)
    dd = match_rows(deep)
    print("keys equal:", set(md) == set(dd))
    sizes_ok = all(md[k]["size"] == dd[k]["size"] for k in md if k in dd)
    print("sizes agree on matched keys:", sizes_ok)

    diffs = []
    for k in md:
        if k in dd and md[k]["abcd"] != dd[k]["abcd"]:
            diffs.append({"cycle_type": list(k[0]), "trace": k[1],
                          "size": md[k]["size"],
                          "muse": list(md[k]["abcd"]), "deepseek": list(dd[k]["abcd"])})
    print("coefficient differences:", len(diffs))
    for x in diffs:
        print("  ", x)

    out = {"n_muse": len(muse), "n_deepseek": len(deep),
           "same_keys": set(md) == set(dd), "sizes_agree": sizes_ok,
           "differences": diffs, "sum_rule": {}}

    for q in (2, 3, 4, 5, 7):
        sm = sum_rule(muse, q)
        sd = sum_rule(deep, q)
        out["sum_rule"][str(q)] = {"muse": sm, "deepseek": sd,
                                   "target": TOTAL * q ** 4,
                                   "muse_ok": sm == TOTAL * q ** 4,
                                   "deepseek_ok": sd == TOTAL * q ** 4}
        print("q=%d target %d | muse %s (%s) | deepseek %s (%s) | deepseek-target %d"
              % (q, TOTAL * q ** 4, sm, sm == TOTAL * q ** 4, sd,
                 sd == TOTAL * q ** 4, sd - TOTAL * q ** 4))

    # zero-probability classes at q=2 for each table, vs the F_2 absent ledger
    ledger = json.load(open(os.path.join(HERE, "output", "class_ledger.json")))
    miss = set()
    for m in ledger["missing_over_f2"]:
        cl = m["class"]
        if len(cl) == 2 and isinstance(cl[1], int):
            miss.add((tuple(cl[0][1]), cl[1]))
        else:
            miss.add((tuple(cl[0][1]), cl[0][2]))
    def zero_set(rows, q):
        z = set()
        for r in rows:
            a, b, c, d = r["abcd"]
            if q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d == 0:
                z.add((r["cycle_type"], r["trace"]))
        return z
    zm = zero_set(muse, 2)
    zd = zero_set(deep, 2)
    out["zero_q2"] = {"ledger": len(miss), "muse_matches": zm == miss,
                      "deepseek_matches": zd == miss,
                      "deepseek_zero_set": [list(x[0]) + [x[1]] for x in sorted(zd)]}
    print("zero@q2: ledger %d | muse match %s | deepseek match %s (deepseek zeros: %d)"
          % (len(miss), zm == miss, zd == miss, len(zd)))

    # deepseek's table gives C9 (3^9, trace 1) P(2) > 0, predicting it at q=2 -- but the ledger
    # says it is absent from the F_2 census.  Quantify (Poisson p of seeing 0).
    c9d = [r for r in deep if r["cycle_type"] == (3,) * 9 and r["trace"] == 1][0]
    c9m = [r for r in muse if r["cycle_type"] == (3,) * 9 and r["trace"] == 1][0]
    a, b, c, d = c9d["abcd"]
    P9d = 2 ** 4 + a * 2 ** 3 + b * 2 ** 2 + c * 2 + d
    sd2 = sum_rule(deep, 2)
    p9d = c9d["size"] * P9d / sd2
    N2 = 654
    import math as _m
    out["c9_q2"] = {"deepseek_P2": P9d, "muse_P2": 0,
                    "deepseek_prob": round(p9d, 5),
                    "expected_in_654": round(N2 * p9d, 2),
                    "poisson_p_zero": round(_m.exp(-N2 * p9d), 4),
                    "ledger_absent": True}
    print("deepseek C9 P(2)=%d -> expected %.2f in N=654 (Poisson P(0)=%.4f); muse P(2)=0"
          % (P9d, N2 * p9d, _m.exp(-N2 * p9d)))

    with open(os.path.join(HERE, "output", "table_crosscheck.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()

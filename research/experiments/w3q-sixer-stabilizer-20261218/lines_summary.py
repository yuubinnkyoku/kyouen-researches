"""Summary + verification record for the line-count check of the F_3 witnesses (K2908).

Reads output/lines_on_surface.json (raw counts from lines_on_surface.py), adds:
  * the total number of lines in PG(3,F_q) for q = 2,3,4,9,27 (Gaussian binomial
    [4 choose 2]_q), checked against the enumeration;
  * the Fermat sanity check (#lines over F_4 = 27) and over F_2 = 7;
  * the predicted Fix(g^k) from each witness's cycle type;
  * the uniqueness of the Fix signature (Fix g, Fix g^2, Fix g^3) among the 25 classes.

Writes output/lines_verification.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217"),
          os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import census  # noqa: E402
import lines_on_surface as L  # noqa: E402


def gauss_binom(n, k, q):
    num = 1
    den = 1
    for i in range(k):
        num *= q ** n - q ** i
        den *= q ** k - q ** i
    return num // den


def fix_count(cycle_type, k):
    """#Fix(g^k) for a permutation with the given cycle lengths."""
    return sum(c for c in cycle_type if k % c == 0)


def main():
    raw = json.load(open(os.path.join(HERE, "output", "lines_on_surface.json")))
    out = {"total_lines": {}, "gauss_binom": {}, "sanity": {}, "witnesses": {}}
    for q in (2, 3, 4, 9, 27):
        F = census.field(q)
        out["total_lines"][str(q)] = sum(1 for _ in L.rref_lines(F))
        out["gauss_binom"][str(q)] = gauss_binom(4, 2, q)

    fermat = {tuple(e): 1 for e in census.MONO if sorted(e) == [0, 0, 0, 3]}
    out["sanity"]["fermat_lines_F4"] = L.count_lines(fermat, 4)
    out["sanity"]["fermat_lines_F2"] = L.count_lines(fermat, 2)

    for name in ("w1", "w2"):
        w = raw[name]
        ct = w["class"]["cycle_type"]
        # cycle type string like '4^6 1^3' or '6^4 3'
        parts = []
        for tok in ct.split():
            if "^" in tok:
                a, b = tok.split("^")
                parts += [int(a)] * int(b)
            else:
                parts.append(int(tok))
        pred = {str(k): fix_count(parts, k) for k in (1, 2, 3)}
        out["witnesses"][name] = {"class": w["class"], "lines": w["lines"],
                                  "predicted_fix": pred,
                                  "match": all(int(w["lines"][{1: "3", 2: "9", 3: "27"}[k]])
                                               == pred[str(k)] for k in (1, 2, 3))}

    # uniqueness of the (Fix g, Fix g^2, Fix g^3) signature among the 25 classes
    import e6
    import sixer
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    from collections import defaultdict
    sig = defaultdict(list)
    for (order, cyc, tr), members in classes.items():
        s = tuple(fix_count(cyc, k) for k in (1, 2, 3))
        sig[s].append({"order": order, "cycle_type": list(cyc), "trace": tr,
                       "size": len(members)})
    out["signature_classes"] = {("%d,%d,%d" % s): v for s, v in sig.items()}
    out["signature_unique_count"] = sum(1 for v in sig.values() if len(v) == 1)
    out["signature_total_signatures"] = len(sig)

    with open(os.path.join(HERE, "output", "lines_verification.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps({k: out[k] for k in ("total_lines", "gauss_binom", "sanity",
                                           "signature_unique_count",
                                           "signature_total_signatures")}, indent=1))
    for name in ("w1", "w2"):
        w = out["witnesses"][name]
        print(name, w["class"]["cycle_type"], "lines", w["lines"], "pred", w["predicted_fix"],
              "match", w["match"])
    print("sig (3,3,3):", [x["trace"] for x in out["signature_classes"].get("3,3,3", [])])
    print("sig (0,0,3):", out["signature_classes"].get("0,0,3", []))


if __name__ == "__main__":
    main()

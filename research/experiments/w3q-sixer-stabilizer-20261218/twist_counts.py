"""Twist counts: F_q-isomorphism classes ("forms") per Frobenius class for q=2..64 (K3020).

For q in {2,4,8,16,32,64}, the F_q-isomorphism classes (exactly known counts:
36, 25, 30, 22, 35, 21) are grouped by their Frobenius class (the W(E6)-class
of the twisted Frobenius = the "C_k" label).  The number of F_q-forms in a
Frobenius class is the number of twist classes of that kind.

Data sources:
  q=2 : f2_isomorphism_classes.json  (orbit["class"])
  q=4 : f4_isomorphism_classes.json  (square_class_f4)
  q=8 : f8_isomorphism_classes.json  (class_f8)
  q=16: f16_isomorphism_classes_final.json + f16_base_change_geometry rows
  q=32: f32_isomorphism_classes.json + f32_base_change_geometry rows
  q=64: f64_base_change_geometry.json isomorphism_closure components
        (21 = exact count, two-point separated in K...)

Writes output/twist_counts.json.
"""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    out = {}
    # q=2
    f2 = load("f2_isomorphism_classes.json")
    out["2"] = Counter(o["class"] for o in f2["orbits"])
    # q=4
    f4 = load("f4_isomorphism_classes.json")
    out["4"] = Counter(c["square_class_f4"] for c in f4["f4_isomorphism_classes"])
    # q=8
    f8 = load("f8_isomorphism_classes.json")
    out["8"] = Counter(c["class_f8"] for c in f8["f8_isomorphism_classes"])
    # q=16
    d16 = load("f16_base_change_geometry.json")
    t16 = {r["rep"]: r["class_f16"] for r in d16["rows"]}
    f16 = load("f16_isomorphism_classes_final.json")
    out["16"] = Counter(t16[c[0]] for c in f16["isomorphism_classes"])
    # q=32
    d32 = load("f32_base_change_geometry.json")
    t32 = {r["rep"]: r["class_f32"] for r in d32["rows"]}
    f32 = load("f32_isomorphism_classes.json")

    def mem0(c):
        if isinstance(c, dict):
            return c["members"][0] if "members" in c else c.get("rep")
        return c[0]

    out["32"] = Counter(t32[mem0(c)] for c in f32["isomorphism_classes"])
    # q=64
    d64 = load("f64_base_change_geometry.json")
    t64 = {r["rep"]: r["class_f64"] for r in d64["rows"]}
    comps = d64["isomorphism_closure"]["components"]
    out["64"] = Counter(t64[c[0]] for c in comps)

    expected = {"2": 36, "4": 25, "8": 30, "16": 22, "32": 35, "64": 21}
    tables = {}
    distributions = {}
    for q in ("2", "4", "8", "16", "32", "64"):
        cnt = out[q]
        tables[q] = {k: cnt[k] for k in sorted(cnt, key=lambda x: int(x[1:]))}
        distributions[q] = {str(k): v for k, v in
                            sorted(Counter(cnt.values()).items())}
    checks = {
        "sums_equal_exact_iso_counts": all(sum(out[q].values()) == expected[q]
                                           for q in expected),
        "q2_distribution": distributions["2"] == {"1": 7, "2": 8, "3": 1,
                                                  "4": 1, "6": 1},
        "q4_distribution": distributions["4"] == {"1": 2, "2": 4, "3": 2,
                                                  "4": 1, "5": 1},
        "q8_distribution": distributions["8"] == {"1": 1, "2": 8, "3": 1,
                                                  "4": 1, "6": 1},
        "q16_distribution": distributions["16"] == {"2": 3, "3": 1, "4": 2,
                                                    "5": 1},
        "q32_distribution": distributions["32"] == {"1": 6, "2": 8, "3": 1,
                                                    "4": 1, "6": 1},
        "q64_distribution": distributions["64"] == {"2": 1, "3": 2, "4": 2,
                                                    "5": 1},
        "q64_has_6_frobenius_classes": len(tables["64"]) == 6,
    }
    d = {
        "forms_per_frobenius_class": tables,
        "distribution": distributions,
        "n_iso_classes_expected": expected,
        "n_frobenius_classes": {q: len(tables[q]) for q in tables},
        "checks": checks,
    }
    with open(os.path.join(OUT, "twist_counts.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(d, fh, indent=1, sort_keys=True)
        fh.write("\n")

    for q in ("2", "4", "8", "16", "32", "64"):
        print("q=%s n_iso=%d n_frob=%d dist=%s" % (
            q, sum(out[q].values()), len(tables[q]), distributions[q]))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()

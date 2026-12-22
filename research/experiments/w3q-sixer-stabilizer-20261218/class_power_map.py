"""Power maps on the 25 Frobenius classes and base-change (K2948, section).

For g in W(E6) the Frobenius of the n-th base change (F_q -> F_{q^n}) is g^n.
Hence base change acts on the 25 classes by the n-th power maps
    [g] -> [g^n].
This script computes the power map table for n = 1..6 (from traces:
t_k(g^n) = t_{nk}(g), with t_k = tr(g^k | NS)), the sets A_q of classes that
occur over F_q (from field_spectrum.json: P_C(q) > 0), and the base-change
images A_q --(n)--> A_{q^n}.

Observations (K2948):
  * A_2 has 18 classes.  Its squares are only 10 classes
        C1, C2, C4, C6, C8, C9, C11, C12, C14, C15;
    so 15 of the 25 classes over F_4 are NOT base changes from F_2.
  * C2 over F_4 IS a base change: its square roots are C5 (absent at q=2),
    C18 and C19 (both present at q=2).  C18 is the witness used in K2949.
  * C3 over F_4 is NOT a base change from F_2: its only square root in W(E6)
    is C4, which does not occur over F_2 (P_C4(2)=0).  Consistent with the
    independent verification in verify_minimal_witnesses.json.
  * 12 classes over F_8 are cubes of F_2 classes, and C3 is among them
    (C3 occurs first over F_4, but it does occur as a cube from F_2).

The representatives are found from the full 51840-element enumeration: for each
element we record (t1,t2,t3,t4) (census.class_table()'s key) and keep the first
representative of each of the 25 classes.  The power map is then computed from
the trace sequence t_1..t_24 of the representative.  The labels C1..C25 follow
output/field_spectrum.json / das_table1_muse.txt.

Writes output/class_power_map.json.
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import e6  # noqa: E402

OUT = os.path.join(HERE, "output")


def trace_oracle():
    oracle = e6.TraceOracle()
    return oracle, oracle.denom


def class_reps():
    """First representative per class key (t1,t2,t3,t4); all 25 keys."""
    group = e6.enumerate_group(e6.generators())
    oracle, den = trace_oracle()
    ident = e6.identity(27)
    reps = {}
    for p in group:
        cur = ident
        ts = []
        for _ in range(4):
            cur = e6.compose(cur, p)
            t = oracle.trace_num(cur)
            assert t % den == 0
            ts.append(t // den)
        key = tuple(ts)
        if key not in reps:
            reps[key] = p
    return reps


def main():
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    table = census.class_table()  # ts -> descriptor

    # label <-> ts
    info = {}
    for row in fs["per_class"]:
        # find the ts key with the same (size, trace, 27-line cycle type)
        ct = tuple(sorted(row["cycle_type_27"], reverse=True))
        hits = [ts for ts, cl in table.items()
                if cl["size"] == row["size"] and cl["trace"] == row["trace"]
                and tuple(sorted(cl["cycle_type"], reverse=True)) == ct]
        assert len(hits) == 1, row["short_label"]
        info[row["short_label"]] = {"ts": hits[0], "size": row["size"],
                                     "trace": row["trace"], "abcd": row["abcd"]}
    labels = sorted(info, key=lambda s: int(s[1:]))
    assert len(labels) == 25

    reps = class_reps()
    assert set(reps) == {info[l]["ts"] for l in labels}, (len(reps), len(info))

    oracle, den = trace_oracle()

    def tr(p):
        t = oracle.trace_num(p)
        assert t % den == 0
        return t // den

    def run(p, n):
        r = e6.identity(27)
        for _ in range(n):
            r = e6.compose(r, p)
        return r

    ts_of = {info[l]["ts"]: l for l in labels}
    power = {str(n): {} for n in range(1, 7)}
    for l in labels:
        p = reps[info[l]["ts"]]
        seq = [tr(run(p, k)) for k in range(1, 25)]
        for n in range(1, 7):
            img = tuple(seq[n * k - 1] for k in range(1, 5))
            assert img in ts_of, (l, n, img)
            power[str(n)][l] = ts_of[img]

    def p_value(l, q):
        a, b, c, d = info[l]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d

    A = {str(q): [l for l in labels if p_value(l, q) > 0]
         for q in (2, 3, 4, 5, 7, 8, 9)}
    base_change = {}
    for q in (2, 3, 4):
        for n in (2, 3):
            qq = str(q ** n)
            if qq not in A:
                continue
            img = sorted({power[str(n)][l] for l in A[str(q)]}, key=lambda s: int(s[1:]))
            missing = sorted(set(A[qq]) - set(img), key=lambda s: int(s[1:]))
            base_change["%d->%d" % (q, q ** n)] = {
                "n": n,
                "image": img,
                "image_size": len(img),
                "A_q_size": len(A[str(q)]),
                "A_qn_size": len(A[qq]),
                "not_base_change_from_A%d" % q: missing,
                "image_is_subset_of_A_qn": not (set(img) - set(A[qq])),
            }

    # square roots / cube roots of each class among the 25 classes
    roots = {}
    for l in labels:
        roots[l] = {
            "square_roots": sorted([x for x in labels if power["2"][x] == l],
                                    key=lambda s: int(s[1:])),
            "cube_roots": sorted([x for x in labels if power["3"][x] == l],
                                  key=lambda s: int(s[1:])),
        }

    out = {
        "classes": {l: {**info[l], "ts": list(info[l]["ts"])} for l in labels},
        "power": power,
        "roots": roots,
        "A": A,
        "base_change": base_change,
        "observations": [
            "A_2 squares: %s (10 classes); 15 of the 25 F_4 classes are not F_2 base changes"
            % ", ".join(base_change["2->4"]["image"]),
            "C3 has a unique square root in W(E6): C4, and C4 does not occur over F_2 "
            "(P_C4(2)=0); so C3/F_4 is not a base change from F_2",
            "C2 has square roots C5, C18, C19; C18 and C19 occur over F_2, so C2/F_4 "
            "is a base change (witness: C18, K2949)",
            "C3 occurs over F_8 as the cube of an F_2 class: A_2 cubes include C3",
        ],
    }
    with open(os.path.join(OUT, "class_power_map.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("A sizes:", {q: len(v) for q, v in A.items()})
    for key, b in base_change.items():
        print(key, "image", b["image_size"], "not base change:",
              b["not_base_change_from_A" + key.split("->")[0]][:30])
    print("square roots of C3:", roots["C3"]["square_roots"])
    print("square roots of C2:", roots["C2"]["square_roots"])
    return out


if __name__ == "__main__":
    main()

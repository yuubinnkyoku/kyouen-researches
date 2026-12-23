"""Direct F_9-rational line counts for the four F_3 witnesses (K3071).

Enumerate all 7462 lines of PG(3,9) (820 points), test each line for containment via
the 10 F_9-points (degree 3 restriction vanishing at 10 points); compare with
pi_27(C^2)=sum_{m|2} m c_m from the class cycle type.  Also cross-check the stored
f9_lines value (7 for the C5 witness).
Writes output/f9_lines_oddq.json.
"""
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for _p in (HERE, R130):
    if _p in sys.path:
        sys.path.remove(_p)
    sys.path.insert(0, _p)

import census  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def parse_ct(s):
    out = []
    for part in s.split():
        if "^" in part:
            m, c = part.split("^")
            out += [int(m)] * int(c)
        else:
            out.append(int(part))
    return tuple(sorted(out, reverse=True))


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = [e["short_label"] for e in fs["per_class"]]
    key = {(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"])): c
           for c in labels}
    F = census.field(9)
    pts = sorted(census.pg3_points(F))
    assert len(pts) == 820
    t0 = time.time()
    # elements of F9 as field ints
    elems = list(range(9))

    def norm(v):
        for x in v:
            if x:
                inv = F.inv(x)
                return tuple(F.mul(y, inv) for y in v)
        raise ValueError("zero")

    lines = set()
    for a, b in itertools.combinations(pts, 2):
            line = frozenset(
                [norm(tuple(F.add(a[i], F.mul(t, b[i])) for i in range(4)))
                 for t in elems] + [b])
            assert len(line) == 10
            lines.add(line)
    lines = sorted(lines, key=lambda L: sorted(L))
    assert len(lines) == 7462, len(lines)
    print("enumerated", len(lines), "lines of PG(3,9) in %.1fs" % (time.time() - t0),
          flush=True)

    def eval_form(cs, pt):
        # precompute powers
        pows = []
        for i in range(4):
            pows.append([F.one])
            for e in range(1, 4):
                pows[-1].append(F.mul(pows[-1][-1], pt[i]))
        s = 0
        for mono, c in zip(census.MONO, cs):
            if c:
                term = F.mul(F.one, c % 3)
                for i, e in enumerate(mono):
                    if e:
                        term = F.mul(term, pows[i][e])
                s = F.add(s, term)
        return s

    witnesses = ["f3_witness.json", "f3_witness_3_3.json",
                 "f3_witness_4_2.json", "f3_witness_6_4_3.json"]
    rows = []
    for fn in witnesses:
        d = load(fn)
        info = d["class"]
        lab = key[(info["order"], info["trace"], parse_ct(info["cycle_type"]))]
        cs = d["coefficients"]
        t1 = time.time()
        n9 = 0
        for L in lines:
            if all(eval_form(cs, p) == 0 for p in L):
                n9 += 1
        cyc = tuple(pc[lab]["cycle_type_27"])
        pred = sum(m for m in cyc if 2 % m == 0)
        print("%s class %s: F9 lines direct=%d pred=%d (%.1fs)" % (
            fn, lab, n9, pred, time.time() - t1), flush=True)
        rows.append({
            "witness": fn, "class": lab,
            "lines_F9_direct": n9,
            "lines_F9_pred_from_cycle": pred,
            "stored_f9_lines": d.get("f9_lines"),
            "match": n9 == pred,
        })
    checks = {"all_F9_line_counts_match": all(r["match"] for r in rows)}
    out = {"title": "Direct F9-rational line counts for F3 witnesses",
           "witnesses": rows, "checks": checks}
    with open(os.path.join(OUT, "f9_lines_oddq.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("checks:", checks)
    assert all(checks.values())
    return out


if __name__ == "__main__":
    main()

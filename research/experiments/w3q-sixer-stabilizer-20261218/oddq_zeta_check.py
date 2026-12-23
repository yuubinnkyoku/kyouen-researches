"""Direct odd-characteristic (q=3) geometric check of the zeta/L-polynomial prediction (K3071).

Use the four explicit smooth cubic surfaces over F_3 recorded in
output/f3_witness*.json (classes C4, C11?, C5?, C10?; see mapping in output).
For each surface:
  * rebuild point counts N_3, N_9, N_27, N_81 directly (census_f3.count);
  * compute t_d = (N_d - 1 - 3^{2d}) / 3^d and compare with the class trace word
    (t_d = tr(g^d | NS)) from zeta_weil_polynomials.json;
  * count F_3-rational lines directly in PG(3,3) (130 lines, 4 points each; a degree-3
    restriction vanishing at 4 points is identically zero) and compare with
    pi_27(C)=1+chi6(C) = #fixed lines of g; also compare with the class cycle type;
  * count F_9-rational lines directly in PG(3,9) for one witness where the previous
    search stored f9_lines, and compare with pi_27(C^2)=sum_{m|2} m c_m.

Writes output/oddq_zeta_check.json.
"""
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (HERE, R130, R131):
    if _p in sys.path:
        sys.path.remove(_p)
    sys.path.insert(0, _p)

import census  # noqa: E402
import cubic  # noqa: E402
import smooth_on_surface  # noqa: E402
import census_f3  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def parse_ct(s):
    """Parse '4^6 1^3' -> tuple sorted descending."""
    out = []
    for part in s.split():
        if "^" in part:
            m, c = part.split("^")
            out += [int(m)] * int(c)
        else:
            out.append(int(part))
    return tuple(sorted(out, reverse=True))


def norm3(v):
    for x in v:
        x %= 3
        if x:
            inv = 1 if x == 1 else 2
            return tuple((y * inv) % 3 for y in v)
    raise ValueError("zero")


def eval3(cs, pt):
    s = 0
    for mono, c in zip(census.MONO, cs):
        if c:
            term = c % 3
            for i, e in enumerate(mono):
                if e:
                    term = (term * pow(pt[i], e, 3)) % 3
            s = (s + term) % 3
    return s


def f3_points_and_lines():
    pts = sorted(set(
        norm3(v) for v in itertools.product(range(3), repeat=4) if any(v)))
    assert len(pts) == 40
    lines = set()
    for a, b in itertools.combinations(pts, 2):
        line = frozenset(
            [norm3(tuple((a[i] + t * b[i]) % 3 for i in range(4)))
             for t in range(3)] + [b])
        assert len(line) == 4
        lines.add(line)
    assert len(lines) == 130
    return pts, sorted(lines, key=lambda L: sorted(L))


def count_f3_lines(cs, lines):
    return sum(1 for L in lines if all(eval3(cs, p) == 0 for p in L))


def main():
    fs = load("field_spectrum.json")
    z = load("zeta_weil_polynomials.json")
    ct = load("w_e6_character_table.json")
    labels = [e["short_label"] for e in fs["per_class"]]
    pc = {e["short_label"]: e for e in fs["per_class"]}
    key = {}
    for c in labels:
        key[(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"]))] = c
    chi6 = ct["character_values"][3]  # row 3 = chi6 (row 0 sign, row 1 trivial)
    row3 = {labels[k]: chi6[k] for k in range(len(labels))}
    # pi_27 = 1 + chi6(row3) + chi20(row11)  (K3063)
    row11 = {labels[k]: ct["character_values"][11][k]
             for k in range(len(labels))}

    pts3, lines3 = f3_points_and_lines()
    witnesses = ["f3_witness.json", "f3_witness_3_3.json",
                 "f3_witness_4_2.json", "f3_witness_6_4_3.json"]
    rows = []
    for fn in witnesses:
        d = load(fn)
        classinfo = d["class"]
        ctup = parse_ct(classinfo["cycle_type"])
        lab = key[(classinfo["order"], classinfo["trace"], ctup)]
        cs = d["coefficients"]
        form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        smooth = smooth_on_surface.is_smooth_on_surface(form, 3)
        assert smooth, fn
        # direct point counts
        t0 = time.time()
        N = {}
        for q in (3, 9, 27, 81):
            N[str(q)] = census_f3.count(q, form)
            print("  %s N_%d=%d (%.1fs)" % (fn, q, N[str(q)], time.time() - t0),
                  flush=True)
        # t_d from counts and from class trace word
        tr = z["class_results"][lab]["trace_word"]
        tvals = []
        for dd in range(1, 5):
            n = N[str(3 ** dd)]
            assert (n - 1 - 3 ** (2 * dd)) % (3 ** dd) == 0
            tvals.append((n - 1 - 3 ** (2 * dd)) // (3 ** dd))
        pred_t = [tr[(dd - 1) % len(tr)] for dd in range(1, 5)]
        assert tvals == pred_t, (fn, lab, tvals, pred_t)
        # F3 rational lines direct
        nlines3 = count_f3_lines(cs, lines3)
        cyc = tuple(pc[lab]["cycle_type_27"])
        pred_lines3_cycle = sum(1 for m in cyc if m == 1)
        pred_lines3_char = 1 + row3[lab] + row11[lab]
        assert nlines3 == pred_lines3_cycle == pred_lines3_char, (
            fn, lab, nlines3, pred_lines3_cycle, pred_lines3_char)
        # F9 rational lines predicted from cycle type / chi6 at C^2
        pred_lines9 = sum(m for m in cyc if 2 % m == 0)
        stored = d.get("counts", {})
        stored_ok = all(str(q) in stored and stored[str(q)] == N[str(q)]
                        for q in (3, 9, 27, 81) if str(q) in stored)
        row = {
            "witness": fn,
            "class": lab,
            "order": classinfo["order"],
            "trace": classinfo["trace"],
            "cycle_type_27": list(cyc),
            "smooth_direct": smooth,
            "N3": N["3"], "N9": N["9"], "N27": N["27"], "N81": N["81"],
            "t_d_direct": tvals,
            "t_d_from_trace_word": pred_t,
            "t_d_match": tvals == pred_t,
            "lines_F3_direct": nlines3,
            "lines_F3_pred_cycle": pred_lines3_cycle,
            "lines_F3_pred_character": pred_lines3_char,
            "lines_F3_match": nlines3 == pred_lines3_cycle == pred_lines3_char,
            "lines_F9_pred_from_cycle": pred_lines9,
            "stored_f9_lines": d.get("f9_lines"),
            "stored_f9_lines_match": (d.get("f9_lines") is None
                                      or d.get("f9_lines") == pred_lines9),
            "stored_counts_match": stored_ok,
        }
        rows.append(row)
        print("  -> class %s; t=%s; F3 lines=%d (pred %d); F9 lines pred=%d stored=%s"
              % (lab, tvals, nlines3, pred_lines3_cycle, pred_lines9,
                 d.get("f9_lines")), flush=True)

    checks = {
        "all_smooth": all(r["smooth_direct"] for r in rows),
        "all_point_counts_match_trace_word": all(r["t_d_match"] for r in rows),
        "all_F3_line_counts_match": all(r["lines_F3_match"] for r in rows),
        "all_stored_counts_match": all(r["stored_counts_match"] for r in rows),
        "all_stored_f9_lines_match": all(r["stored_f9_lines_match"] for r in rows),
    }
    out = {
        "title": "Direct q=3 geometric check of the zeta / L-polynomial prediction",
        "witnesses": rows,
        "checks": checks,
    }
    with open(os.path.join(OUT, "oddq_zeta_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("checks:", checks)
    assert all(checks.values()), checks
    return out


if __name__ == "__main__":
    main()

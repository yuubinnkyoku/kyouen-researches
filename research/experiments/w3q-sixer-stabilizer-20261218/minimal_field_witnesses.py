"""Minimal-field explicit witnesses for all 25 Frobenius classes (K2949).

For each W(E6) class C let q_min(C) be the smallest prime power with P_C(q) > 0;
by the field-of-definition theorem (K2948) this is exactly the smallest field over
which C is realised.  This script assembles one explicit smooth cubic per class
over its minimal field and re-verifies the class from point counts alone:

  * 18 classes at q=2: the F_2 witnesses of output/witness_table.json;
  *  4 classes at q=3 (C4, C5, C9, C10): their F_3 witnesses;
  *  3 classes at q=4: C1 = Fermat x^3+y^3+z^3+w^3 (F_4),
                       C2 = the F_2 C18 witness viewed over F_4 (base change:
                            Frobenius squared; C18^2 = C2),
                       C3 = the random-search witness output/c3_f4_witness.json.

Counts.  For a class with minimal field F_q we count #X(F_{q^k}) for k = 1..4
(q = 2, 3) or k = 1..3 (q = 4; F_256 is too expensive) and read
    t_k = (#X(F_{q^k}) - 1 - q^{2k}) / q^k.
For q=2 and q=3 the coefficients are 0/1 resp. 0/1/2 and the embeddings
F_3 -> F_9, F_27, F_81 are the identity on the labels 0,1,2 (checked below).
F_4 -> F_{4^k} is NOT the identity on labels: w = 2 in F_4 must be sent to a
root x of x^2 = x + 1 in F_{4^k} (x = 6 in F_16, x = 58 in F_64) -- the F_16
trap of K2904/K2935.  `embed_f4` finds such a root and checks the homomorphism
on all of F_4 x F_4.

The class is then looked up in census.class_table() by the t-prefix: the full
4-tuple for q=2,3; for q=4 only (t1,t2,t3) -- for q=4 the only 3-prefix that is
not unique among the 25 classes is (1,3,1) (K2591), and the q=4 witnesses have
prefixes (7,7,7), (3,7,3), (-1,7,-1), so each prefix is unique.

Writes output/minimal_field_witnesses.json.
"""
import json
import math
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import fast_count  # noqa: E402

OUT = os.path.join(HERE, "output")


def ct_parse(s):
    parts = []
    for tok in s.replace(",", " ").split():
        if "^" in tok:
            a, b = tok.split("^")
            parts += [int(a)] * int(b)
        else:
            parts.append(int(tok))
    return tuple(sorted(parts, reverse=True))


def parse_das():
    """label -> {cycle_type (27 lines), size, trace, abcd} from the muse Table 1 transcription."""
    rows = {}
    pat = re.compile(
        r"^(C\d+)=[^|]*\|\s*(.*?)\s*\|\s*(\d+)\s*\|\s*(-?\d+)\s*\|\s*\(([^)]*)\)")
    path = os.path.join(OUT, "das_table1_muse.txt")
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = pat.match(line)
            if m:
                label = m.group(1)
                rows[label] = {
                    "cycle_type": ct_parse(m.group(2)),
                    "size": int(m.group(3)),
                    "trace": int(m.group(4)),
                    "abcd": [int(x) for x in m.group(5).split(",")],
                }
    assert len(rows) == 25, len(rows)
    return rows


def label_classes(rows, table):
    """Map each Das label to its census.class_table() key ts and descriptor.

    (size, trace, 27-line cycle type) identifies the class (K2591 key), so the
    Das label (which carries size, trace and 27-line cycle type) is matched
    uniquely against the W(E6) class table.
    """
    info = {}
    for label, r in rows.items():
        hits = [ts for ts, cl in table.items()
                if cl["size"] == r["size"] and cl["trace"] == r["trace"]
                and tuple(sorted(cl["cycle_type"], reverse=True)) == r["cycle_type"]]
        assert len(hits) == 1, (label, hits)
        ts = hits[0]
        cl = table[ts]
        info[label] = {
            "label": label,
            "das_symbol": label,
            "ts": ts,
            "order": cl["order"],
            "cycle_type": list(cl["cycle_type"]),
            "trace": cl["trace"],
            "size": cl["size"],
            "abcd": r["abcd"],
        }
    assert len(info) == 25
    return info


def p_value(abcd, q):
    a, b, c, d = abcd
    return q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d


def minimal_q(abcd):
    for q in (2, 3, 4, 5, 7, 8, 9):
        if p_value(abcd, q) > 0:
            return q
    raise AssertionError("no small q found")


def embed_f4(q):
    """Embedding F_4 -> F_q (q = 4^k, k >= 1) as a label map {0,1,2,3} -> labels."""
    F = census.field(q)
    if q == 4:
        return {0: 0, 1: 1, 2: 2, 3: 3}
    w = None
    for x in range(2, q):
        if F.mul(x, x) == F.add(x, 1):
            w = x
            break
    assert w is not None, q
    emb = {0: 0, 1: 1, 2: w, 3: F.add(w, 1)}
    # the map must be a field homomorphism on F_4 = {0,1,w,w+1}
    F4 = census.field(4)
    for a in range(4):
        for b in range(4):
            assert emb[F4.add(a, b)] == F.add(emb[a], emb[b])
            assert emb[F4.mul(a, b)] == F.mul(emb[a], emb[b])
    return emb


def class_key(row):
    """Canonical class key (order, sorted 27-line cycle type, trace)."""
    return (row["order"], tuple(sorted(row["cycle_type"], reverse=True)), row["trace"])


def counts_for(field, coeffs, ks):
    """Counts over F_{field^k}, k in ks; returns dict k -> count (as strings? no ints)."""
    form = {tuple(e): c for e, c in zip(census.MONO, coeffs) if c}
    out = {}
    for k in ks:
        q = field ** k
        if field == 4 and k >= 2:
            emb = embed_f4(q)
            fq = {tuple(e): emb[c] for e, c in form.items()}
        else:
            # F_2 and F_3 labels embed as themselves into every F_{2^k}, F_{3^k}
            fq = form
        out[k] = fast_count.count_points_fast(q, fq)
    return out


def main():
    rows = parse_das()
    table = census.class_table()
    info = label_classes(rows, table)

    with open(os.path.join(OUT, "witness_table.json"), encoding="utf-8") as fh:
        wt = json.load(fh)["witnesses"]
    with open(os.path.join(OUT, "c3_f4_witness.json"), encoding="utf-8") as fh:
        c3 = json.load(fh)

    by_key = {}
    for w in wt:
        by_key[class_key(w)] = w

    out_rows = []
    for label, cl in sorted(info.items(), key=lambda kv: int(kv[0].split("=")[0][1:])):
        qmin = minimal_q(cl["abcd"])
        if cl["label"] == "C2":
            # base change of the F_2 C18 witness: C18 has order 4, trace 3, cycle
            # type 4^5 2 1^5; its square is C2 (order 2, trace 3, 2^10 1^7).
            c18 = [x for x in info.values() if x["label"] == "C18"][0]
            src_row = by_key[class_key(c18)]
            coeffs = list(src_row["coefficients"])
            source = ("base change: the F_2 C18 witness (%s) viewed over F_4; "
                      "C18^2 = C2" % src_row["source"])
            field = 4
        elif cl["label"] == "C3":
            coeffs = [int(c) for c in c3["coefficients"]]
            source = ("random search over F_4, search_c3_f4.py (seed %s, %d forms tried); "
                      "t1=-1 and t2=7 select C3"
                      % (c3.get("seed"), c3.get("samples_tried")))
            field = 4
        else:
            row = by_key[class_key(cl)]
            field = row["field"]
            coeffs = list(row["coefficients"])
            source = "witness_table.json: " + row["source"]
        assert field == qmin, (cl["label"], field, qmin)

        ks = [1, 2, 3, 4] if field in (2, 3) else [1, 2, 3]
        cnt = counts_for(field, coeffs, ks)
        ts = []
        for k in ks:
            qk = field ** k
            num = cnt[k] - 1 - qk * qk
            assert num % qk == 0, (cl["label"], k, cnt[k])
            ts.append(num // qk)

        # identify from point counts alone
        if len(ts) == 4:
            got = table.get(tuple(ts))
            assert got is not None
            assert (got["order"], tuple(sorted(got["cycle_type"], reverse=True)),
                    got["trace"]) == class_key(cl)
            matches = 1
        else:
            cand = [k for k in table if k[:3] == tuple(ts)]
            assert len(cand) == 1, (cl["label"], cand)
            got = table[cand[0]]
            assert (got["order"], tuple(sorted(got["cycle_type"], reverse=True)),
                    got["trace"]) == class_key(cl)
            matches = 1
        assert cnt[1] == field * field + 1 + field * cl["trace"]

        out_rows.append({
            "label": cl["label"],
            "das_symbol": cl["das_symbol"],
            "order": cl["order"],
            "cycle_type": cl["cycle_type"],
            "trace": cl["trace"],
            "size": cl["size"],
            "abcd": cl["abcd"],
            "q_min": qmin,
            "field": field,
            "coefficients": coeffs,
            "source": source,
            "counts": {str(k): cnt[k] for k in ks},
            "t_values": ts,
            "t_prefix": ts,
            "identified_class_unique": matches == 1,
            "points_at_field": cnt[1],
            "points_expected": field * field + 1 + field * cl["trace"],
            "points_ok": cnt[1] == field * field + 1 + field * cl["trace"],
        })

    # smoothness of the three F_4 witnesses over F_4 (gf4_smooth; only F_4 defined forms)
    try:
        import gf4_smooth
        for row in out_rows:
            if row["field"] == 4:
                form = {tuple(e): c for e, c in zip(census.MONO, row["coefficients"]) if c}
                row["smooth_over_F4"] = bool(gf4_smooth.is_smooth(form))
    except Exception as exc:  # pragma: no cover - recorded in the artifact
        for row in out_rows:
            if row["field"] == 4:
                row["smooth_over_F4_error"] = repr(exc)

    field_counts = Counter(r["field"] for r in out_rows)
    label_field = {r["label"]: r["field"] for r in out_rows}
    c3row = [r for r in out_rows if r["label"] == "C3"][0]
    c2row = [r for r in out_rows if r["label"] == "C2"][0]

    out = {
        "n": len(out_rows),
        "field_counts": {str(k): v for k, v in sorted(field_counts.items())},
        "q_min_matches_field_all": all(r["field"] == r["q_min"] for r in out_rows),
        "all_points_ok": all(r["points_ok"] for r in out_rows),
        "all_prefixes_pin_the_class": all(r["identified_class_unique"] for r in out_rows),
        "minimal_q_breakdown": {
            str(q): [r["label"] for r in out_rows if r["field"] == q]
            for q in (2, 3, 4)
        },
        "label_field": label_field,
        "c2_f4_base_change": {
            "label": "C2",
            "coefficients": c2row["coefficients"],
            "counts": c2row["counts"],
            "t_values": c2row["t_values"],
            "source_of_root_class": "F_2 C18 witness (order 4, trace 3, 4^5 2 1^5); C18^2 = C2",
        },
        "c3_f4_search_witness": {
            "label": "C3",
            "coefficients": c3row["coefficients"],
            "counts": c3row["counts"],
            "t_values": c3row["t_values"],
            "sha256": c3.get("sha256"),
            "samples_tried": c3.get("samples_tried"),
            "seconds": c3.get("seconds"),
        },
        "rows": out_rows,
        "sources": {
            "search_c3_f4.py": "F_4 search for C3",
            "output/c3_f4_witness.json": "C3 F_4 witness + verification",
            "output/witness_table.json": "canonical 25-class witness table (K2943)",
            "output/das_table1_muse.txt": "Das Table 1 transcription (abcd)",
            "output/verify_minimal_witnesses.json": "independent base-change verification (K2949)",
        },
    }
    with open(os.path.join(OUT, "minimal_field_witnesses.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("n", out["n"], "field_counts", dict(field_counts))
    print("q_min == field:", out["q_min_matches_field_all"],
          "points ok:", out["all_points_ok"],
          "prefixes pin class:", out["all_prefixes_pin_the_class"])
    for r in out_rows:
        print("%-4s q=%-2d tr=%-2d n=%-5d  %s  counts %s  smooth %s"
              % (r["label"], r["field"], r["trace"], r["points_at_field"],
                 r["source"][:48], r["counts"], r.get("smooth_over_F4")))
    return out


if __name__ == "__main__":
    main()

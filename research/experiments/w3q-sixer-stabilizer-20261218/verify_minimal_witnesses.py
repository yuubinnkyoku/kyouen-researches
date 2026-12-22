#!/usr/bin/env python3
"""Independent verification of two base-change / zero-probability claims.

Part A.  Take the F_2 witness for class C18 = (order 4, trace 3, size 1620,
         27-line cycle type 4^5,2,1^5) from output/witness_table.json, view the
         SAME integer coefficients over F_4, and verify by point counts that its
         F_4 Frobenius class is C2 = (order 2, trace 3, size 270, cycle type
         2^10,1^7).  Counts are computed over F_4, F_16 and F_64 (and F_2, F_8
         to identify the original class by counts as well).

         Embedding warning: labels of F_4 are 0,1,2,3; the F_4 subfield of
         F_16 is {0,1,6,7} (2 -> 6, 3 -> 7), not {0,1,2,3}.  For F_64 an element
         w with w^2 = w + 1 (equivalently w^3 = 1, w != 1) was found and checked
         (labels: 2 -> 58, 3 -> 59).  The F_2 witness happens to have only 0/1
         coefficients, so both embeddings fix its coefficients pointwise; the
         embeddings were still constructed and verified as field homomorphisms,
         and the naive identity map 0,1,2,3 -> 0,1,2,3 is shown to be wrong.

         Every point count is computed twice: with fast_count.count_points_fast
         (the Horner chart counter requested by the task) and with an independent
         brute-force enumerator written here.

Part B.  From output/das_exact_prediction.json["class_prediction"] compute
         P_C(q) = q^4 + a q^3 + b q^2 + c q + d for q in (2,3,4,5,7), check
         that the zero set at q=2 equals the 7 classes missing over F_2 in
         output/class_ledger.json, that P_C(4) > 0 for all 25 classes, derive
         the minimal q at which each class occurs, and verify
         P_C1(q) = (q-2)(q-3)(q-5)^2 for C1=(1^6).

Reads (only):
  output/witness_table.json
  output/das_exact_prediction.json
  output/class_ledger.json
  output/das_table1_muse.txt   (label <-> 27-line cycle type, to tie the two
                                label conventions together)
Writes (only):
  output/verify_minimal_witnesses.json
"""
import ast
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _path in (R130, R131, HERE):
    if _path in sys.path:
        sys.path.remove(_path)
    sys.path.insert(0, _path)

import census  # noqa: E402
import fast_count  # noqa: E402
import census_f4  # noqa: E402

OUT = os.path.join(HERE, "output")
Q_VALUES = (2, 3, 4, 5, 7)
TOTAL = 51840
EXPECTED_COUNTS = {4: 29, 16: 369, 64: 4289}
EXPECTED_T = {1: 3, 2: 7, 3: 3}
C18_CYCLE_TYPE = (4, 4, 4, 4, 4, 2, 1, 1, 1, 1, 1)
C2_CYCLE_TYPE = (2,) * 10 + (1,) * 7

_discrepancies = []
_check_log = []


def check(name, cond, detail=None):
    """Record a check; keep going so the JSON report is complete."""
    ok = bool(cond)
    _check_log.append({"name": name, "passed": ok})
    if not ok:
        _discrepancies.append({"check": name, "detail": detail})
    return ok


def load_json(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# --------------------------------------------------------------------------
# finite-field helpers
# --------------------------------------------------------------------------

def is_homomorphism(src, dst, mapping):
    """True iff mapping: F_src -> F_dst is an injective field homomorphism."""
    if set(mapping) != set(range(src.q)):
        return False
    if len(set(mapping.values())) != src.q:
        return False
    if any(not (0 <= mapping[a] < dst.q) for a in mapping):
        return False
    for a in range(src.q):
        for b in range(src.q):
            if mapping[src.add(a, b)] != dst.add(mapping[a], mapping[b]):
                return False
            if mapping[src.mul(a, b)] != dst.mul(mapping[a], mapping[b]):
                return False
    return True


def compose(m1, m2):
    return {a: m2[b] for a, b in m1.items()}


def tables(q):
    """Precomputed add/mul/power tables for the brute-force counters."""
    F = census.field(q)
    mul = F._mul_table
    if mul is None:
        mul = [[F.mul(a, b) for b in range(q)] for a in range(q)]
    add = [[F.add(a, b) for b in range(q)] for a in range(q)]
    powr = [[1] * 4 for _ in range(q)]
    for v in range(q):
        powr[v][1] = v
        powr[v][2] = mul[v][v]
        powr[v][3] = mul[v][powr[v][2]]
    return mul, add, powr


def count_full_vectors(q, coeffs):
    """Independent counter 1: all nonzero vectors of F_q^4, divided by q-1.

    Deliberately uses no projective normalisation and no Horner form: every
    monomial is evaluated directly.  Used for q <= 16.
    """
    mul, add, powr = tables(q)
    terms = [(e, c) for e, c in coeffs.items() if c]
    total = 0
    for x0 in range(q):
        p0 = powr[x0]
        for x1 in range(q):
            p1 = powr[x1]
            for x2 in range(q):
                p2 = powr[x2]
                for x3 in range(q):
                    if x0 == 0 and x1 == 0 and x2 == 0 and x3 == 0:
                        continue
                    p3 = powr[x3]
                    acc = 0
                    for (a, b, c, d), coef in terms:
                        t = coef
                        if a:
                            t = mul[t][p0[a]]
                        if b:
                            t = mul[t][p1[b]]
                        if c:
                            t = mul[t][p2[c]]
                        if d:
                            t = mul[t][p3[d]]
                        acc = add[acc][t]
                    if acc == 0:
                        total += 1
    if total % (q - 1) != 0:
        raise AssertionError("projective count is not divisible by q-1")
    return total // (q - 1)


def count_charts(q, coeffs):
    """Independent counter 2: projective charts with first nonzero coord = 1.

    Same normalisation as fast_count but a separate, direct (non-Horner)
    evaluation loop.  Used for q=64, where full-vector enumeration is too slow.
    """
    mul, add, powr = tables(q)
    terms = [(e, c) for e, c in coeffs.items() if c]
    total = 0
    # chart 1: (1, y, z, w)
    for y in range(q):
        py = powr[y]
        for z in range(q):
            pz = powr[z]
            for w in range(q):
                pw = powr[w]
                acc = 0
                for (a, b, c, d), coef in terms:
                    t = coef
                    if b:
                        t = mul[t][py[b]]
                    if c:
                        t = mul[t][pz[c]]
                    if d:
                        t = mul[t][pw[d]]
                    acc = add[acc][t]
                if acc == 0:
                    total += 1
    # chart 2: (0, 1, z, w)
    t1 = [(e, c) for e, c in terms if e[0] == 0]
    for z in range(q):
        pz = powr[z]
        for w in range(q):
            pw = powr[w]
            acc = 0
            for (a, b, c, d), coef in t1:
                t = coef
                if c:
                    t = mul[t][pz[c]]
                if d:
                    t = mul[t][pw[d]]
                acc = add[acc][t]
            if acc == 0:
                total += 1
    # chart 3: (0, 0, 1, w)
    t2 = [(e, c) for e, c in terms if e[0] == 0 and e[1] == 0]
    for w in range(q):
        pw = powr[w]
        acc = 0
        for (a, b, c, d), coef in t2:
            t = coef
            if d:
                t = mul[t][pw[d]]
            acc = add[acc][t]
        if acc == 0:
            total += 1
    # chart 4: (0, 0, 0, 1)
    acc = 0
    for (a, b, c, d), coef in terms:
        if a == 0 and b == 0 and c == 0:
            acc = add[acc][coef]
    if acc == 0:
        total += 1
    return total


def t_of(q, n):
    num = n - 1 - q * q
    if num % q != 0:
        raise AssertionError("#X(F_%d)=%d is not 1+q^2+q*t" % (q, n))
    return num // q


# --------------------------------------------------------------------------
# label <-> class bookkeeping (Das labels use virtual Frame types; census
# cycle types are the permutation cycle types on the 27 lines)
# --------------------------------------------------------------------------

def label_key(label):
    """Sort labels C1, C2, ..., C25 numerically."""
    return int(label.split("=")[0][1:])


def parse_cycle_type(text):
    parts = []
    for tok in text.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if "^" in tok:
            base, exp = tok.split("^")
            parts.extend([int(base)] * int(exp))
        else:
            parts.append(int(tok))
    return tuple(sorted(parts, reverse=True))


def load_das_raw():
    """The 25-row Das table: label -> 27-line cycle type, #C, trace, abcd."""
    rows = {}
    path = os.path.join(OUT, "das_table1_muse.txt")
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s.startswith("C") or "|" not in s:
                continue
            parts = [p.strip() for p in s.split("|")]
            if len(parts) < 5:
                continue
            try:
                abcd = tuple(int(x) for x in parts[4].strip(" ()").split(","))
                if len(abcd) != 4:
                    continue
                rows[parts[0]] = {"cycle_type": parse_cycle_type(parts[1]),
                                  "size": int(parts[2]), "trace": int(parts[3]),
                                  "abcd": abcd}
            except (ValueError, IndexError):
                continue
    return rows


def lcm_list(values):
    out = 1
    for v in values:
        out = out * v // __import__("math").gcd(out, v)
    return out


def build_label_map(class_table):
    """label -> {sig, key, order, cycle_type, size, trace, ...}."""
    raw = load_das_raw()
    sig_info = {}
    for key, desc in class_table.items():
        sig = (desc["order"], tuple(desc["cycle_type"]), desc["trace"])
        if sig in sig_info:
            raise AssertionError("duplicate class signature %r" % (sig,))
        sig_info[sig] = (key, desc)

    out = {}
    for label, row in raw.items():
        ct = row["cycle_type"]
        hits = [(sig, key, desc) for sig, (key, desc) in sig_info.items()
                if sig[1] == ct and sig[2] == row["trace"]]
        if len(hits) != 1:
            raise AssertionError("label %s matched %d classes" % (label, len(hits)))
        sig, key, desc = hits[0]
        if desc["size"] != row["size"]:
            raise AssertionError("size mismatch for %s: %d vs %d"
                                 % (label, desc["size"], row["size"]))
        if lcm_list(ct) != sig[0]:
            raise AssertionError("order is not lcm(cycle type) for %s" % label)
        out[label] = {"label": label, "sig": sig, "key": key,
                      "order": sig[0], "cycle_type": list(sig[1]),
                      "trace": sig[2], "size": row["size"],
                      "abcd": list(row["abcd"])}
    return out


def build_sig_to_label(label_info):
    out = {}
    for label, info in label_info.items():
        if info["sig"] in out:
            raise AssertionError("two labels for signature %r" % (info["sig"],))
        out[info["sig"]] = label
    return out


def ledger_entry_key(entry):
    """Normalise class_ledger.json entries to (order, cycle_type, trace).

    missing_over_f2 rows are dicts with class = [[order, cycle_type], trace];
    realised_over_f2 rows are bare [order, cycle_type, trace] triples.
    """
    if isinstance(entry, dict):
        cl = entry["class"]
        if len(cl) == 2 and isinstance(cl[1], int):
            return (cl[0][0], tuple(cl[0][1]), cl[1])
        raise AssertionError("unexpected ledger class shape: %r" % (cl,))
    if isinstance(entry, (list, tuple)) and len(entry) == 3:
        return (entry[0], tuple(entry[1]), entry[2])
    raise AssertionError("unexpected ledger entry: %r" % (entry,))


# --------------------------------------------------------------------------
# Part A
# --------------------------------------------------------------------------

def do_part_a(class_table):
    witness_doc = load_json("witness_table.json")
    rows = witness_doc["witnesses"]
    check("witness_table has 25 rows", len(rows) == 25, len(rows))

    # Find the F_2 witness for C18 by field/order/trace/cycle type.  There are
    # two F_2 order-4 trace-3 classes (C18 and C4); the cycle type selects C18.
    field2_order4_trace3 = [
        {"index": i, "cycle_type": r["cycle_type"], "source": r["source"]}
        for i, r in enumerate(rows)
        if r["field"] == 2 and r["order"] == 4 and r["trace"] == 3
    ]
    hits = [(i, r) for i, r in enumerate(rows)
            if r["field"] == 2 and r["order"] == 4 and r["trace"] == 3
            and tuple(r["cycle_type"]) == C18_CYCLE_TYPE]
    if len(hits) != 1:
        raise AssertionError("expected exactly one F_2 C18 row, got %d" % len(hits))
    idx, row = hits[0]
    coeffs = list(row["coefficients"])
    check("C18 witness coefficients are F_2-valued", set(coeffs) <= {0, 1},
          sorted(set(coeffs)))
    check("C18 witness row has 20 coefficients", len(coeffs) == len(census.MONO))
    check("C18 witness row points_F=11 matches trace 3 over F_2",
          row["points_F"] == 4 + 1 + 2 * 3 and row["points_expected"] == 11,
          {"points_F": row["points_F"], "points_expected": row["points_expected"]})
    nonzero_terms = [[list(e), c] for e, c in zip(census.MONO, coeffs) if c]

    # ---- finite-field embeddings -----------------------------------------
    F2 = census.field(2)
    F4 = census.field(4)
    F8 = census.field(8)
    F16 = census.field(16)
    F64 = census.field(64)

    f2_to_f4 = {0: 0, 1: 1}
    f4_to_f16 = census_f4._f4_into_f16()             # {0:0,1:1,2:6,3:7}
    w64 = min(x for x in range(1, 64)
              if F64.mul(x, x) == F64.add(x, 1))
    f4_to_f64 = {0: 0, 1: 1, 2: w64, 3: F64.add(w64, 1)}
    f2_to_f8 = {0: 0, 1: 1}
    f2_to_f16 = compose(f2_to_f4, f4_to_f16)
    f2_to_f64 = compose(f2_to_f4, f4_to_f64)

    emb_checks = {
        "f4_to_f16": {str(k): v for k, v in f4_to_f16.items()},
        "f4_to_f64": {str(k): v for k, v in f4_to_f64.items()},
        "f4_to_f16_is_field_homomorphism": is_homomorphism(F4, F16, f4_to_f16),
        "f4_to_f64_is_field_homomorphism": is_homomorphism(F4, F64, f4_to_f64),
        "f2_to_f4_is_field_homomorphism": is_homomorphism(F2, F4, f2_to_f4),
        "f2_to_f8_is_field_homomorphism": is_homomorphism(F2, F8, f2_to_f8),
        "f2_to_f16_is_field_homomorphism": is_homomorphism(F2, F16, f2_to_f16),
        "f2_to_f64_is_field_homomorphism": is_homomorphism(F2, F64, f2_to_f64),
        "f16_image_of_2": f4_to_f16[2],
        "f16_image_of_3": f4_to_f16[3],
        "f16_w_squared": F16.mul(f4_to_f16[2], f4_to_f16[2]),
        "f16_w_plus_1": F16.add(f4_to_f16[2], 1),
        "f64_w": w64,
        "f64_w_squared": F64.mul(w64, w64),
        "f64_w_plus_1": F64.add(w64, 1),
        "f64_w_cubed": F64.pow(w64, 3),
        "f64_w_fourth": F64.pow(w64, 4),
        "f64_alternate_root": F64.add(w64, 1),
        "naive_identity_map_on_f4_is_not_a_homomorphism_into_f16":
            not is_homomorphism(F4, F16, {0: 0, 1: 1, 2: 2, 3: 3}),
        "naive_identity_map_on_f4_is_not_a_homomorphism_into_f64":
            not is_homomorphism(F4, F64, {0: 0, 1: 1, 2: 2, 3: 3}),
        "witness_coefficients_are_binary_so_embedding_is_pointwise_identity":
            set(coeffs) <= {0, 1},
        "note": ("The witness coefficients are only 0/1, so the F4->F16 remap "
                 "(0,1,2,3)->(0,1,6,7) and the F4->F64 remap (0,1,2,3)->(0,1,58,59) "
                 "fix them pointwise; both maps were verified to be injective field "
                 "homomorphisms. The naive identity map 0,1,2,3->0,1,2,3 is not a "
                 "field homomorphism into F16 or F64."),
    }
    for name, ok in emb_checks.items():
        if name.endswith("is_field_homomorphism") or "homomorphism" in name:
            check("embedding check: " + name, ok)
    check("F16 w^2 = w+1", F16.mul(f4_to_f16[2], f4_to_f16[2]) == F16.add(f4_to_f16[2], 1))
    check("F64 w^2 = w+1", F64.mul(w64, w64) == F64.add(w64, 1))
    check("F64 w^3 = 1 and w^4 = w", F64.pow(w64, 3) == 1 and F64.pow(w64, 4) == w64)

    # Composed F_2 -> F_q coefficient embeddings (0->0, 1->1 for all q here).
    embeds = {2: {0: 0, 1: 1}, 4: f2_to_f4, 8: f2_to_f8,
              16: f2_to_f16, 64: f2_to_f64}
    forms = {}
    for q, emb in embeds.items():
        forms[q] = {tuple(e): emb[c] for e, c in zip(census.MONO, coeffs) if c}
    # For this binary witness the embedded form is literally the integer-label
    # form {exp: 1}; guard that statement explicitly.
    binary_form = {tuple(e): c for e, c in zip(census.MONO, coeffs) if c}
    emb_checks["coeff_embedding_equals_integer_labels_for_every_q"] = all(
        forms[q] == binary_form for q in (2, 4, 8, 16, 64))
    check("embedded coefficients equal integer labels (witness is binary)",
          emb_checks["coeff_embedding_equals_integer_labels_for_every_q"])

    # ---- point counts: fast Horner + independent brute force -------------
    count_qs = (2, 4, 8, 16, 64)
    counts = {}
    details = {}
    for q in count_qs:
        n_fast = fast_count.count_points_fast(q, forms[q])
        if q <= 16:
            n_ind = count_full_vectors(q, forms[q])
            method = "full F_q^4 vector enumeration / (q-1)"
        else:
            n_ind = count_charts(q, forms[q])
            method = "normalised projective charts, direct monomial evaluation"
        check("fast vs independent count at q=%d" % q, n_fast == n_ind,
              {"fast": n_fast, "independent": n_ind})
        counts[str(q)] = n_fast
        details[str(q)] = {"points": n_fast, "t": t_of(q, n_fast),
                           "fast_count": n_fast, "independent_count": n_ind,
                           "independent_method": method}

    # Original F_2 class: t=(3,3,3,7) over F_2,F_4,F_8,F_16, key (3,3,3,7).
    orig_seq = tuple(t_of(q, counts[str(q)]) for q in (2, 4, 8, 16))
    orig_hits = [(k, v) for k, v in class_table.items() if k == orig_seq]
    check("original F_2 count sequence is a class_table key", len(orig_hits) == 1,
          {"sequence": list(orig_seq), "matches": len(orig_hits)})
    orig_desc = orig_hits[0][1] if orig_hits else None
    orig_expected = {"order": 4, "trace": 3, "size": 1620,
                     "cycle_type": list(C18_CYCLE_TYPE)}
    orig_matches = orig_desc is not None and all(
        orig_desc[k] == v for k, v in orig_expected.items())
    check("original F_2 counts identify C18", orig_matches,
          {"descriptor": orig_desc, "expected": orig_expected})

    # F_4 view: t=(t1,t2,t3) from #X(F4),#X(F16),#X(F64).
    view_seq = tuple(t_of(q, counts[str(q)]) for q in (4, 16, 64))
    view_t = {"t1": view_seq[0], "t2": view_seq[1], "t3": view_seq[2]}
    check("F_4 view counts match expected 29/369/4289",
          all(counts[str(q)] == EXPECTED_COUNTS[q] for q in (4, 16, 64)),
          {str(q): counts[str(q)] for q in (4, 16, 64)})
    check("F_4 view t = (3,7,3)", view_seq == (3, 7, 3), list(view_seq))

    prefix2 = [(k, v) for k, v in class_table.items() if k[:2] == view_seq[:2]]
    prefix3 = [(k, v) for k, v in class_table.items() if k[:3] == view_seq]
    check("(t1,t2)=(3,7) determines a unique class among the 25",
          len(prefix2) == 1, {"n": len(prefix2),
                              "keys": [list(k) for k, _ in prefix2]})
    check("(t1,t2,t3)=(3,7,3) determines a unique class among the 25",
          len(prefix3) == 1, {"n": len(prefix3),
                              "keys": [list(k) for k, _ in prefix3]})
    if len(prefix2) == 1 and len(prefix3) == 1 and prefix2[0][0] == prefix3[0][0]:
        view_key, view_desc = prefix3[0]
    else:
        view_key = view_desc = None
    expected_c2 = {"order": 2, "trace": 3, "size": 270,
                   "cycle_type": list(C2_CYCLE_TYPE)}
    matches_c2 = (view_desc is not None
                  and all(view_desc[k] == v for k, v in expected_c2.items()))
    check("unique F_4 class is C2", matches_c2,
          {"descriptor": view_desc, "expected": expected_c2})
    check("F_4 view table key extends (3,7,3) to (3,7,3,7)",
          view_key == (3, 7, 3, 7), list(view_key) if view_key else None)

    # Predicted t4 and #X(F256); deliberately NOT counted.
    predicted_t4 = view_key[3] if view_key is not None else None
    predicted_points_256 = 256 * 256 + 1 + 256 * predicted_t4 if predicted_t4 is not None else None
    check("predicted #X(F256) = 67329", predicted_points_256 == 67329,
          predicted_points_256)

    part_a = {
        "witness_selection": {
            "table_index": idx,
            "field": row["field"], "order": row["order"], "trace": row["trace"],
            "cycle_type": row["cycle_type"],
            "size": orig_desc["size"] if orig_desc is not None else None,
            "source": row["source"], "points_F": row["points_F"],
            "points_expected": row["points_expected"],
            "all_field2_order4_trace3_rows": field2_order4_trace3,
            "coefficients": coeffs,
            "nonzero_terms": nonzero_terms,
        },
        "embeddings": emb_checks,
        "counts": counts,
        "count_details": details,
        "t_sequence_over_F2": list(orig_seq),
        "original_F2_class_check": {
            "table_key": list(orig_seq),
            "descriptor": orig_desc,
            "expected_C18": orig_expected,
            "matches_expected_C18": orig_matches,
            "label": "C18=(1^2,4)",
            "witness_table_cycle_type": row["cycle_type"],
        },
        "t_sequence_over_F4": view_t,
        "class_check": {
            "t1_t2": list(view_seq[:2]),
            "t1_t2_t3": list(view_seq),
            "n_classes_with_prefix_t1_t2": len(prefix2),
            "n_classes_with_prefix_t1_t2_t3": len(prefix3),
            "matching_keys_t1_t2": [list(k) for k, _ in prefix2],
            "matching_keys_t1_t2_t3": [list(k) for k, _ in prefix3],
            "class_table_key": list(view_key) if view_key is not None else None,
            "descriptor": view_desc,
            "expected_C2": expected_c2,
            "matches_expected_C2": matches_c2,
            "label": "C2=(1^2,2^2)",
            "predicted_t4": predicted_t4,
            "predicted_points_F256_not_counted": predicted_points_256,
        },
        "conclusion": (
            "The same integer coefficient vector, viewed over F_4, has "
            "#X(F4)=29, #X(F16)=369, #X(F64)=4289, i.e. t=(3,7,3). The unique "
            "class_table entry with (t1,t2)=(3,7) is (3,7,3,7): order 2, trace 3, "
            "size 270, cycle type 2^10,1^7, i.e. C2. This confirms the base-change "
            "claim C18 -> C2."
            if matches_c2 and view_key == (3, 7, 3, 7) else
            "MISMATCH: see data above."
        ),
        "discrepancies": [],
    }
    return part_a


# --------------------------------------------------------------------------
# Part B
# --------------------------------------------------------------------------

def poly_value(abcd, q):
    a, b, c, d = abcd
    return q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d


def poly_mul_low_to_high(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def do_part_b(class_table, label_info, sig_to_label):
    das = load_json("das_exact_prediction.json")
    ledger = load_json("class_ledger.json")
    cp = das["class_prediction"]
    check("class_prediction has 25 entries", len(cp) == 25, len(cp))
    check("label sets agree", set(cp) == set(label_info),
          {"json_only": sorted(set(cp) - set(label_info)),
           "raw_only": sorted(set(label_info) - set(cp))})

    # Verify the JSON's abcd/size/trace are the ones behind label_info.
    for label, rec in cp.items():
        if label not in label_info:
            continue
        info = label_info[label]
        check("abcd agrees with raw Das row for " + label,
              list(rec["abcd"]) == info["abcd"], {"json": rec["abcd"], "raw": info["abcd"]})
        check("size agrees with class_table for " + label,
              rec["size"] == info["size"] == class_table[info["key"]]["size"])
        check("trace agrees with class_table for " + label,
              rec["trace"] == info["trace"])

    # ---- P_C(q) for every class and every q ------------------------------
    per_class = {}
    zero_labels = {str(q): [] for q in Q_VALUES}
    zero_keys = {str(q): [] for q in Q_VALUES}
    nonneg_ok = True
    ratio_ok = True
    for label in sorted(cp, key=label_key):
        rec = cp[label]
        info = label_info[label]
        abcd = tuple(rec["abcd"])
        vals = {str(q): poly_value(abcd, q) for q in Q_VALUES}
        zeros = [q for q in Q_VALUES if vals[str(q)] == 0]
        positives = [q for q in Q_VALUES if vals[str(q)] > 0]
        if any(v < 0 for v in vals.values()):
            nonneg_ok = False
        for q in Q_VALUES:
            expected_ratio = vals[str(q)] / q ** 4
            if abs(rec["ratio"][str(q)] - expected_ratio) > 0.0005 + 1e-12:
                ratio_ok = False
        per_class[label] = {
            "label": label,
            "abcd": list(abcd),
            "size": rec["size"],
            "trace": rec["trace"],
            "order": info["order"],
            "cycle_type_27": info["cycle_type"],
            "P": vals,
            "zeros": zeros,
            "positive_q": positives,
            "minimal_q": min(positives) if positives else None,
            "ratio_consistent": all(
                abs(rec["ratio"][str(q)] - vals[str(q)] / q ** 4)
                <= 0.0005 + 1e-12 for q in Q_VALUES),
        }
        for q in zeros:
            zero_labels[str(q)].append(label)
            zero_keys[str(q)].append(list(info["sig"]))

    check("P_C(q) >= 0 for all 25 classes and q in {2,3,4,5,7}", nonneg_ok)
    check("class_prediction ratio equals P_C(q)/q^4 (3 d.p.)", ratio_ok)

    # ---- P_C(4) > 0 for all 25 ------------------------------------------
    p4 = {label: per_class[label]["P"]["4"] for label in cp}
    p4_positive_all = all(v > 0 for v in p4.values())
    p4_min = min(p4.values())
    p4_min_labels = sorted([l for l, v in p4.items() if v == p4_min], key=label_key)
    check("P_C(4) > 0 for all 25", p4_positive_all,
          {"min": p4_min, "labels": p4_min_labels})

    # ---- q=2 zero set vs class_ledger missing_over_f2 --------------------
    ledger_missing_keys = [ledger_entry_key(m) for m in ledger["missing_over_f2"]]
    ledger_missing_set = set(ledger_missing_keys)
    ledger_realised_set = {ledger_entry_key(r) for r in ledger["realised_over_f2"]}
    universe = set(label_info[l]["sig"] for l in label_info)
    zero2_set = set(label_info[l]["sig"] for l in zero_labels["2"])

    check("ledger missing_over_f2 has 7 entries", len(ledger_missing_set) == 7,
          len(ledger_missing_set))
    check("ledger missing + realised partition the 25 classes",
          ledger_realised_set == universe - ledger_missing_set
          and len(ledger_missing_set & ledger_realised_set) == 0,
          {"missing": len(ledger_missing_set), "realised": len(ledger_realised_set),
           "universe": len(universe)})
    check("P_C(2)=0 zero set equals ledger missing_over_f2 exactly",
          zero2_set == ledger_missing_set,
          {"zero": sorted(str(s) for s in zero2_set),
           "missing": sorted(str(s) for s in ledger_missing_set)})
    check("all other 18 classes have P_C(2) > 0",
          {l for l in cp if per_class[l]["P"]["2"] > 0} ==
          {sig_to_label[s] for s in ledger_realised_set},
          {"n_positive": sum(1 for l in cp if per_class[l]["P"]["2"] > 0)})

    # Cross-check the JSON's own zero_q2_keys / zero_q2_matches flags.
    json_zero_keys = set(ast.literal_eval(s) for s in das["zero_q2_keys"])
    check("das zero_q2_keys equals computed q=2 zero keys",
          json_zero_keys == zero2_set,
          {"json_n": len(json_zero_keys), "computed_n": len(zero2_set)})
    check("das zero_q2_matches_ledger_missing flag is true",
          das["zero_q2_matches_ledger_missing"] is True)

    # Per-missing ledger row -> label mapping, with P_C(2).
    missing_mapping = []
    for entry in ledger["missing_over_f2"]:
        key = ledger_entry_key(entry)
        label = sig_to_label.get(key)
        if label is None:
            check("ledger missing entry maps to a label", False, str(key))
            continue
        missing_mapping.append({
            "order": key[0],
            "cycle_type": list(key[1]),
            "trace": key[2],
            "size": entry.get("size"),
            "s6_type": entry.get("s6_type"),
            "ledger_min_q": entry.get("min_q"),
            "label": label,
            "P_C(2)": per_class[label]["P"]["2"],
            "P_C(4)": per_class[label]["P"]["4"],
            "minimal_q": per_class[label]["minimal_q"],
        })
    missing_mapping.sort(key=lambda r: label_key(r["label"]))
    check("every ledger missing_over_f2 entry has P_C(2)=0",
          all(r["P_C(2)"] == 0 for r in missing_mapping)
          and len(missing_mapping) == 7)

    # Ledger's own min_q for the genuine S6 types should agree where present.
    ledger_minq_rows = [r for r in missing_mapping if r["ledger_min_q"] is not None]
    ledger_minq_ok = all(r["minimal_q"] == r["ledger_min_q"] for r in ledger_minq_rows)
    check("ledger min_q agrees with computed minimal q where ledger gives one",
          ledger_minq_ok,
          [{"label": r["label"], "ledger_min_q": r["ledger_min_q"],
            "computed": r["minimal_q"]} for r in ledger_minq_rows])

    # ---- das own zero_prob_classes consistency ---------------------------
    das_zero = das["zero_prob_classes"]
    das_zero_match = {}
    for q in Q_VALUES:
        got = set(zero_labels[str(q)])
        want = set(das_zero.get(str(q), []))
        das_zero_match[str(q)] = (got == want)
        check("zero set at q=%d matches das_exact_prediction.zero_prob_classes" % q,
              got == want, {"computed": sorted(got), "json": sorted(want)})

    # ---- minimal q table ---------------------------------------------------
    minimal_q_by_label = {label: per_class[label]["minimal_q"] for label in cp}
    breakdown = {}
    for q in Q_VALUES:
        labels = sorted([l for l, m in minimal_q_by_label.items() if m == q],
                        key=label_key)
        breakdown[str(q)] = {"count": len(labels), "labels": labels}
    expected_sets_3 = {"C4=(1^2,2^-2,4^2)", "C5=(2,4)", "C9=(3^2)",
                       "C10=(1^-2,2,6)"}
    expected_sets_4 = {"C1=(1^6)", "C2=(1^2,2^2)", "C3=(1^-2,2^4)"}
    breakdown_ok = (
        breakdown["2"]["count"] == 18
        and set(breakdown["3"]["labels"]) == expected_sets_3
        and set(breakdown["4"]["labels"]) == expected_sets_4
        and breakdown["5"]["count"] == 0
        and breakdown["7"]["count"] == 0
    )
    check("minimal-q breakdown is 18 at q=2; C4,C5,C9,C10 at q=3; C1,C2,C3 at q=4",
          breakdown_ok,
          {"2": breakdown["2"]["count"], "3": breakdown["3"]["labels"],
           "4": breakdown["4"]["labels"], "5": breakdown["5"]["count"],
           "7": breakdown["7"]["count"]})

    # ---- C1 identity ------------------------------------------------------
    c1_label = "C1=(1^6)"
    c1_abcd = tuple(cp[c1_label]["abcd"])
    check("C1 abcd = (-15,81,-185,150)", c1_abcd == (-15, 81, -185, 150), c1_abcd)
    # (q-2)(q-3)(q-5)^2, coefficients low degree first.
    factor_poly = poly_mul_low_to_high(
        poly_mul_low_to_high([-2, 1], [-3, 1]),
        poly_mul_low_to_high([-5, 1], [-5, 1]))
    check("(q-2)(q-3)(q-5)^2 is monic quartic", factor_poly[-1] == 1, factor_poly)
    # factor_poly is low-degree first: [150, -185, 81, -15, 1].
    expanded_abcd = tuple(reversed(factor_poly[:-1]))
    check("(q-2)(q-3)(q-5)^2 expands to C1 abcd",
          expanded_abcd == c1_abcd, {"expanded": expanded_abcd})
    check("C1 polynomial equals q^4 + abcd",
          factor_poly == [c1_abcd[3], c1_abcd[2], c1_abcd[1], c1_abcd[0], 1],
          factor_poly)
    c1_vals = {str(q): poly_value(c1_abcd, q) for q in Q_VALUES}
    c1_factor_vals = {str(q): (q - 2) * (q - 3) * (q - 5) ** 2 for q in Q_VALUES}
    check("P_C1(q) equals (q-2)(q-3)(q-5)^2 at q=2,3,4,5,7",
          c1_vals == c1_factor_vals, {"P": c1_vals, "factor": c1_factor_vals})
    check("P_C1(4)=2, P_C1(5)=0, P_C1(7)=80",
          c1_vals["4"] == 2 and c1_vals["5"] == 0 and c1_vals["7"] == 80,
          c1_vals)
    check("C1 minimal q is 4", minimal_q_by_label[c1_label] == 4,
          minimal_q_by_label[c1_label])

    # ---- sum identity sum_C |C| P_C(q) = 51840 q^4 -----------------------
    sum_checks = {}
    for q in Q_VALUES:
        s = sum(rec["size"] * poly_value(rec["abcd"], q) for rec in cp.values())
        sum_checks[str(q)] = (s == TOTAL * q ** 4)
    check("sum_C |C| P_C(q) = 51840 q^4 for q=2,3,4,5,7",
          all(sum_checks.values()), sum_checks)
    check("das sum_identity flags agree",
          all(das["sum_identity"].get(str(q)) == sum_checks[str(q)] for q in Q_VALUES))

    # Total class sizes.
    check("sum_C |C| = 51840", sum(rec["size"] for rec in cp.values()) == TOTAL)

    part_b = {
        "source": "output/das_exact_prediction.json class_prediction",
        "label_cycle_type_note": (
            "class_prediction labels are Das virtual Frame types, not 27-line "
            "cycle types. label -> 27-line cycle type / #C / trace / abcd was "
            "read from output/das_table1_muse.txt, matched uniquely to the 25 "
            "census.class_table() descriptors via (27-line cycle type, trace), "
            "and the class_prediction abcd/size/trace were re-checked against "
            "both class_table() and the raw table."),
        "q_values": list(Q_VALUES),
        "n_classes": len(cp),
        "class_polynomials": per_class,
        "zero_sets": {
            str(q): {
                "count": len(zero_labels[str(q)]),
                "labels": zero_labels[str(q)],
                "class_keys": zero_keys[str(q)],
            } for q in Q_VALUES
        },
        "zero_sets_match_das_zero_prob_classes": das_zero_match,
        "zero_q2_equals_ledger_missing_over_f2": zero2_set == ledger_missing_set,
        "zero_q2_equals_das_zero_q2_keys": json_zero_keys == zero2_set,
        "ledger_missing_mapping": missing_mapping,
        "ledger_min_q_consistency": {
            "rows_with_ledger_min_q": ledger_minq_rows,
            "all_match": ledger_minq_ok,
        },
        "P4_positive_all_25": p4_positive_all,
        "P4_min": {"value": p4_min, "labels": p4_min_labels},
        "all_P_nonnegative": nonneg_ok,
        "minimal_q_by_class": minimal_q_by_label,
        "minimal_q_breakdown": breakdown,
        "minimal_q_breakdown_matches_expected": breakdown_ok,
        "C1_factor_identity": {
            "label": c1_label,
            "abcd": list(c1_abcd),
            "factorization": "(q-2)(q-3)(q-5)^2",
            "expansion_abcd": list(expanded_abcd),
            "coefficients_match": expanded_abcd == c1_abcd,
            "P_values": c1_vals,
            "factor_values": c1_factor_vals,
            "values_match": c1_vals == c1_factor_vals,
            "expected_values": {"4": 2, "5": 0, "7": 80},
            "expected_values_match": (c1_vals["4"] == 2 and c1_vals["5"] == 0
                                      and c1_vals["7"] == 80),
            "zeros_among_q_values": [q for q in Q_VALUES if c1_vals[str(q)] == 0],
            "minimal_q": minimal_q_by_label[c1_label],
        },
        "sum_identity": sum_checks,
        "total_class_size": sum(rec["size"] for rec in cp.values()),
    }
    return part_b


def main():
    class_table = census.class_table()
    label_info = build_label_map(class_table)
    sig_to_label = build_sig_to_label(label_info)
    check("label map covers the 25 class_table entries",
          len(label_info) == 25
          and set(label_info[l]["key"] for l in label_info) == set(class_table))

    part_a = do_part_a(class_table)
    part_b = do_part_b(class_table, label_info, sig_to_label)

    out = {
        "task": "Independent verification: C18 -> C2 base change and zero-probability minimal fields",
        "part_A": part_a,
        "part_B": part_b,
        "summary": {
            "F2_C18_witness_viewed_over_F4": {
                "counts": part_a["counts"],
                "t_over_F4": part_a["t_sequence_over_F4"],
                "class": part_a["class_check"]["descriptor"],
                "is_C2": part_a["class_check"]["matches_expected_C2"],
            },
            "P_C_2_zero_labels": part_b["zero_sets"]["2"]["labels"],
            "P_C_2_zero_matches_ledger_missing":
                part_b["zero_q2_equals_ledger_missing_over_f2"],
            "P_C_4_positive_all_25": part_b["P4_positive_all_25"],
            "minimal_q_breakdown":
                {q: part_b["minimal_q_breakdown"][q]["labels"]
                 for q in ("2", "3", "4")},
            "C1_values": part_b["C1_factor_identity"]["P_values"],
            "all_checks_passed": len(_discrepancies) == 0,
        },
        "check_summary": {
            "total": len(_check_log),
            "passed": sum(1 for c in _check_log if c["passed"]),
            "failed": len(_discrepancies),
        },
        "discrepancies": _discrepancies,
        "all_checks_passed": len(_discrepancies) == 0,
    }

    out_path = os.path.join(OUT, "verify_minimal_witnesses.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # Console summary.
    print("Part A: F2 C18 witness row", part_a["witness_selection"]["table_index"],
          "(field 2, order 4, trace 3, ct", part_a["witness_selection"]["cycle_type"], ")")
    print("  counts:", part_a["counts"])
    print("  t over F4 view:", part_a["t_sequence_over_F4"])
    print("  F4 class:", part_a["class_check"]["descriptor"])
    print("Part B: zero labels per q:",
          {q: part_b["zero_sets"][q]["labels"] for q in ("2", "3", "4", "5", "7")})
    print("  P(4)>0 all:", part_b["P4_positive_all_25"],
          "min", part_b["P4_min"])
    print("  minimal q breakdown:", {q: part_b["minimal_q_breakdown"][q]["labels"]
                                     for q in ("2", "3", "4")})
    print("  C1 values:", part_b["C1_factor_identity"]["P_values"])
    print("wrote", out_path)

    if _discrepancies:
        print("DISCREPANCIES FOUND:")
        print(json.dumps(_discrepancies, indent=2))
        raise SystemExit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()

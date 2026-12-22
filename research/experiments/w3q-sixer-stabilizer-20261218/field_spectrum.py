#!/usr/bin/env python3
"""Field-of-definition spectrum of the 25 Frobenius classes of smooth cubic surfaces.

For a prime power q != 3 the exact finite-q formula (Das, arXiv:2002.11183,
Theorem 1.1 / Table 1; K2910, K2917) gives

    #{smooth cubic surfaces S/F_q : Frob_q ~ C} = |PGL_4(F_q)| * (|C|/51840) * P_C(q),
    Pr[C](q) = |C| * P_C(q) / (51840 * q^4),
    P_C(q) = q^4 + a_C q^3 + b_C q^2 + c_C q + d_C.

This script treats "C is defined over F_q" as: a smooth cubic surface over F_q
with Frobenius class C exists, i.e. P_C(q) > 0.

The q != 3 restriction often attached to this experiment is NOT a restriction of
the formula.  K2910 uses q = 3 throughout (sum identity, zero classes); K2911
explicitly concludes that the exact formula holds at q = 3; K2917 verifies the
arXiv Table 1 zero column for all 25 rows (including q = 3); and Das's Theorem 1.1
and Corollary 1.3 are stated over every finite field.  The "excluded:
characteristic 3" flag in model.json is only the setting of the W(E6) / 27-line /
sixer dictionary, not of Das's class-count formula.  We therefore include q = 3.

What is computed:
  * integer factorisation over Q of every monic quartic P_C (rational roots,
    then a quadratic split, or an irreducible quadratic/cubic residual);
  * zeros among the prime powers 2..32 and the minimal prime power q where
    P_C(q) > 0;
  * positivity P_C(q) > 0 for all integers q >= 7: explicit check 7 <= q <= 100
    and a coefficient-envelope bound for q >= 100;
  * per-q present/missing class counts, q=4 exact probabilities and rarest classes;
  * cross-checks against the q=2 class census and the q=3 (t1,t2)-bucket census.

Inputs (all pre-existing files in output/, plus census.class_table()):
  output/das_exact_prediction.json  -- class_prediction: label -> abcd/size/trace
  output/model.json                 -- 25 classes: order/cycle_type/trace/size/in_s6
  output/das_table1_muse.txt        -- label -> 27-line cycle type (needed to attach
                                      the C-numbered labels to W(E6) class descriptors;
                                      two (trace,size) pairs are ambiguous otherwise)
  output/census_f2.json             -- q=2 class census distribution
  output/census_f3.json             -- q=3 (t1,t2)-bucket census
  output/arxiv_table1_comparison.json -- independent arXiv Table 1 coefficient/zero
                                      cross-check
  census.class_table()              -- (t1,t2,t3,t4) -> class descriptor

Output:
  output/field_spectrum.json

Run from this directory:
  uv run --locked python field_spectrum.py
"""
from __future__ import annotations

import ast
import json
import math
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(HERE, "output")
if HERE not in sys.path:
    sys.path.insert(0, HERE)

TOTAL = 51840
# The prime-power list stipulated for the small-q scan (prime powers >= 2 up to 32).
PRIME_POWERS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32]
# q values for which the prompt asks for present-class counts.
COUNT_QS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25]
Q4_DEN = TOTAL * 4 ** 4


def load_json(name):
    path = os.path.join(OUTPUT, name)
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def P_of(abcd, q):
    """P_C(q) for abcd = (a,b,c,d), P_C(q) = q^4 + a q^3 + b q^2 + c q + d."""
    a, b, c, d = abcd
    return q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d


# ---------------------------------------------------------------------------
# Exact integer factorisation of monic quartics
# ---------------------------------------------------------------------------

def _divisors(n):
    n = abs(int(n))
    if n == 0:
        return []
    out = set()
    i = 1
    while i * i <= n:
        if n % i == 0:
            out.add(i)
            out.add(n // i)
        i += 1
    return sorted(out)


def _synthetic_divide(coeffs, root):
    """Divide descending coefficient list by (q - root); None if not exact."""
    if len(coeffs) < 2:
        return None
    quot = [coeffs[0]]
    for c in coeffs[1:-1]:
        quot.append(c + quot[-1] * root)
    if coeffs[-1] + quot[-1] * root != 0:
        return None
    return quot


def _poly_mul_desc(p, q):
    """Multiply two descending coefficient lists."""
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def _factor_sort_key(f):
    f = tuple(f)
    if len(f) == 2:
        # linear factor q - root: order by root ascending, so (q-2) precedes (q-3)
        return (0, -f[1], ())
    return (1, 0, f)


def poly_text(coeffs):
    """Human-readable polynomial, e.g. [1, -10, 25] -> 'q^2 - 10q + 25'."""
    coeffs = list(coeffs)
    deg = len(coeffs) - 1
    terms = []
    for i, c in enumerate(coeffs):
        e = deg - i
        if c == 0:
            continue
        sign = "+" if c > 0 else "-"
        a = abs(c)
        if e == 0:
            body = str(a)
        elif e == 1:
            body = "q" if a == 1 else "%dq" % a
        else:
            body = "q^%d" % e if a == 1 else "%dq^%d" % (a, e)
        terms.append((sign, body))
    if not terms:
        return "0"
    first_sign, first_body = terms[0]
    out = ("" if first_sign == "+" else "-") + first_body
    for sign, body in terms[1:]:
        out += " %s %s" % (sign, body)
    return out


def factorisation_text(factors):
    """Product-of-factors text with powers grouped, e.g. (q - 2)(q - 3)(q - 5)^2."""
    counts = Counter(tuple(f) for f in factors)
    pieces = []
    for f in sorted(counts, key=_factor_sort_key):
        mult = counts[f]
        base = "q" if f == (1, 0) else "(%s)" % poly_text(f)
        pieces.append(base + ("^%d" % mult if mult > 1 else ""))
    return "".join(pieces)


def factor_monic_integer(coeffs):
    """Factor a monic integer polynomial into irreducible factors over Q.

    We extract all integer roots by the rational-root theorem (repeated
    synthetic division), then handle the residual:
      * degree 2: split if its discriminant is a perfect square, else irreducible;
      * degree 3: no rational root (the extraction found none) => irreducible;
      * degree 4 with no rational root is not needed for this table.
    Returns factors repeated according to multiplicity, in descending
    coefficient form, so that their product is exactly the input polynomial.
    """
    coeffs = [int(c) for c in coeffs]
    original = list(coeffs)
    assert original[0] == 1, "expected a monic polynomial"
    roots = []
    residual = list(coeffs)
    # Pull out the root 0 first (constant term 0).
    while len(residual) > 1 and residual[-1] == 0:
        roots.append(0)
        residual = residual[:-1]
    # Pull out all nonzero integer roots, one at a time.  Recomputing divisors
    # of the current constant term is cheap for these small quartics.
    while len(residual) > 1:
        found = False
        for d in _divisors(residual[-1]):
            for r in (d, -d):
                quot = _synthetic_divide(residual, r)
                if quot is not None:
                    roots.append(r)
                    residual = quot
                    found = True
                    break
            if found:
                break
        if not found:
            break

    irreducible_residual = None
    if len(residual) == 3:
        # monic quadratic q^2 + p q + r
        p, r = residual[1], residual[2]
        disc = p * p - 4 * r
        if disc >= 0:
            s = math.isqrt(disc)
            if s * s == disc:
                # For a monic integer quadratic with square discriminant the
                # roots are integers (s == p mod 2).
                roots.extend([(-p + s) // 2, (-p - s) // 2])
                residual = [1]
            else:
                irreducible_residual = {
                    "degree": 2, "coeffs": residual,
                    "reason": "discriminant %d is not a perfect square" % disc}
        else:
            irreducible_residual = {
                "degree": 2, "coeffs": residual,
                "reason": "discriminant %d < 0" % disc}
    elif len(residual) == 4:
        # A cubic with no rational root is irreducible over Q.
        irreducible_residual = {
            "degree": 3, "coeffs": residual,
            "reason": "no rational root (rational-root test exhausted divisors)"}
    elif len(residual) == 5:
        raise AssertionError(
            "unexpected residual quartic without an integer root: %r" % original)
    elif len(residual) == 2:
        # Should have been extracted above; guard anyway.
        r = -residual[1]
        roots.append(r)
        residual = [1]
    elif len(residual) != 1:
        raise AssertionError("unexpected residual: %r" % residual)

    factors = [[1, -r] for r in sorted(roots)]
    if irreducible_residual is not None:
        factors.append(list(irreducible_residual["coeffs"]))
    factors.sort(key=_factor_sort_key)

    # Verify the product equals P_C exactly.
    prod = [1]
    for f in factors:
        prod = _poly_mul_desc(prod, f)
    assert prod == original, (original, factors, prod)

    counts = Counter(tuple(f) for f in factors)
    distinct = []
    for f in sorted(counts, key=_factor_sort_key):
        distinct.append({"coeffs": list(f), "multiplicity": counts[f],
                         "text": poly_text(f)})
    return {
        "coeffs": original,
        "factors": [list(f) for f in factors],
        "distinct": distinct,
        "text": factorisation_text(factors),
        "integer_roots": sorted(roots),
        "irreducible_residual": irreducible_residual,
        "verified_product": True,
    }


# ---------------------------------------------------------------------------
# Label -> W(E6) class descriptor
# ---------------------------------------------------------------------------

def parse_cycle_type(text):
    parts = []
    for tok in text.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if "^" in tok:
            base, exp = tok.split("^", 1)
            parts.extend([int(base)] * int(exp))
        else:
            parts.append(int(tok))
    return tuple(sorted(parts, reverse=True))


def parse_das_muse_table(path):
    """label -> {cycle_type (27 lines), size, trace, abcd} from the muse table."""
    rows = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if "|" not in line:
                continue
            parts = [p.strip() for p in line.strip().split("|")]
            if len(parts) != 5:
                continue
            label = parts[0]
            if not label.startswith("C") or "=" not in label:
                continue
            try:
                size = int(parts[2])
                trace = int(parts[3])
                abcd = list(ast.literal_eval(parts[4]))
            except (ValueError, SyntaxError):
                continue
            if len(abcd) != 4:
                continue
            ct = parse_cycle_type(parts[1])
            if sum(ct) != 27:
                continue
            rows[label] = {"cycle_type": ct, "size": size, "trace": trace,
                           "abcd": abcd}
    return rows


def class_order(cycle_type):
    order = 1
    for p in cycle_type:
        order = order * p // math.gcd(order, p)
    return order


def short_label(label):
    return label.split("=", 1)[0]


def type_label(label):
    return label.split("=", 1)[1] if "=" in label else label


def main():
    class_prediction = load_json("das_exact_prediction.json")["class_prediction"]
    model = load_json("model.json")
    model_classes = model["classes"]
    arxiv_cmp = load_json("arxiv_table1_comparison.json")
    f2 = load_json("census_f2.json")
    f3 = load_json("census_f3.json")

    raw_path = os.path.join(OUTPUT, "das_table1_muse.txt")
    raw = parse_das_muse_table(raw_path)
    assert len(class_prediction) == 25 and len(raw) == 25, (len(class_prediction), len(raw))
    assert set(class_prediction) == set(raw)

    # Validate the label -> (27-line cycle type, size, trace, abcd) mapping.
    for label, info in class_prediction.items():
        r = raw[label]
        assert r["abcd"] == list(info["abcd"]), label
        assert r["size"] == info["size"] and r["trace"] == info["trace"], label

    # Descriptor -> label / prefix.  The 27-line cycle type is essential:
    # (trace,size) is ambiguous for C7/C21 and C10/C22.
    model_by_key = {}
    for c in model_classes:
        key = (c["order"], tuple(c["cycle_type"]), c["trace"])
        assert key not in model_by_key
        model_by_key[key] = c
    assert len(model_by_key) == 25

    key_by_label = {}
    rows_meta = {}
    for label, r in raw.items():
        order = class_order(r["cycle_type"])
        key = (order, r["cycle_type"], r["trace"])
        assert key in model_by_key, (label, key)
        mc = model_by_key[key]
        assert mc["size"] == r["size"]
        key_by_label[label] = key
        rows_meta[label] = {"order": order, "in_s6": mc.get("in_s6"),
                            "sixers_fixed": mc.get("sixers_fixed")}
    assert len(set(key_by_label.values())) == 25

    # census.class_table() gives the (t1,t2,t3,t4) prefix of each class.
    import census
    ctable = census.class_table()
    assert len(ctable) == 25
    prefix_by_key = {}
    for prefix, desc in ctable.items():
        key = (desc["order"], tuple(desc["cycle_type"]), desc["trace"])
        assert key in model_by_key, key
        assert model_by_key[key]["size"] == desc["size"], key
        assert key not in prefix_by_key, key
        prefix_by_key[key] = tuple(int(x) for x in prefix)
    assert set(prefix_by_key) == set(key_by_label.values())

    # ------------------------------------------------------------------
    # Per-class rows
    # ------------------------------------------------------------------
    def cnum(label):
        return int(short_label(label)[1:])

    rows = []
    for label in sorted(class_prediction, key=cnum):
        info = class_prediction[label]
        r = raw[label]
        abcd = list(info["abcd"])
        fac = factor_monic_integer([1] + abcd)
        zeros = [q for q in PRIME_POWERS if P_of(abcd, q) == 0]
        min_q = next(q for q in PRIME_POWERS if P_of(abcd, q) > 0)
        p4 = P_of(abcd, 4)
        prob4 = Fraction(info["size"] * p4, Q4_DEN)
        vals_7_100 = [P_of(abcd, q) for q in range(7, 101)]
        min_val = min(vals_7_100)
        min_at = 7 + vals_7_100.index(min_val)
        prefix = prefix_by_key[key_by_label[label]]
        rows.append({
            "label": label,
            "short_label": short_label(label),
            "type_label": type_label(label),
            "size": info["size"],
            "trace": info["trace"],
            "order": rows_meta[label]["order"],
            "cycle_type_27": list(r["cycle_type"]),
            "in_s6": rows_meta[label]["in_s6"],
            "sixers_fixed": rows_meta[label]["sixers_fixed"],
            "t_prefix": list(prefix),
            "t1": prefix[0],
            "t2": prefix[1],
            "abcd": abcd,
            "factorisation": fac["factors"],
            "factorisation_distinct": fac["distinct"],
            "factorisation_text": fac["text"],
            "integer_roots": fac["integer_roots"],
            "irreducible_residual": fac["irreducible_residual"],
            "factorisation_verified": fac["verified_product"],
            "zeros_small_q": zeros,
            "positive_integer_zeros": sorted({r_ for r_ in fac["integer_roots"] if r_ >= 2}),
            "min_q": min_q,
            "P_at_2": P_of(abcd, 2),
            "P_at_3": P_of(abcd, 3),
            "P_at_4": p4,
            "P_at_5": P_of(abcd, 5),
            "probability_at_q4": float(prob4),
            "probability_at_q4_exact": "%d/%d" % (prob4.numerator, prob4.denominator),
            "min_P_7_100": {"value": min_val, "q": min_at},
        })

    row_by_label = {row["label"]: row for row in rows}
    assert len(row_by_label) == 25
    # The prefix grouping must reproduce the 19 buckets.
    bucket_rows = defaultdict(list)
    for row in rows:
        bucket_rows[(row["t1"], row["t2"])].append(row)

    # ------------------------------------------------------------------
    # Positivity on integers q >= 7
    # ------------------------------------------------------------------
    failures = []
    min_global = None
    for row in rows:
        for q in range(7, 101):
            v = P_of(row["abcd"], q)
            if v <= 0:
                failures.append({"label": row["label"], "q": q, "P": v})
            if min_global is None or v < min_global["value"]:
                min_global = {"value": v, "q": q, "label": row["label"]}
    pos_failures = failures

    # Coefficient envelope: P_C(q) >= q^4 - A q^3 - B q^2 - C q - D, where
    # A,B,C,D are the largest absolute values of the four coefficients.
    envelopes = [max(abs(row["abcd"][i]) for row in rows) for i in range(4)]
    A, B, C, D = envelopes
    assert (A, B, C, D) == (15, 81, 185, 150), envelopes
    # For q >= 100:
    #   B q^2 + C q + D <= (B/100 + C/10000 + D/1000000) q^3
    # and 15 + B/100 + C/10000 + D/1000000 = 15828650/1000000 < 16.
    scaled_num = 15 * 1000000 + B * 10000 + C * 100 + D
    scaled_den = 1000000
    assert scaled_num == 15828650 and scaled_den == 1000000
    assert scaled_num < 16 * scaled_den
    lb_at_100 = 100 ** 4 - A * 100 ** 3 - B * 100 ** 2 - C * 100 - D
    assert lb_at_100 == 84171350 and lb_at_100 > 0
    # Sanity check the numeric lower bound over a range beyond the proof threshold.
    assert all(q ** 4 - A * q ** 3 - B * q ** 2 - C * q - D > 0
               for q in range(100, 1001))

    positivity = {
        "claim": "P_C(q) > 0 for every class C and every integer q >= 7",
        "explicit_check": {
            "q_lo": 7, "q_hi": 100, "n_pairs_checked": len(rows) * 94,
            "failures": pos_failures,
            "min_value": min_global,
        },
        "tail_bound": {
            "valid_for_integers_q_ge": 100,
            "coefficient_envelope_abs": {"a": A, "b": B, "c": C, "d": D},
            "lower_bound": "q^4 - 15 q^3 - 81 q^2 - 185 q - 150",
            "argument": (
                "For every class, |a|<=15, |b|<=81, |c|<=185, |d|<=150, so "
                "P_C(q) >= q^4 - 15q^3 - 81q^2 - 185q - 150. For q>=100, "
                "81q^2 + 185q + 150 <= (81/100 + 185/10000 + 150/1000000) q^3 "
                "= (828650/1000000) q^3, hence P_C(q) >= q^4 - "
                "(15 + 828650/1000000) q^3 > q^4 - 16q^3 = q^3(q-16) > 0."
            ),
            "exact_ratio": {"numerator": scaled_num, "denominator": scaled_den,
                            "less_than": 16},
            "lower_bound_at_q100": lb_at_100,
            "q_cubed_times_q_minus_16_at_q100": 100 ** 3 * (100 - 16),
            "numeric_sanity_100_to_1000": True,
            "verified": True,
        },
        "all_positive_for_q_ge_7": (len(pos_failures) == 0),
        "failures": pos_failures,
    }

    # ------------------------------------------------------------------
    # Per-q summary
    # ------------------------------------------------------------------
    per_q = []
    for q in PRIME_POWERS:
        present = [row for row in rows if P_of(row["abcd"], q) > 0]
        missing = [row for row in rows if P_of(row["abcd"], q) == 0]
        total_num = sum(row["size"] * P_of(row["abcd"], q) for row in rows)
        per_q.append({
            "q": q,
            "present_count": len(present),
            "missing_count": len(missing),
            "missing_labels": [row["label"] for row in missing],
            "missing_short_labels": [row["short_label"] for row in missing],
            "present_labels": [row["label"] for row in present],
            "sum_size_times_P": total_num,
            "sum_identity_holds": total_num == TOTAL * q ** 4,
            "requested_in_prompt_counts": q in COUNT_QS,
        })
    pq_by_q = {row["q"]: row for row in per_q}
    for q in PRIME_POWERS:
        assert pq_by_q[q]["sum_identity_holds"], q

    missing_counts_expected = {"2": 7, "3": 3, "4": 0, "5": 1}
    missing_counts = {str(q): pq_by_q[q]["missing_count"] for q in (2, 3, 4, 5)}
    small_q_missing = {str(q): pq_by_q[q]["missing_labels"] for q in (2, 3, 4, 5)}

    minq_hist = {}
    for row in rows:
        minq_hist[str(row["min_q"])] = minq_hist.get(str(row["min_q"]), 0) + 1
    minq_hist = {k: minq_hist[k] for k in sorted(minq_hist, key=int)}
    minq_groups = {k: [row["label"] for row in rows if str(row["min_q"]) == k]
                   for k in minq_hist}
    expect_minq = {"2": 18, "3": 4, "4": 3}
    assert minq_hist == expect_minq, minq_hist

    # ------------------------------------------------------------------
    # q = 4 probabilities and rarest classes
    # ------------------------------------------------------------------
    prob_rows = []
    for row in rows:
        prob = Fraction(row["size"] * row["P_at_4"], Q4_DEN)
        prob_rows.append({
            "label": row["label"],
            "short_label": row["short_label"],
            "size": row["size"],
            "P_at_4": row["P_at_4"],
            "probability_at_q4": float(prob),
            "probability_at_q4_exact": "%d/%d" % (prob.numerator, prob.denominator),
        })
    prob_rows.sort(key=lambda x: (Fraction(x["probability_at_q4_exact"]), x["short_label"]))
    for rank, item in enumerate(prob_rows, 1):
        item["rank_rarest_at_q4"] = rank
    assert sum(Fraction(item["probability_at_q4_exact"]) for item in prob_rows) == 1, \
        "q=4 probabilities must sum to 1"
    rarest_q4 = {
        "denominator": Q4_DEN,
        "formula": "|C| * P_C(4) / (51840 * 4^4)",
        "sorted_all_classes_rarest_first": prob_rows,
        "C1": next(x for x in prob_rows if x["short_label"] == "C1"),
        "C2": next(x for x in prob_rows if x["short_label"] == "C2"),
        "C3": next(x for x in prob_rows if x["short_label"] == "C3"),
    }

    # ------------------------------------------------------------------
    # Independent cross-check: arXiv Table 1 coefficient and zero column
    # ------------------------------------------------------------------
    paper_table = arxiv_cmp["paper_table"]
    paper_zeros = arxiv_cmp["paper_zeros"]
    paper_bad = []
    for row in rows:
        bare = row["type_label"]
        if bare not in paper_table:
            paper_bad.append({"label": row["label"], "kind": "missing_from_paper_table"})
            continue
        if list(paper_table[bare]) != row["abcd"]:
            paper_bad.append({"label": row["label"], "kind": "abcd_mismatch",
                              "paper": paper_table[bare], "ours": row["abcd"]})
        ztxt = paper_zeros.get(bare, "").strip()
        zpaper = [] if ztxt == "" else [int(x) for x in ztxt.split(",")]
        if zpaper != row["zeros_small_q"]:
            paper_bad.append({"label": row["label"], "kind": "zeros_mismatch",
                              "paper": zpaper, "ours": row["zeros_small_q"]})
    paper_crosscheck = {
        "source": "output/arxiv_table1_comparison.json",
        "n_rows": 25,
        "abcd_match_count": 25 - sum(1 for x in paper_bad if x["kind"] == "abcd_mismatch"),
        "zeros_match_count": 25 - sum(1 for x in paper_bad if x["kind"] == "zeros_mismatch"),
        "mismatches": paper_bad,
        "all_match": len(paper_bad) == 0,
    }

    # ------------------------------------------------------------------
    # Census q = 2 cross-check
    # ------------------------------------------------------------------
    def parse_f2_key(key_text):
        key = ast.literal_eval(key_text)
        if key[0] == "inconsistent":
            return None, key
        order, ct, tr = key
        return (int(order), tuple(sorted((int(x) for x in ct), reverse=True)), int(tr)), key

    key_to_label = {key: label for label, key in key_by_label.items()}
    f2_obs_key = defaultdict(int)
    f2_inconsistent_count = 0
    for ktext, count in f2["distribution"].items():
        key, raw_key = parse_f2_key(ktext)
        if key is None:
            f2_inconsistent_count += count
        else:
            f2_obs_key[key] += count

    f2_obs = {}
    f2_unknown = []
    for key, count in f2_obs_key.items():
        label = key_to_label.get(key)
        if label is None:
            f2_unknown.append({"key": [key[0], list(key[1]), key[2]], "count": count})
        else:
            f2_obs[label] = f2_obs.get(label, 0) + count

    f2_present = [row["label"] for row in rows if P_of(row["abcd"], 2) > 0]
    f2_absent = [row["label"] for row in rows if P_of(row["abcd"], 2) == 0]
    f2_obs_support = set(f2_obs)
    f2_present_set = set(f2_present)
    f2_outside = sorted(f2_obs_support - f2_present_set)
    f2_not_observed = sorted(f2_present_set - f2_obs_support)

    N2 = int(f2["consistent"])
    f2_observed_rows = []
    for label in sorted(f2_obs, key=cnum):
        row = row_by_label[label]
        exp = Fraction(N2 * row["size"] * row["P_at_2"], TOTAL * 2 ** 4)
        f2_observed_rows.append({
            "label": label,
            "observed": f2_obs[label],
            "expected_exact_in_N_consistent": float(exp),
            "P_at_2": row["P_at_2"],
            "probability_at_q2": float(Fraction(row["size"] * row["P_at_2"], TOTAL * 2 ** 4)),
        })
    f2_unseen_positive = []
    for label in f2_not_observed:
        row = row_by_label[label]
        exp = Fraction(N2 * row["size"] * row["P_at_2"], TOTAL * 2 ** 4)
        f2_unseen_positive.append({
            "label": label,
            "size": row["size"],
            "P_at_2": row["P_at_2"],
            "probability_at_q2": float(Fraction(row["size"] * row["P_at_2"], TOTAL * 2 ** 4)),
            "expected_count_in_N_consistent": float(exp),
            "observed": 0,
        })

    das_json = load_json("das_exact_prediction.json")
    zero_q2_from_das = das_json.get("zero_prob_classes", {}).get("2", [])
    f2_crosscheck = {
        "source": "output/census_f2.json",
        "census": {"samples": f2["samples"], "tried": f2["tried"], "smooth": f2["smooth"],
                   "consistent": N2, "inconsistent_vectors": f2["inconsistent_vectors"]},
        "observed_distinct_classes": len(f2_obs),
        "observed_consistent_count_sum": sum(f2_obs.values()),
        "inconsistent_vectors_counted": f2_inconsistent_count,
        "predicted_present_count": len(f2_present),
        "predicted_absent_count": len(f2_absent),
        "predicted_present_labels": f2_present,
        "predicted_absent_labels": f2_absent,
        "observed_labels": dict(sorted(f2_obs.items(), key=lambda kv: cnum(kv[0]))),
        "observed_vs_expected": f2_observed_rows,
        "observed_but_P2_zero": f2_outside,
        "predicted_present_but_not_observed": f2_unseen_positive,
        "unknown_observed_keys": f2_unknown,
        "observed_support_equals_predicted_18": f2_obs_support == f2_present_set,
        "observed_support_is_subset_of_predicted_present": len(f2_outside) == 0,
        "predicted_absent_matches_das_json_zero_q2_classes": set(f2_absent) == set(zero_q2_from_das),
        "discrepancies": (
            [] if f2_obs_support == f2_present_set else
            ["census_f2.json observed %d distinct classes, not the %d with P_C(2)>0: "
             "%s were not sampled. Both have positive probability (expected counts in "
             "N=%d consistent surfaces: %s). No class with P_C(2)=0 was observed. "
             "The ledger's 18 F2 classes include explicit constructions for these two "
             "from K2901 (see realisation_status.json)."
             % (len(f2_obs), len(f2_present),
                ", ".join(short_label(x["label"]) for x in f2_unseen_positive), N2,
                ", ".join("%s=%.4f" % (short_label(x["label"]),
                                       x["expected_count_in_N_consistent"])
                          for x in f2_unseen_positive))]
        ),
    }
    f2_expected_sum = sum(
        Fraction(N2 * row["size"] * row["P_at_2"], TOTAL * 2 ** 4) for row in rows
    )
    f2_crosscheck["expected_count_sum_all_25"] = float(f2_expected_sum)
    f2_crosscheck["expected_count_sum_equals_N_consistent"] = (f2_expected_sum == N2)

    # ------------------------------------------------------------------
    # Census q = 3 cross-check (19 (t1,t2) buckets, 15 seen)
    # ------------------------------------------------------------------
    f3_from_file = {(b["t1"], b["t2"]): b for b in f3["buckets"]}
    f3_seen_keys = set(f3_from_file)
    f3_all_keys = set(bucket_rows)
    f3_unseen_keys = sorted(f3_all_keys - f3_seen_keys)
    f3_scalar_checks = {
        "buckets_possible": (f3["buckets_possible"], len(f3_all_keys)),
        "buckets_seen": (f3["buckets_seen"], len(f3_seen_keys)),
        "classes_in_seen_buckets": (f3["classes_in_seen_buckets"],
                                    sum(len(bucket_rows[k]) for k in f3_seen_keys)),
        "smooth": (f3["smooth"], sum(int(b["observed"]) for b in f3["buckets"])),
    }
    f3_composition_mismatches = []
    for key, b in f3_from_file.items():
        file_sigs = {(int(c["order"]), tuple(sorted(c["cycle_type"], reverse=True)),
                      int(c["trace"]), int(c["size"])) for c in b["classes"]}
        our_sigs = {(row["order"], tuple(row["cycle_type_27"]),
                     row["trace"], row["size"]) for row in bucket_rows[key]}
        if file_sigs != our_sigs:
            f3_composition_mismatches.append({"bucket": list(key),
                                              "file": sorted(map(str, file_sigs)),
                                              "ours": sorted(map(str, our_sigs))})

    f3_buckets = []
    for key in sorted(bucket_rows):
        brows = bucket_rows[key]
        p3 = {row["label"]: P_of(row["abcd"], 3) for row in brows}
        mass_num = sum(row["size"] * p3[row["label"]] for row in brows)
        exp_exact = Fraction(int(f3["smooth"]) * mass_num, TOTAL * 3 ** 4)
        exp_prop = Fraction(int(f3["smooth"]) * sum(row["size"] for row in brows), TOTAL)
        b = f3_from_file.get(key)
        observed = int(b["observed"]) if b is not None else 0
        all_zero = all(p3[row["label"]] == 0 for row in brows)
        row = {
            "t1": key[0], "t2": key[1],
            "labels": [x["label"] for x in brows],
            "short_labels": [x["short_label"] for x in brows],
            "classes": [{
                "label": x["label"], "short_label": x["short_label"],
                "order": x["order"], "trace": x["trace"], "size": x["size"],
                "cycle_type_27": x["cycle_type_27"],
                "P_at_3": p3[x["label"]],
                "zero_at_3": p3[x["label"]] == 0,
            } for x in brows],
            "observed": observed,
            "in_census_buckets": b is not None,
            "seen": b is not None,
            "all_classes_P3_zero": all_zero,
            "present_at_q3": not all_zero,
            "expected_exact_q3": float(exp_exact),
            "expected_exact_q3_fraction": "%d/%d" % (exp_exact.numerator, exp_exact.denominator),
            "expected_size_proportional": float(exp_prop),
            "census_file_expected": (b["expected"] if b is not None else None),
            "census_file_expected_matches_size_prop": (
                None if b is None else abs(float(b["expected"]) - float(exp_prop)) <= 0.051),
        }
        f3_buckets.append(row)

    f3_zero_buckets = [b for b in f3_buckets if b["all_classes_P3_zero"]]
    f3_zero_summary = [{
        "t1": b["t1"], "t2": b["t2"], "labels": b["labels"],
        "short_labels": b["short_labels"],
        "observed": b["observed"],
        "expected_exact_q3": b["expected_exact_q3"],
        "expected_size_proportional": b["expected_size_proportional"],
        "in_census_buckets": b["in_census_buckets"],
    } for b in f3_zero_buckets]
    f3_unseen = [b for b in f3_buckets if not b["seen"]]
    f3_fourth_unseen = [b for b in f3_unseen if not b["all_classes_P3_zero"]]
    assert len(f3_zero_buckets) == 3, f3_zero_buckets
    assert len(f3_unseen) == 4 and len(f3_fourth_unseen) == 1
    assert {(b["t1"], b["t2"]) for b in f3_zero_buckets} == {(-1, 7), (3, 7), (7, 7)}
    assert (f3_fourth_unseen[0]["t1"], f3_fourth_unseen[0]["t2"]) == (5, 7)
    assert f3_zero_summary and all(b["observed"] == 0 for b in f3_zero_buckets)
    assert all(b["expected_exact_q3"] > 0 for b in f3_buckets if b["seen"])

    model_missing = [tuple(x) for x in model.get("census_f3", {}).get("missing_prefixes", [])]
    f3_unseen_set = {(b["t1"], b["t2"]) for b in f3_unseen}
    f3_crosscheck = {
        "source": "output/census_f3.json",
        "census": {"samples": f3["samples"], "tried": f3["tried"], "smooth": f3["smooth"],
                   "buckets_possible": f3["buckets_possible"],
                   "buckets_seen": f3["buckets_seen"],
                   "classes_in_seen_buckets": f3["classes_in_seen_buckets"]},
        "scalar_checks": {k: {"file": v[0], "recomputed": v[1], "ok": v[0] == v[1]}
                          for k, v in f3_scalar_checks.items()},
        "n_buckets_recomputed": len(f3_all_keys),
        "n_buckets_seen": len(f3_seen_keys),
        "n_buckets_unseen": len(f3_unseen),
        "unseen_buckets": [[b["t1"], b["t2"]] for b in f3_unseen],
        "unseen_matches_model_json_missing_prefixes": f3_unseen_set == set(model_missing),
        "bucket_composition_mismatches": f3_composition_mismatches,
        "buckets": f3_buckets,
        "zero_expectation_buckets": f3_zero_summary,
        "zero_buckets_all_absent_from_census": all(not b["in_census_buckets"] for b in f3_zero_buckets),
        "zero_buckets_observed_total": sum(b["observed"] for b in f3_zero_buckets),
        "fourth_unseen_bucket": {
            "t1": f3_fourth_unseen[0]["t1"], "t2": f3_fourth_unseen[0]["t2"],
            "labels": f3_fourth_unseen[0]["labels"],
            "short_labels": f3_fourth_unseen[0]["short_labels"],
            "observed": f3_fourth_unseen[0]["observed"],
            "expected_exact_q3": f3_fourth_unseen[0]["expected_exact_q3"],
            "expected_size_proportional": f3_fourth_unseen[0]["expected_size_proportional"],
            "in_census_buckets": f3_fourth_unseen[0]["in_census_buckets"],
            "P_at_3": [c["P_at_3"] for c in f3_fourth_unseen[0]["classes"]],
        },
        "seen_buckets_all_positive_exact_expectation": all(
            b["expected_exact_q3"] > 0 for b in f3_buckets if b["seen"]),
        "observed_total_over_seen_buckets": sum(b["observed"] for b in f3_buckets if b["seen"]),
    }
    f3_expected_sum = sum(
        Fraction(int(f3["smooth"]) *
                 sum(row["size"] * P_of(row["abcd"], 3) for row in brows),
                 TOTAL * 3 ** 4)
        for brows in bucket_rows.values()
    )
    f3_crosscheck["expected_exact_sum_over_all_buckets"] = float(f3_expected_sum)
    f3_crosscheck["expected_exact_sum_equals_smooth"] = (f3_expected_sum == int(f3["smooth"]))

    # ------------------------------------------------------------------
    # Top-level identities and summary
    # ------------------------------------------------------------------
    sum_sizes = sum(row["size"] for row in rows)
    ratio_bad = []
    for label, info in class_prediction.items():
        for qs, ratio in info.get("ratio", {}).items():
            q = int(qs)
            got = round(P_of(info["abcd"], q) / q ** 4, 3)
            if abs(got - ratio) > 1e-9:
                ratio_bad.append({"label": label, "q": q, "json": ratio, "computed": got})
    identities = {
        "sum_sizes_equals_51840": {"value": sum_sizes, "ok": sum_sizes == TOTAL},
        "sum_C_size_times_P_C_equals_51840_q4": {
            str(q): sum(row["size"] * P_of(row["abcd"], q) for row in rows) == TOTAL * q ** 4
            for q in PRIME_POWERS},
        "sum_q4_probabilities_equals_1": True,
        "class_prediction_ratio_rounding_check": {
            "n_checked": sum(len(v.get("ratio", {})) for v in class_prediction.values()),
            "mismatches": ratio_bad,
            "ok": len(ratio_bad) == 0,
        },
        "zero_prob_classes_match_das_exact_prediction_json": {
            str(q): set(pq_by_q[q]["missing_labels"]) ==
                     set(das_json.get("zero_prob_classes", {}).get(str(q), []))
            for q in (2, 3, 4, 5, 7)},
    }

    # Differences between the exact-formula minimal q and the explicit witness fields
    # recorded in realisation_status.json (witness fields need not be minimal q).
    witness_note = []
    try:
        # realisation_status.json stores descriptors, not labels; match via key only if present.
        rs_path = os.path.join(OUTPUT, "realisation_status.json")
        if os.path.exists(rs_path):
            rs = load_json("realisation_status.json")
            key_to_row = {key_by_label[row["label"]]: row for row in rows}
            for entry in rs.get("explicit", []):
                k = (entry["order"], tuple(entry["cycle_type"]), entry["trace"])
                rrow = key_to_row.get(k)
                if rrow is None:
                    continue
                field = entry.get("field", "")
                field_q = {"F2": 2, "F3": 3, "F4": 4, "F5": 5, "F9": 9}.get(field)
                if field_q is not None and field_q > rrow["min_q"]:
                    witness_note.append({
                        "label": rrow["label"], "min_q_from_formula": rrow["min_q"],
                        "explicit_witness_field": field,
                        "note": "witness field is above the minimal field; not a contradiction",
                    })
    except (OSError, ValueError):
        pass

    summary = {
        "n_classes": 25,
        "n_classes_by_min_q": minq_hist,
        "classes_by_min_q": minq_groups,
        "classes_by_min_q_short": {k: [short_label(x) for x in v]
                                   for k, v in minq_groups.items()},
        "min_q_histogram_matches_expected_18_4_3": minq_hist == expect_minq,
        "missing_counts_by_q_2_3_4_5": missing_counts,
        "missing_counts_expected_2_3_4_5": missing_counts_expected,
        "missing_counts_match_expected": missing_counts == missing_counts_expected,
        "missing_classes_by_q_2_3_4_5": small_q_missing,
        "present_class_counts": {str(pq["q"]): pq["present_count"] for pq in per_q},
        "present_class_counts_2_3_4_5_7_8_9_11_13_16_17_19_23_25": {
            str(q): pq_by_q[q]["present_count"] for q in COUNT_QS},
        "all_integer_q_ge_7_positive": len(pos_failures) == 0,
        "q4_c1_probability": rarest_q4["C1"]["probability_at_q4"],
        "q4_c2_probability": rarest_q4["C2"]["probability_at_q4"],
        "q4_c3_probability": rarest_q4["C3"]["probability_at_q4"],
        "census_f2_observed_distinct_classes": len(f2_obs),
        "census_f2_predicted_present_classes": len(f2_present),
        "census_f2_observed_support_equals_predicted_18": f2_obs_support == f2_present_set,
        "census_f2_unobserved_positive_classes": [x["label"] for x in f2_unseen_positive],
        "census_f2_observed_any_P2_zero": len(f2_outside) > 0,
        "census_f3_buckets_possible": len(f3_all_keys),
        "census_f3_buckets_seen": len(f3_seen_keys),
        "census_f3_zero_buckets_observed_total": sum(b["observed"] for b in f3_zero_buckets),
        "census_f3_fourth_unseen_bucket": [f3_fourth_unseen[0]["t1"],
                                           f3_fourth_unseen[0]["t2"]],
        "census_f3_fourth_unseen_expected_exact_q3": f3_fourth_unseen[0]["expected_exact_q3"],
        "census_f3_fourth_unseen_labels": f3_fourth_unseen[0]["labels"],
    }
    contradictions = []
    notes = [
        "q=3 is included: K2910 contains no q != 3 restriction and uses q=3 (sum identity, "
        "zero_prob_classes['3'] = C1,C2,C3); K2911 concludes the exact formula holds at "
        "q=3; K2917 records that the arXiv Table 1 zero column matches all 25 rows "
        "(including q=3).  The only 'excluded: characteristic 3' flag in model.json is the "
        "setting of the W(E6)/27-line/sixer dictionary, not of Das's class-count formula. "
        "Das's Theorem 1.1 and Corollary 1.3 (arXiv:2002.11183) are stated over every "
        "finite field; its exception list is exactly the P_C(q)=0 list found here "
        "(modulo an apparent label typo in Corollary 1.3, see below).",
        "A smooth cubic surface over F_q with Frobenius class C exists iff P_C(q) > 0, "
        "because the exact count is |PGL_4(F_q)| * (|C|/51840) * P_C(q) and each factor "
        "other than P_C(q) is a positive integer.",
        "census_f2.json's random sample observed 16 distinct classes (654 consistent "
        "surfaces), a strict subset of the 18 classes with P_C(2)>0: C16=(1^4,2) and "
        "C17=(2^3) were not sampled (expected counts 0.0568 and 0.8516 in N=654).  No "
        "class with P_C(2)=0 was observed.  The '18 F2 classes' in the ledger/realisation "
        "status include explicit constructions for those two (K2901), so this is a "
        "sampling gap, not a contradiction.",
        "census_f3.json (674 smooth, 15 seen buckets, 21 classes in seen buckets) is "
        "consistent: the three buckets whose classes all have P_C(3)=0, (7,7)=C1, "
        "(3,7)=C2 and (-1,7)=C3, are all absent (0 observed; exact expectation 0); the "
        "fourth unseen bucket (5,7)=C16 has small positive exact expectation 0.06934 "
        "(size-proportional 0.46806), so its absence is expected.  All 15 seen buckets "
        "have positive exact expectation.",
        "realisation_status.json records explicit witnesses for C2 over F5 and C3 over "
        "F9 (and C1 over F4); these are explicit-witness fields, not claims of minimality. "
        "The formula predicts C2 and C3 already over F4 (expected numbers of surfaces: "
        "|PGL_4(F4)|*270*50/51840 = 257040000 and |PGL_4(F4)|*45*2/51840 = 1713600), "
        "so the minimal prime power is 4 for both.  This is not a contradiction: an "
        "explicit-witness ledger is not a minimality claim.",
        "Literature note: Das's Corollary 1.3 as rendered in the arXiv HTML of "
        "2002.11183 lists "
        "(1^-2,2^2,4) among the q=2 exceptions, but Table 1's P_C for (1^-2,2^2,4)=C19 "
        "is q(q-1)^3, which is 2 at q=2 (and the q=2 census observed C19 once).  The "
        "class that Table 1 makes vanish at q=2 is C4=(1^2,2^-2,4^2), (q+1)^3(q-2).  "
        "This appears to be a label typo in Corollary 1.3, not a formula contradiction: "
        "the Table 1 zero column and our factorisations agree 25/25.",
    ]

    out = {
        "meta": {
            "title": "Field-of-definition spectrum of the 25 Frobenius classes of smooth "
                     "cubic surfaces",
            "formula": "Pr[C](q) = |C| * P_C(q) / (51840 * q^4); "
                       "P_C(q) = q^4 + a q^3 + b q^2 + c q + d",
            "criterion": "C occurs over F_q (q a prime power, q != 3 not required) "
                         "iff P_C(q) > 0",
            "prime_powers_scanned": PRIME_POWERS,
            "count_qs_requested": COUNT_QS,
            "denominator_q4": Q4_DEN,
            "factorisation_convention": (
                "factorisation is a list of integer coefficient lists in descending "
                "degree order, with multiplicity repeated, so their product is exactly "
                "P_C; factors are irreducible over Q.  factorisation_text is the same "
                "factorisation with powers grouped.  factorisation_distinct lists the "
                "distinct factors with multiplicities.  Two classes have an irreducible "
                "cubic residual (C9, C12), all others are products of linear and "
                "quadratic factors."),
            "inputs": [
                "output/das_exact_prediction.json (class_prediction)",
                "output/model.json (classes, census_f3.missing_prefixes)",
                "output/das_table1_muse.txt (label -> 27-line cycle type)",
                "output/census_f2.json",
                "output/census_f3.json",
                "output/arxiv_table1_comparison.json",
                "census.class_table() (t1..t4 prefixes)",
            ],
        },
        "summary": summary,
        "per_class": rows,
        "integer_positivity": positivity,
        "per_q": per_q,
        "q4_rarest": rarest_q4,
        "identities": identities,
        "census_crosscheck": {"f2": f2_crosscheck, "f3": f3_crosscheck},
        "paper_crosscheck": paper_crosscheck,
        "witness_field_notes": witness_note,
        "q3_validity_note": notes[0],
        "notes": notes,
        "contradictions": contradictions,
    }

    path = os.path.join(OUTPUT, "field_spectrum.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=False, ensure_ascii=False)
        fh.write("\n")

    # Console summary.
    print("wrote", path)
    print("classes:", len(rows))
    print("min_q histogram:", minq_hist)
    print("missing counts q=2,3,4,5:", missing_counts)
    print("present counts q=2,3,4,5,7,8,9,11,13,16,17,19,23,25:",
          {q: pq_by_q[q]["present_count"] for q in COUNT_QS})
    print("positivity failures for q>=7:", len(pos_failures),
          "min P on 7..100:", min_global)
    print("q4 probabilities C1,C2,C3:", rarest_q4["C1"]["probability_at_q4_exact"],
          rarest_q4["C2"]["probability_at_q4_exact"],
          rarest_q4["C3"]["probability_at_q4_exact"])
    print("census_f2: observed", len(f2_obs), "of predicted", len(f2_present),
          "| unobserved positive:", [short_label(x["label"]) for x in f2_unseen_positive],
          "| observed with P(2)=0:", f2_outside)
    print("census_f3: seen", len(f3_seen_keys), "of", len(f3_all_keys),
          "| zero buckets:", [(b["t1"], b["t2"]) for b in f3_zero_buckets],
          "observed total", sum(b["observed"] for b in f3_zero_buckets),
          "| fourth unseen:", (f3_fourth_unseen[0]["t1"], f3_fourth_unseen[0]["t2"]),
          "expected exact", round(f3_fourth_unseen[0]["expected_exact_q3"], 5))
    print("paper crosscheck all_match:", paper_crosscheck["all_match"])
    print("contradictions:", contradictions)


if __name__ == "__main__":
    main()

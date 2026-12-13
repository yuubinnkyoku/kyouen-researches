#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 addendum 8: UNIVERSAL labeling - the 206 labels hold for ALL m, not
just sampled points. Upgrades K2288 section 3c from computed to proved
(together with K2290's box lemmas and the finite census enumeration).

For every labeled pattern (from the published q20-patterns.json +
q20-labels.json), with canonical witness params:

  U-A  reconstruction identity, EXACT: the witness state (built from
       the params) and the pattern schema (affine block forms) agree
       as affine block schemas - verified by exact coefficient
       comparison of the block-endpoint forms fitted from two
       consecutive m (111, 112), plus direct state equality at
       m in {111, 112, 200, 201, 500, 1000, 10^4} (and 26 when the
       validity intervals allow).
       (Two affine block schemas with m-independent block order that
       agree at two consecutive m are identical - the "two consecutive
       points suffice" lemma, applied here in coefficient form.)
  U-B  validity, EXACT: every witness validity condition is a constant
       or a linear inequality in m; the exact validity interval is
       computed and asserted to contain [111, inf) (theorem range).
       The pattern schema's own validity interval (block nonemptiness
       + canonical gaps, all linear) is computed exactly and also
       asserted to contain [111, inf).
  U-C  inc identity, EXACT: the generic column inc
       sum_L (f^2-a^2) + [H] (m^2-(m-b)^2) + sum_R ((4m+g)^2-(4m-e)^2)
       expands to the affine form (c, d) with
       c = 2b[H] + 8 sum(e+g), d = sum f^2 - sum a^2 - b^2[H]
       + sum (g^2 - e^2);
       asserted equal to the pattern's inc form coefficient-wise (a
       polynomial identity in m - no sampling). Also asserts the
       class sum-preservation relation (K2290 lemma 1) and the
       value-form condition c <= 20 (c == 20 -> d <= 0).
  U-D  uniqueness, EXACT: the pattern's true moved-stone affine forms
       are recovered by enumerating all forms (slope, intercept) with
       slope in {0,1,4} (the column framework's slopes) that are
       present in the pattern-vs-W diff at ALL of 16 sample m values
       (111..117, 200..205, 500, 1000, 10^4); candidates are generated
       from the first sample (a form present at every sample is
       present at m=111, and its intercept is then forced).
       Pigeonhole: a form present at 16 points must coincide with one
       of the <= 8 true forms at >= 2 points, hence BE a true form;
       the true forms are exactly the canonical witness's stone forms.
       Any fixed 3-column witness decomposing the pattern family on
       [111, inf) has its stones among the true forms, and column
       types are forced by slope (L: 0/0, H: 1/1 at the hole, R: 4/4),
       so its params equal the canonical params: the label is UNIQUE.

Output: per-pattern PASS lines + summary; LABEL_UNIVERSAL_OK on success.
Epistemic effect: with K2290 (box completeness, proved) and the finite
census (206 box witnesses == 206 patterns), U-A..U-D make the family
identity  S20 == {valid 3-column witnesses with c<=20 value forms}
proved on the theorem range m >= 111 (the remaining machine part is the
finite census enumeration itself, a complete finite check).
"""
import json
import sys

sys.path.insert(0, ".")

MS_CHECK = (111, 112, 200, 201, 500, 1000, 10000)
MS_RECOVER = (111, 112, 113, 114, 115, 116, 117,
              200, 201, 202, 203, 204, 205, 500, 1000, 10000)
M_FLOOR = 111


def W_set(m):
    return set(range(0, m)) | set(range(m + 1, 4 * m + 1))


def blocks_of(els):
    """Sorted element iterable -> canonical tuple of (s, e) blocks."""
    blocks = []
    for x in els:
        if blocks and x == blocks[-1][1] + 1:
            blocks[-1] = (blocks[-1][0], x)
        else:
            blocks.append((x, x))
    return tuple(blocks)


def witness_forms(p):
    """Canonical witness stone forms (slope, intercept).

    removed: L stones (0, a), H stone (1, -b), R stones (4, -e)
    added:   L stones (0, -f), H stone (1, 0), R stones (4, g)
    """
    rem = [(0, a) for a in p.get("L", [])]
    add = [(0, -f) for f in p.get("fout", [])]
    if p.get("H"):
        b = p["H"][0]
        rem.append((1, -b))
        add.append((1, 0))
    for j, e in enumerate(p.get("R", [])):
        g = p["g"][j]
        rem.append((4, -e))
        add.append((4, g))
    return sorted(rem), sorted(add)


def feval(form, m):
    return form[0] * m + form[1]


def witness_state(m, p):
    """Element set of the witness state at m (assumes validity)."""
    S = set(W_set(m))
    rem, add = witness_forms(p)
    for f in rem:
        x = feval(f, m)
        assert x in S, (f, m, x)
        S.remove(x)
    for f in add:
        x = feval(f, m)
        assert x not in S, (f, m, x)
        S.add(x)
    return S


def schema_eval(schema, m):
    return tuple((s[0] * m + s[1], e[0] * m + e[1]) for s, e in schema)


def schema_els(schema, m):
    els = set()
    for s, e in schema_eval(schema, m):
        els.update(range(s, e + 1))
    return els


def ceil_div(x, y):
    return -((-x) // y)


def interval_of(conds):
    """Exact integer interval of m satisfying all a*m + b >= 0.

    Returns (lo, hi); None = unbounded; empty interval = (1, 0)."""
    lo, hi = None, None
    for a, b in conds:
        if a == 0:
            if b < 0:
                return (1, 0)
            continue
        if a > 0:
            t = ceil_div(-b, a)
            lo = t if lo is None else max(lo, t)
        else:
            t = (-b) // a
            hi = t if hi is None else min(hi, t)
    return (lo, hi)


def schema_valid_interval(schema):
    """Exact validity interval of the pattern schema.

    Conditions: each block nonempty (s(m) <= e(m)) and canonical gaps
    (block k end + 2 <= block k+1 start). All linear in m."""
    conds = []
    for s, e in schema:
        conds.append((e[0] - s[0], e[1] - s[1]))
    for k in range(len(schema) - 1):
        s = schema[k + 1][0]
        e = schema[k][1]
        conds.append((s[0] - e[0], s[1] - e[1] - 2))
    return interval_of(conds)


def witness_valid_interval(p):
    """Exact validity interval [m_lo, inf) of the witness params."""
    lo = 1
    for a in p.get("L", []):
        assert a >= 0
        lo = max(lo, a + 1)                     # a in [0, m-1]
    if p.get("H"):
        b = p["H"][0]
        assert b != 0
        if b >= 1:
            lo = max(lo, b)                     # m-b in [0, m-1]
        else:
            lo = max(lo, ceil_div(-b, 3))       # m-b in [m+1, 4m]
    for j, e in enumerate(p.get("R", [])):
        g = p["g"][j]
        assert e >= 0 and g >= 1
        lo = max(lo, ceil_div(e + 1, 3))        # 4m-e >= m+1
    for f in p.get("fout", []):
        assert f >= 1
    # distinctness (constant conditions)
    assert len(set(p.get("L", []))) == len(p.get("L", []))
    assert len(set(p.get("R", []))) == len(p.get("R", []))
    assert len(set(p.get("fout", []))) == len(p.get("fout", []))
    assert len(set(p.get("g", []))) == len(p.get("g", []))
    return lo


def class_relation(name, p):
    """K2290 lemma-1 sum-preservation relation per class."""
    if name == "H+L":
        return p["H"][0] == p["L"][0] + p["fout"][0]
    if name == "L+R":
        return p["g"][0] == p["L"][0] + p["fout"][0] - p["R"][0]
    if name == "H+R":
        return p["g"][0] == -p["H"][0] - p["R"][0] and p["H"][0] < 0
    if name == "H+L+R":
        return p["g"][0] == p["L"][0] + p["fout"][0] - p["H"][0] - p["R"][0]
    if name == "H+L+L":
        return p["H"][0] == sum(p["L"]) + sum(p["fout"])
    if name == "H+L+L+R":
        return p["H"][0] == sum(p["L"]) + sum(p["fout"]) - p["R"][0] - p["g"][0]
    if name == "H+L+L+L":
        return p["H"][0] == sum(p["L"]) + sum(p["fout"])
    return False


def class_of_params(p):
    cols = []
    if p.get("H"):
        cols.append("H")
    cols.extend(["L"] * len(p.get("L", [])))
    cols.extend(["R"] * len(p.get("R", [])))
    return "+".join(cols)


def inc_form_of(p):
    """Generic column inc form (c, d) - class-independent."""
    c = 0
    d = 0
    for i, a in enumerate(p.get("L", [])):
        f = p["fout"][i]
        d += f * f - a * a
    if p.get("H"):
        b = p["H"][0]
        c += 2 * b
        d -= b * b
    for j, e in enumerate(p.get("R", [])):
        g = p["g"][j]
        c += 8 * (e + g)
        d += g * g - e * e
    return (c, d)


def fit_schema(state0, m0, state1, m1):
    """Fit affine block schema from the same-family states at m0, m1."""
    b0 = blocks_of(sorted(state0))
    b1 = blocks_of(sorted(state1))
    assert len(b0) == len(b1), (b0, b1)
    schema = []
    for (s0, e0), (s1, e1) in zip(b0, b1):
        sa = s1 - s0
        sb = s0 - sa * m0
        ea = e1 - e0
        eb = e0 - ea * m0
        assert sa * m0 + sb == s0 and sa * m1 + sb == s1
        assert ea * m0 + eb == e0 and ea * m1 + eb == e1
        schema.append(((sa, sb), (ea, eb)))
    return schema


def recover_true_forms(schema):
    """True moved-stone forms via 16-point presence enumeration.

    Candidates are generated from m=111 (a form present at every
    sample is present at the first), then filtered by presence at all
    samples. Pigeonhole over 16 samples and <= 8 true forms forces any
    surviving candidate to agree with some true form at >= 2 points,
    hence to BE that (affine) true form."""
    diffs = []
    for m in MS_RECOVER:
        els = schema_els(schema, m)
        W = W_set(m)
        diffs.append((m, W - els, els - W))
    m0 = MS_RECOVER[0]
    rem0 = diffs[0][1]
    add0 = diffs[0][2]
    rem_forms = []
    add_forms = []
    for slope in (0, 1, 4):
        for x in rem0:
            form = (slope, x - slope * m0)
            if all(feval(form, m) in rem for m, rem, _ in diffs):
                rem_forms.append(form)
        for x in add0:
            form = (slope, x - slope * m0)
            if all(feval(form, m) in add for m, _, add in diffs):
                add_forms.append(form)
    rem_forms = sorted(set(rem_forms))
    add_forms = sorted(set(add_forms))
    assert len(rem_forms) == len(rem0), (rem_forms, rem0)
    assert len(add_forms) == len(add0), (add_forms, add0)
    return rem_forms, add_forms


def main():
    with open("q20-patterns.json") as f:
        patterns = json.load(f)
    with open("q20-labels.json") as f:
        labels = json.load(f)["labels"]
    by_tag = {p["tag"]: p for p in patterns}
    print(f"== universal labeling check of {len(labels)} labeled patterns")
    bad = 0
    floor_lo = 0
    for lab in labels:
        tag = lab["tag"]
        pat = by_tag[tag]
        schema = [((s[0], s[1]), (e[0], e[1])) for s, e in pat["schema"]]
        p = lab["params"]
        name = lab["label"]
        errs = []
        # ---- U-C: inc identity (exact) + class relation + value form
        c, d = inc_form_of(p)
        if (c, d) != tuple(pat["inc"]) or (c, d) != tuple(lab["inc"]):
            errs.append(f"inc {(c, d)} != pattern {pat['inc']}")
        if not class_relation(name, p):
            errs.append("class relation")
        if class_of_params(p) != name:
            errs.append(f"class name {class_of_params(p)} != {name}")
        if c > 20 or (c == 20 and d > 0):
            errs.append(f"value form {(c, d)}")
        # ---- U-B: validity intervals (exact)
        wlo = witness_valid_interval(p)
        if wlo > M_FLOOR:
            errs.append(f"witness validity m_lo={wlo} > {M_FLOOR}")
        plo, phi = schema_valid_interval(schema)
        if plo is None or plo > M_FLOOR or (phi is not None and phi < 10 ** 9):
            errs.append(f"schema validity ({plo},{phi}) not ⊇ [{M_FLOOR},inf)")
        floor_lo = max(floor_lo, wlo, plo if plo is not None else 0)
        # ---- U-A: reconstruction identity (exact coefficients + points)
        try:
            s0 = witness_state(111, p)
            s1 = witness_state(112, p)
            fitted = fit_schema(s0, 111, s1, 112)
            if fitted != schema:
                errs.append("schema coefficient mismatch")
        except AssertionError as ex:
            errs.append(f"witness state invalid at 111/112: {ex}")
        check_ms = tuple(m for m in MS_CHECK if m >= max(wlo, plo or 1))
        for m in check_ms:
            try:
                if witness_state(m, p) != schema_els(schema, m):
                    errs.append(f"state mismatch at m={m}")
                    break
            except AssertionError:
                errs.append(f"witness invalid at m={m}")
                break
        # ---- U-D: uniqueness via true-form recovery
        try:
            rem_forms, add_forms = recover_true_forms(schema)
            wrem, wadd = witness_forms(p)
            if rem_forms != wrem or add_forms != wadd:
                errs.append(f"true forms != canonical: {rem_forms}/{add_forms}")
        except AssertionError as ex:
            errs.append(f"true-form recovery: {ex}")
        if errs:
            bad += 1
            print(f"  {tag} ({name}): FAIL - {'; '.join(errs)}")
        else:
            print(f"  {tag} ({name}): PASS inc=({c},{d}) "
                  f"validity m_lo={max(wlo, plo)}")
    print(f"LABEL_UNIVERSAL {'OK' if bad == 0 else 'FAIL'} (bad={bad}, "
          f"total={len(labels)}, max validity m_lo={floor_lo})")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

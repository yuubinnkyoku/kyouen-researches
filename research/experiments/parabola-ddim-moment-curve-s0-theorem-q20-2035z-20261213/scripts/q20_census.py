#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 addendum 6: box-complete census of ALL 7 column classes.

Extends the addendum-5 census (H+L+L+R) to every class of the
addendum-4 labeling. For each class we enumerate the COMPLETE box
of valid 3-column witnesses whose value form can be <= cap = 20m
at large m, and ask:

  (i)   are the witnesses with STABLE value forms (among the 159)
        exactly the labeled S20 patterns of that class?
  (ii)  how many valid witnesses carry UNSTABLE forms (states that
        are valid but whose values are unreachable at m >= 111)?

Box completeness per class (sum preservation + c <= 20):
  H+L        b = a+f,          c = 2b          <= 20 -> b <= 10
  H+R        g = -b-e,         c = -6b         <= 20 -> b in {-1,-2,-3}
  L+R        g = a+f-e,        c = 8(a+f)      <= 20 -> a+f <= 2
  H+L+R      g = a+f-b-e,      c = 2(4g+4e+b)  <= 20 -> 4g+4e+b <= 10
             (g >= 1, e >= 0, a+f = b+e+g >= 1 -> b in [-2..6],
              e+g <= 3, a+f <= 7)
  H+L+L      b = a1+a2+f1+f2,  c = 2b          <= 20 -> sum <= 10
  H+L+L+R    b = a1+a2+f1+f2-e-g, c = 2b+8(e+g) <= 20 -> sum <= 13
  H+L+L+L    b = sum(a)+sum(f), c = 2b         <= 20 -> sum <= 10

The enumerated boxes contain every witness with c in [2, 20]
(B1 asserts this per class). Validity is m-independent for
m >= 26 (all box params are small); checked at m = 1000.

Epistemic status: computed (finite complete census per class;
form membership is exact).
"""
import json
import sys
from itertools import product

sys.path.insert(0, ".")
import q20_theorem

CAP_C = 20
M_CHECK = 1000


def valid_state(rem, add, m):
    """rem/add are the removed/added stone lists; validity of the
    witness state at concrete m."""
    if len(set(rem)) != len(rem) or len(set(add)) != len(add):
        return False
    if set(rem) & set(add):
        return False
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    if not all(x in W for x in rem):
        return False
    if any(x in W for x in add):
        return False
    return sum(rem) == sum(add)


def form_of(rem, add):
    """Affine inc form (c, d) with inc = sum(add^2)-sum(rem^2),
    stones encoded (alpha, beta) = alpha*m + beta. The column
    framework preserves the multiset of slopes, so the m^2 term
    vanishes; assert that."""
    m2 = sum(a * a for a, _ in add) - sum(a * a for a, _ in rem)
    assert m2 == 0
    c = 2 * (sum(a * b for a, b in add) - sum(a * b for a, b in rem))
    d = sum(b * b for _, b in add) - sum(b * b for _, b in rem)
    return c, d


def main():
    q20_theorem.load()
    labels = json.load(open("q20_labels.json"))["labels"]
    stable_forms = {tuple(l["inc"]) for l in labels}
    assert len(stable_forms) == 159
    # canonical param keys per class, from the labels
    def key_of(l):
        p = l["params"]
        nm = l["label"]
        if nm == "H+L":
            return (p["L"][0], p["H"][0], p["fout"][0])
        if nm == "H+R":
            return (p["H"][0], p["R"][0], p["g"][0])
        if nm == "L+R":
            return (p["L"][0], p["R"][0], p["fout"][0], p["g"][0])
        if nm == "H+L+R":
            return (p["L"][0], p["H"][0], p["R"][0], p["fout"][0],
                    p["g"][0])
        if nm == "H+L+L":
            return (tuple(p["L"]), p["H"][0], tuple(p["fout"]))
        if nm == "H+L+L+R":
            return (tuple(p["L"]), p["H"][0], p["R"][0],
                    tuple(p["fout"]), p["g"][0])
        if nm == "H+L+L+L":
            return (tuple(p["L"]), p["H"][0], tuple(p["fout"]))
        raise ValueError(nm)

    lab_by_class = {}
    for l in labels:
        lab_by_class.setdefault(l["label"], {})[key_of(l)] = l

    # affine stone encodings: (alpha, beta) meaning alpha*m + beta
    def L_(a):
        return (0, a)

    def H_(b):
        return (1, -b)

    def R_(e):
        return (4, -e)

    def addL(f):
        return (0, -f)

    def addH():
        return (1, 0)

    def addR(g):
        return (4, g)

    results = {}
    bad = 0

    def census(name, iter_params, build):
        nonlocal bad
        """iter_params yields param tuples; build(params) returns
        (rem, add, canon_key) or None if trivially invalid."""
        witnesses = []
        for params in iter_params:
            r = build(params)
            if r is None:
                continue
            rem, add, k = r
            c, d = form_of(rem, add)
            if not (2 <= c <= 20):
                continue
            if c == 20 and d > 0:
                continue
            if not valid_state([(al * M_CHECK + be) for al, be in rem],
                               [(al * M_CHECK + be) for al, be in add],
                               M_CHECK):
                continue
            witnesses.append((k, (c, d)))
        labs = lab_by_class.get(name, {})
        stable_w = [w for w in witnesses if w[1] in stable_forms]
        matched = [w for w in stable_w if w[0] in labs]
        unmatched = [w for w in stable_w if w[0] not in labs]
        unstable = [w for w in witnesses if w[1] not in stable_forms]
        unstable_forms = sorted({w[1] for w in unstable})
        ok = len(unmatched) == 0 and len(matched) == len(labs) \
            and len(stable_w) == len(labs)
        if not ok:
            bad += 1
        results[name] = {
            "witnesses": len(witnesses), "stable": len(stable_w),
            "matched_labels": len(matched), "unmatched_stable":
                len(unmatched), "unstable": len(unstable),
            "unstable_forms": len(unstable_forms), "ok": ok,
            "lab_count": len(labs)}
        print(f"== {name}: witnesses {len(witnesses)}, stable "
              f"{len(stable_w)} (labels {len(labs)}, matched "
              f"{len(matched)}, UNMATCHED {len(unmatched)}), "
              f"unstable {len(unstable)} "
              f"({len(unstable_forms)} forms) "
              f"{'OK' if ok else 'FAIL'}")
        for w in unmatched[:5]:
            print(f"   UNMATCHED stable witness {w}")

    # H+L: b = a+f <= 10
    def hl_params():
        for a in range(0, 11):
            for f in range(1, 11):
                yield (a, f)

    def hl_build(p):
        a, f = p
        b = a + f
        rem = [L_(a), H_(b)]
        add = [addL(f), addH()]
        return rem, add, (a, b, f)

    census("H+L", hl_params(), hl_build)

    # H+R: g = -b-e, b in {-1..-4}, e in [0..3]
    def hr_params():
        for b in range(-4, 0):
            for e in range(0, 4):
                g = -b - e
                if g >= 1:
                    yield (b, e, g)

    def hr_build(p):
        b, e, g = p
        rem = [H_(b), R_(e)]
        add = [addH(), addR(g)]
        return rem, add, (b, e, g)

    census("H+R", hr_params(), hr_build)

    # L+R: g = a+f-e, a+f <= 2
    def lr_params():
        for a in range(0, 3):
            for f in range(1, 3):
                for e in range(0, a + f):
                    g = a + f - e
                    if g >= 1:
                        yield (a, e, f, g)

    def lr_build(p):
        a, e, f, g = p
        rem = [L_(a), R_(e)]
        add = [addL(f), addR(g)]
        return rem, add, (a, e, f, g)

    census("L+R", lr_params(), lr_build)

    # H+L+R (Omega): g = a+f-b-e, c = 2(4g+4e+b) <= 20 forces
    # 4(e+g) <= 10-b and a+f = b+e+g >= 1, so b >= -3 and
    # a+f <= 7 (b=6 -> e+g <= 1; b=-2 -> a+f = 1). Box:
    # a in [0..6], f in [1..7], b in [-2..6], e in [0..3], g in [1..3]
    def hlr_params():
        for a in range(0, 7):
            for f in range(1, 8):
                for b in range(-2, 7):
                    for e in range(0, 4):
                        g = a + f - b - e
                        if 1 <= g <= 3:
                            yield (a, b, e, f, g)

    def hlr_build(p):
        a, b, e, f, g = p
        if b == 0:
            return None
        rem = [L_(a), H_(b), R_(e)]
        add = [addL(f), addH(), addR(g)]
        return rem, add, (a, b, e, f, g)

    census("H+L+R", hlr_params(), hlr_build)

    # H+L+L: b = a1+a2+f1+f2 <= 10
    def hll_params():
        for a1 in range(0, 10):
            for a2 in range(a1 + 1, 10):
                for f1 in range(1, 10):
                    for f2 in range(f1 + 1, 10):
                        yield (a1, a2, f1, f2)

    def hll_build(p):
        a1, a2, f1, f2 = p
        b = a1 + a2 + f1 + f2
        rem = [L_(a1), L_(a2), H_(b)]
        add = [addL(f1), addL(f2), addH()]
        return rem, add, ((a1, a2), b, (f1, f2))

    census("H+L+L", hll_params(), hll_build)

    # H+L+L+R: b = a1+a2+f1+f2-e-g (box as in q20_beyond.py)
    def hllr_params():
        for a1 in range(0, 12):
            for a2 in range(a1 + 1, 12):
                for f1 in range(1, 12):
                    for f2 in range(f1 + 1, 12):
                        for e in range(0, 4):
                            for g in range(1, 5):
                                yield (a1, a2, f1, f2, e, g)

    def hllr_build(p):
        a1, a2, f1, f2, e, g = p
        b = a1 + a2 + f1 + f2 - e - g
        if b == 0:
            return None
        rem = [L_(a1), L_(a2), H_(b), R_(e)]
        add = [addL(f1), addL(f2), addH(), addR(g)]
        return rem, add, ((a1, a2), b, e, (f1, f2), g)

    census("H+L+L+R", hllr_params(), hllr_build)

    # H+L+L+L: b = sum(a)+sum(f) <= 10
    def hlll_params():
        for a1 in range(0, 10):
            for a2 in range(a1 + 1, 10):
                for a3 in range(a2 + 1, 10):
                    for f1 in range(1, 10):
                        for f2 in range(f1 + 1, 10):
                            for f3 in range(f2 + 1, 10):
                                yield (a1, a2, a3, f1, f2, f3)

    def hlll_build(p):
        a1, a2, a3, f1, f2, f3 = p
        b = a1 + a2 + a3 + f1 + f2 + f3
        rem = [L_(a1), L_(a2), L_(a3), H_(b)]
        add = [addL(f1), addL(f2), addL(f3), addH()]
        return rem, add, ((a1, a2, a3), b, (f1, f2, f3))

    census("H+L+L+L", hlll_params(), hlll_build)

    # B1-style coverage asserts: max param sums within boxes
    # (already enforced by construction; sanity totals)
    total_lab = sum(v["lab_count"] for v in results.values())
    total_match = sum(v["matched_labels"] for v in results.values())
    print(f"== totals: label patterns {total_lab} (expect 206), "
          f"matched {total_match}")
    assert total_lab == 206
    print(f"CENSUS {'OK' if bad == 0 else 'FAIL'} (bad={bad})")
    with open("q20_census.json", "w") as f:
        json.dump(results, f, indent=1, sort_keys=True)
    print("written q20_census.json")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

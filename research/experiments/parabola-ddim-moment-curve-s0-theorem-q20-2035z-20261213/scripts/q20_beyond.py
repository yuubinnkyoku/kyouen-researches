#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 addendum 5: complete census of 4-stone H+L+L+R witnesses at cap 20m.

Follow-up to the addendum-4 discovery that P041 (e=1) and P106
(a=(1,3)) are stable states beyond every published named 4-stone
family (J_c fixes e=0, g=1, a=(0,c); N fixes e=0, g=1, a=(1,2)).

Box completeness (B1): a witness has params (a1, a2, f1, f2, e, g)
with b = a1+a2+f1+f2-e-g (sum preservation). Its inc form is
c*m+d with c = 2b+8(e+g). For the value to be <= cap = 20m at
large m we need c <= 20, i.e. b <= 10-4(e+g) <= 6 (e+g >= 1), so
a1+a2+f1+f2 = b+e+g <= 6+3+4 = 13. The enumerated box
a1, a2 in [0..11], f1, f2 in [1..11], e in [0..3], g in [1..4]
therefore contains EVERY valid H+L+L+R witness whose value can be
<= cap at large m (validity for m >= 13: 0 <= a <= m-1,
b != 0 with m-b in W, e <= 3m-1 - all hold).

Checks:
  B1: box coverage assert (every c <= 20 witness has
      a1+a2+f1+f2 <= 13 within the box bounds).
  B2: enumerate the box, keep valid witnesses with c in [2, 20]
      (c = 20 requires d <= 0), classify J-form / N-form / beyond.
  B3: param-match against the 17 labeled H+L+L+R patterns
      (q20_labels.json): expect exactly 13 J + 2 N + 2 beyond.
  B4: beyond witnesses whose inc form is one of the 159 stable
      forms: list them (params + form + which labeled pattern
      shares the form, if any).
  B5: beyond forms NOT among the 159 stable forms: count + the
      forms themselves (values unreachable at m >= 111).
  B6: J/N-form witnesses with stable forms: counts vs the labels.

Epistemic status: computed (finite complete census within the
proved-complete box; form membership is exact, not heuristic).
"""
import json
import sys
from itertools import product

sys.path.insert(0, ".")
import q20_theorem

CAP_C = 20
A_MAX, F_MAX, E_MAX, G_MAX = 11, 11, 3, 4


def valid_witness(a1, a2, f1, f2, e, g, m):
    """Validity of the witness state at concrete m (stones distinct,
    removals inside W, additions outside W, sum preserved)."""
    b = a1 + a2 + f1 + f2 - e - g
    if b == 0:
        return False
    rem = [a1, a2, m - b, 4 * m - e]
    add = [-f1, -f2, m, 4 * m + g]
    if len(set(rem)) != 4 or len(set(add)) != 4:
        return False
    if len(set(rem) | set(add)) != 8:
        return False
    W = set(range(0, m)) | set(range(m + 1, 4 * m + 1))
    if not all(x in W for x in rem):
        return False
    if any(x in W for x in add):
        return False
    return sum(rem) == sum(add)


def inc_form(a1, a2, f1, f2, e, g):
    b = a1 + a2 + f1 + f2 - e - g
    c = 2 * b + 8 * (e + g)
    d = f1 * f1 + f2 * f2 + g * g - a1 * a1 - a2 * a2 - b * b - e * e
    return b, c, d


def classify(a1, a2, e, g):
    if a1 == 0 and e == 0 and g == 1:
        return "J"
    if [a1, a2] == [1, 2] and e == 0 and g == 1:
        return "N"
    return "beyond"


def main():
    q20_theorem.load()
    labels = json.load(open("q20_labels.json"))["labels"]
    hllr = [l for l in labels if l["label"] == "H+L+L+R"]
    stable_forms = {tuple(l["inc"]) for l in labels}
    assert len(stable_forms) == 159, len(stable_forms)
    # map form -> labeled pattern tags (for provenance)
    form_tags = {}
    for l in labels:
        form_tags.setdefault(tuple(l["inc"]), []).append(l["tag"])

    # B1: box coverage
    worst = 0
    for a1, a2 in product(range(A_MAX + 1), repeat=2):
        for f1, f2 in product(range(1, F_MAX + 1), repeat=2):
            for e in range(E_MAX + 1):
                for g in range(1, G_MAX + 1):
                    b = a1 + a2 + f1 + f2 - e - g
                    c = 2 * b + 8 * (e + g)
                    if 2 <= c <= 20:
                        worst = max(worst, a1 + a2 + f1 + f2)
    print(f"== B1 box coverage: max a1+a2+f1+f2 among c in [2,20] "
          f"witnesses = {worst} (box bound {A_MAX + A_MAX + F_MAX + F_MAX})")
    assert worst <= A_MAX + A_MAX + F_MAX + F_MAX

    # B2: enumerate (canonical orderings: a1 < a2, f1 < f2 - the
    # state and inc are pairing/order-invariant, so each witness
    # appears exactly once)
    witnesses = []
    for a1, a2 in product(range(A_MAX + 1), repeat=2):
        if a1 >= a2:
            continue
        for f1, f2 in product(range(1, F_MAX + 1), repeat=2):
            if f1 >= f2:
                continue
            for e in range(E_MAX + 1):
                for g in range(1, G_MAX + 1):
                    b, c, d = inc_form(a1, a2, f1, f2, e, g)
                    if not (2 <= c <= 20):
                        continue
                    if c == 20 and d > 0:
                        continue
                    if c < 20 and c * 111 + d <= 0:
                        continue
                    if not valid_witness(a1, a2, f1, f2, e, g, 111):
                        continue
                    if not valid_witness(a1, a2, f1, f2, e, g, 500):
                        continue
                    witnesses.append({
                        "a": [a1, a2], "f": [f1, f2],
                        "e": e, "g": g, "b": b, "form": (c, d),
                        "cls": classify(a1, a2, e, g)})
    nJ = sum(1 for w in witnesses if w["cls"] == "J")
    nN = sum(1 for w in witnesses if w["cls"] == "N")
    nX = sum(1 for w in witnesses if w["cls"] == "beyond")
    print(f"== B2 valid witnesses with form <= cap (box): "
          f"{len(witnesses)} = J {nJ} + N {nN} + beyond {nX}")

    # B3: param-match against labels
    lab_params = set()
    for l in hllr:
        p = l["params"]
        lab_params.add((tuple(p["L"]), tuple(p["fout"]), p["R"][0],
                        p["g"][0], tuple(l["inc"])))
    matched = []
    for w in witnesses:
        key = (tuple(w["a"]), tuple(w["f"]), w["e"], w["g"],
               tuple(w["form"]))
        if key in lab_params:
            matched.append(w)
    mJ = sum(1 for w in matched if w["cls"] == "J")
    mN = sum(1 for w in matched if w["cls"] == "N")
    mX = sum(1 for w in matched if w["cls"] == "beyond")
    print(f"== B3 labeled-pattern matches: {len(matched)} "
          f"(expect 17) = J {mJ} (expect 13) + N {mN} (expect 2) "
          f"+ beyond {mX} (expect 2)")
    assert len(matched) == 17 and mJ == 13 and mN == 2 and mX == 2

    # B4: beyond witnesses with stable forms
    beyond_stable = [w for w in witnesses
                     if w["cls"] == "beyond" and w["form"] in stable_forms]
    print(f"== B4 beyond witnesses with STABLE forms: {len(beyond_stable)}")
    for w in sorted(beyond_stable, key=lambda w: (w["form"], w["a"])):
        tags = form_tags.get(w["form"], [])
        in_s20 = "IN S20" if (tuple(w["a"]), tuple(w["f"]), w["e"],
                             w["g"], tuple(w["form"])) in lab_params else "not in S20"
        print(f"  a={w['a']} f={w['f']} e={w['e']} g={w['g']} b={w['b']} "
              f"inc={w['form'][0]}m{w['form'][1]:+d} "
              f"shared_with={tags} {in_s20}")

    # B5: beyond forms not stable
    beyond_forms = {w["form"] for w in witnesses if w["cls"] == "beyond"}
    unstable = sorted(beyond_forms - stable_forms)
    print(f"== B5 beyond forms NOT among the 159 stable forms: "
          f"{len(unstable)}")
    for form in unstable:
        n = sum(1 for w in witnesses
                if w["cls"] == "beyond" and w["form"] == form)
        print(f"  {form[0]}m{form[1]:+d}  ({n} witnesses)")

    # B6: J/N with stable forms
    for cls in ("J", "N"):
        ws = [w for w in witnesses if w["cls"] == cls]
        st = [w for w in ws if w["form"] in stable_forms]
        print(f"== B6 {cls}: {len(ws)} witnesses, {len(st)} with "
              f"stable forms, {len(ws) - len(st)} with unstable forms")
    print("BEYOND OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

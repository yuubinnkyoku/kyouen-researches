#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 addendum 4: state-level family labeling of the 207 stable patterns.

Classifies every stable pattern state against the 3-column move
framework (K2287's Omega algebra, made explicit at state level):

  column L: remove a (slope 0)    -> add -f      (slope 0)
  column H: remove m-b (slope 1)  -> add m       (slope 1)
  column R: remove 4m-e (slope 4) -> add 4m+g    (slope 4)

A pattern state moves k stones (k = size of the symmetric difference
with W, divided by 2); each moved stone belongs to exactly one column,
identified WINDOW-FREE by the slope of its position as a function of m
(0, 1, or 4), computed from the pattern schema evaluated at m and m+1.
All slope assignments are enumerated; the correct one is selected by
exact state reconstruction. Parameters (a, b, e, f, g) are constants.

Verification per pattern (all must pass):
  V1 the (columns, params) label is the UNIQUE viable label at BOTH
     consecutive pairs (200, 201) and (111, 112);
  V2 sum preservation per m;
  V3 reconstruction: the state rebuilt from the labeled params equals
     the pattern's schema evaluation at m in {111, 112, 200, 201, 500};
  V4 inc: the parametric inc formula (column algebra) matches the
     pattern's affine form c*m+d at all five m values.

V5 (class-level, added post-V1..V4): for every label, the class's
sum-preservation relation and closed-form inc, plus family
correspondences:
  H+L       b == a+f;   inc == 2b*m + f^2-a^2-b^2 == 2b(m-a)
            (Theorem Q Type I form I(a, s=b), d == -2ab);
  L+R       g == a+f-e; inc == 8(e+g)m + f^2+g^2-a^2-e^2;
  H+R       g == -b-e;  inc == (2b+8(e+g))m + g^2-e^2-b^2
            == -6b*m + 2be  (b < 0, i.e. 2c(3m-e) with c = -b);
  H+L+R     g == a+f-b-e (Omega relation); inc ==
            2(4g+4e+b)m + f^2+g^2-a^2-b^2-e^2  (Omega identity);
  H+L+L     b == a1+a2+f1+f2; inc == 2bm + f1^2+f2^2-a1^2-a2^2-b^2
            (G(p,q,x) form if 0 in {a1,a2}, else G2(p,q;x1,x2) form);
  H+L+L+R   b == a1+a2+f1+f2-e-g; inc ==
            (2b+8(e+g))m + f1^2+f2^2+g^2-a1^2-a2^2-b^2-e^2
            (J_c(p,q) form if a == (0,c), N(p,q) form if a == (1,2),
             both with e == 0, g == 1; anything else is a beyond-J/N
             form - P041 (e=1) and P106 (a=(1,3)) are such, and their
             values 20m / 20m-40 are provably NOT J or N values);
  H+L+L+L   b == a1+a2+a3+f1+f2+f3; inc ==
            2bm + f1^2+f2^2+f3^2-a1^2-a2^2-a3^2-b^2.

Output: census + per-pattern labels (stdout) and q20_labels.json.
Epistemic status: computed (finite, machine-verified per pattern); the
column framework itself is K2287's Omega algebra (proved there).
"""
import json
import sys
from itertools import product

sys.path.insert(0, ".")
import q20_theorem
from q20_extract import schema_eval
from jk_family_check import W_rel

CAP_C = 20
MS_ALL = (111, 112, 200, 201, 500)


def stones(state):
    s = set()
    for lo, hi in state:
        s.update(range(lo, hi + 1))
    return s


def pattern_state(schema, inc, m):
    ev = schema_eval(schema, m)
    valid = all(s <= e for s, e in ev) and all(
        ev[k][1] + 2 <= ev[k + 1][0] for k in range(len(ev) - 1))
    c, d = inc
    if not valid or not (0 < c * m + d <= CAP_C * m):
        return None
    return ev


def assign_slopes(src, tgt, slopes=(0, 1, 4)):
    """All slope assignments mapping set src onto set tgt."""
    items = sorted(src)
    t = sorted(tgt)
    out = []
    for combo in product(slopes, repeat=len(items)):
        mapped = sorted(x + s for x, s in zip(items, combo))
        if mapped == t:
            out.append(list(zip(items, combo)))
    return out


def params_of(rem_cols, add_cols):
    p = {}
    for col, v in rem_cols:
        p.setdefault(col, []).append(v)
    for col, v in add_cols:
        if col == "L":
            p.setdefault("fout", []).append(v)
        elif col == "R":
            p.setdefault("g", []).append(v)
    return {k: sorted(vals) for k, vals in p.items()}


def predicted_inc(m, p):
    tot = 0
    aL = p.get("L", [])
    fL = p.get("fout", [])
    for i, a in enumerate(aL):
        tot += fL[i] ** 2 - a ** 2
    b = p.get("H", [None])[0] if p.get("H") else None
    e = p.get("R", [None])[0] if p.get("R") else None
    g = p.get("g", [None])[0] if p.get("g") else None
    if b is not None:
        tot += m * m - (m - b) ** 2
    if e is not None:
        tot += (4 * m + g) ** 2 - (4 * m - e) ** 2
    return tot


def reconstruct(m, p):
    S = set(W_rel(m))
    for a in p.get("L", []):
        S.discard(a)
    b = p.get("H", [None])[0] if p.get("H") else None
    e = p.get("R", [None])[0] if p.get("R") else None
    g = p.get("g", [None])[0] if p.get("g") else None
    if b is not None:
        S.discard(m - b)
    if e is not None:
        S.discard(4 * m - e)
    for f in p.get("fout", []):
        S.add(-f)
    if b is not None:
        S.add(m)
    if e is not None:
        S.add(4 * m + g)
    return S


def viable_labels(m0, S0, m1, S1):
    """All (colname, params) viable at the consecutive pair (m0, m1)."""
    W0, W1 = W_rel(m0), W_rel(m1)
    rem0, rem1 = W0 - S0, W1 - S1
    add0, add1 = S0 - W0, S1 - W1
    if len(rem0) == 0 or len(rem0) > 4 or len(rem0) != len(add0):
        return []
    if sum(rem0) != sum(add0) or sum(rem1) != sum(add1):
        return []
    out = []
    for ra in assign_slopes(rem0, rem1):
        rem_cols = []
        ok = True
        for r, s in ra:
            if s == 0:
                if not (0 <= r <= m0 - 1):
                    ok = False
                    break
                rem_cols.append(("L", r))
            elif s == 1:
                rem_cols.append(("H", m0 - r))
            else:
                rem_cols.append(("R", 4 * m0 - r))
        if not ok:
            continue
        for aa in assign_slopes(add0, add1):
            add_cols = []
            ok = True
            for x, s in aa:
                if s == 0:
                    if x > 0:
                        ok = False
                        break
                    add_cols.append(("L", -x))
                elif s == 1:
                    if x != m0:
                        ok = False
                        break
                    add_cols.append(("H", None))
                else:
                    if x <= 4 * m0:
                        ok = False
                        break
                    add_cols.append(("R", x - 4 * m0))
            if not ok:
                continue
            if sorted(c for c, _ in rem_cols) != sorted(
                    c for c, _ in add_cols):
                continue
            p = params_of(rem_cols, add_cols)
            if reconstruct(m0, p) != S0 or reconstruct(m1, p) != S1:
                continue
            name = "+".join(sorted(c for c, _ in rem_cols))
            key = (name, json.dumps(p, sort_keys=True))
            if key not in [k for k, _ in out]:
                out.append((key, p))
    return out


def v5_class_algebra(labels):
    """Class-level sum-preservation relations + closed-form inc +
    family-form census. Returns (n_bad, subcensus dict)."""
    bad = 0
    sub = {}
    for l in labels:
        name = l["label"]
        if name in ("UNCLASSIFIED", "AMBIGUOUS", "LABEL-FAIL"):
            bad += 1
            continue
        p = l["params"]
        c1, d1 = l["inc"]
        ok = True
        if name == "H+L":
            a, f, b = p["L"][0], p["fout"][0], p["H"][0]
            ok = b == a + f and (c1, d1) == (2 * b, f * f - a * a - b * b) \
                and d1 == -2 * a * b
            sub["TypeI" if ok else "?"] = sub.get(
                "TypeI" if ok else "?", 0) + 1
        elif name == "L+R":
            a, e, f, g = p["L"][0], p["R"][0], p["fout"][0], p["g"][0]
            ok = g == a + f - e and (c1, d1) == \
                (8 * (e + g), f * f + g * g - a * a - e * e)
        elif name == "H+R":
            b, e, g = p["H"][0], p["R"][0], p["g"][0]
            ok = g == -b - e and (c1, d1) == \
                (2 * b + 8 * (e + g), g * g - e * e - b * b) \
                and (c1, d1) == (-6 * b, 2 * b * e) and b < 0
        elif name == "H+L+R":
            a, b, e = p["L"][0], p["H"][0], p["R"][0]
            f, g = p["fout"][0], p["g"][0]
            ok = g == a + f - b - e and (c1, d1) == \
                (2 * (4 * g + 4 * e + b),
                 f * f + g * g - a * a - b * b - e * e)
            sub["Omega" if ok else "?"] = sub.get(
                "Omega" if ok else "?", 0) + 1
        elif name == "H+L+L":
            b = p["H"][0]
            a1, a2 = p["L"]
            f1, f2 = p["fout"]
            ok = b == a1 + a2 + f1 + f2 and (c1, d1) == \
                (2 * b, f1 * f1 + f2 * f2 - a1 * a1 - a2 * a2 - b * b)
            form = "G" if 0 in (a1, a2) else "G2"
            sub[form if ok else "?"] = sub.get(form if ok else "?", 0) + 1
        elif name == "H+L+L+R":
            b, e, g = p["H"][0], p["R"][0], p["g"][0]
            a1, a2 = p["L"]
            f1, f2 = p["fout"]
            ok = b == a1 + a2 + f1 + f2 - e - g and (c1, d1) == \
                (2 * b + 8 * (e + g),
                 f1 * f1 + f2 * f2 + g * g - a1 * a1 - a2 * a2
                 - b * b - e * e)
            if a1 == 0 and e == 0 and g == 1:
                form = "J"
            elif [a1, a2] == [1, 2] and e == 0 and g == 1:
                form = "N"
            else:
                form = "beyond-J/N"
            sub[form] = sub.get(form, 0) + 1
        elif name == "H+L+L+L":
            b = p["H"][0]
            a1, a2, a3 = p["L"]
            f1, f2, f3 = p["fout"]
            ok = b == a1 + a2 + a3 + f1 + f2 + f3 and (c1, d1) == \
                (2 * b, f1 * f1 + f2 * f2 + f3 * f3
                 - a1 * a1 - a2 * a2 - a3 * a3 - b * b)
        else:
            ok = False
        if not ok:
            bad += 1
            print(f"  V5 FAIL {l['tag']} ({name})")
    return bad, sub


def main():
    q20_theorem.load()
    pats = [p for p in q20_theorem.PATTERNS if p[3] != ()]
    print(f"== state-level labeling of {len(pats)} stable patterns "
          f"(slope-based, window-free, uniqueness-enforced)")
    census = {}
    labels = []
    bad = 0
    for tag, schema, inc, canon in pats:
        st = {m: pattern_state(schema, inc, m) for m in MS_ALL}
        if any(v is None for v in st.values()):
            print(f"  {tag}: NOT VALID/IN RANGE at some m - skipped")
            bad += 1
            continue
        S = {m: stones(st[m]) for m in MS_ALL}
        v0 = viable_labels(200, S[200], 201, S[201])
        v1 = viable_labels(111, S[111], 112, S[112])
        keys0 = {k for k, _ in v0}
        keys1 = {k for k, _ in v1}
        inter = keys0 & keys1
        if len(inter) != 1:
            census["UNCLASSIFIED" if not inter else "AMBIGUOUS"] = \
                census.get("UNCLASSIFIED" if not inter else "AMBIGUOUS", 0) + 1
            labels.append({"tag": tag,
                           "label": "UNCLASSIFIED" if not inter else "AMBIGUOUS",
                           "n0": len(keys0), "n1": len(keys1)})
            print(f"  {tag}: {'UNCLASSIFIED' if not inter else 'AMBIGUOUS'}"
                  f" (candidates {len(keys0)}/{len(keys1)})")
            bad += 1
            continue
        key = next(iter(inter))
        name, pjson = key
        p = json.loads(pjson)
        ok = True
        for m in MS_ALL:
            if reconstruct(m, p) != S[m]:
                ok = False
        c, d = inc
        for m in MS_ALL:
            if predicted_inc(m, p) != c * m + d:
                ok = False
        if not ok:
            census["LABEL-FAIL"] = census.get("LABEL-FAIL", 0) + 1
            labels.append({"tag": tag, "label": "LABEL-FAIL"})
            print(f"  {tag}: LABEL-FAIL ({name})")
            bad += 1
            continue
        census[name] = census.get(name, 0) + 1
        labels.append({"tag": tag, "label": name, "params": p,
                       "inc": list(inc)})
    print("== census")
    for k in sorted(census):
        print(f"  {k}: {census[k]}")
    print(f"LABELING {'OK' if bad == 0 else 'FAIL'} (bad={bad})")
    v5_bad, sub = v5_class_algebra(labels)
    print("== V5 class algebra (sum-preservation + closed-form inc + forms)")
    for k in sorted(sub):
        print(f"  {k}: {sub[k]}")
    print(f"V5 {'OK' if v5_bad == 0 else 'FAIL'} (bad={v5_bad})")
    with open("q20_labels.json", "w") as f:
        json.dump({"ms": list(MS_ALL), "census": census, "labels": labels},
                  f, indent=1)
    print("written q20_labels.json")
    return 0 if bad == 0 and v5_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

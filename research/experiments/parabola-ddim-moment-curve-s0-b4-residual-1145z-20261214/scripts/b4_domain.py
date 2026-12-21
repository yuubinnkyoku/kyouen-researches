#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 5: the natural-domain law of the fitted templates.

BV2 (step 4) showed: wherever the step-3 STATE closed forms
predict a non-degenerate sorted-disjoint block configuration,
the grammar replay reproduces it exactly (0 hard mismatches on
the whole box).  This step determines, for every fitted
template, the exact boundary of that natural domain:

  D1  per template, per count vector of a box (varying counts
      in [1,6]), the minimal m in [1,121] at which the
      prediction is non-degenerate AND the replay matches
      (the replay is only attempted at non-degenerate m; a
      non-match there would contradict BV2 and is recorded).
  D2  the boundary m0 is an EXACT LINEAR form in the varying
      counts: m0 = c0 + sum_i c_i * v_i, fitted by exact
      rational solve on ALL sampled box vectors, verified
      with 0 violations.
  D3  cross-check against the census: for every census member
      of the fitted templates, the ray's first member m
      (mlo) equals the fitted m0 at the member's counts --
      the census ray spans begin exactly at the natural
      domain boundary (the schema's validity domain and the
      census visibility domain share their lower edge).

NOT a universal claim: sampled boxes and m in [1,121]; the
symbolic proof of the domain law is future work (it is the
first lemma the grammar-replay pass needs: prove the state
forms on m >= m0(counts)).  All arithmetic exact.  Deterministic;
run twice, byte-identical.  Output: ../output/b4fam5-log.json.
"""
import itertools
import json
import os
import sys
from collections import defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
K0930 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
    "0930z-20261214/scripts"))
sys.path.insert(0, K0930)
from q20_extract import sym_apply, W_blocks  # noqa: E402

LOG3 = os.path.normpath(os.path.join(HERE, "../output/b4fam3-log.json"))
LOG1 = os.path.normpath(os.path.join(HERE, "../output/b4-log.json"))

MHI0 = 121
CHECKS = [0]
NOTES = []


def ok(cond, msg):
    if not cond:
        raise AssertionError("FAIL: " + msg)
    CHECKS[0] += 1


def note(msg):
    NOTES.append(msg)
    print("note:", msg)


def collapse(grammar):
    out = []
    for p in (tuple(x) for x in grammar):
        if out and out[-1][0] == p:
            out[-1][1] += 1
        else:
            out.append([p, 1])
    return out


def solve_exact(rows, vals):
    n = len(rows)
    d = len(rows[0])
    M = [[Fraction(rows[i][j]) for j in range(d)]
         + [Fraction(vals[i])] for i in range(n)]
    piv = []
    r = 0
    for c in range(d):
        pr = None
        for i in range(r, n):
            if M[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]
        for j in range(c, d + 1):
            M[r][j] /= pv
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                for j in range(c, d + 1):
                    M[i][j] -= f * M[r][j]
        piv.append(c)
        r += 1
    for i in range(n):
        if all(M[i][j] == 0 for j in range(d)) and M[i][d] != 0:
            return None
    beta = [Fraction(0)] * d
    for i, c in enumerate(piv):
        beta[c] = M[i][d]
    return beta


def basis_of(counts, cls):
    out = [Fraction(1)]
    out.extend(Fraction(c) for c in counts)
    if cls in ("deg2", "deg2ns", "bilin"):
        k = len(counts)
        for i in range(k):
            for j in range(i, k):
                if cls == "bilin" and i != j:
                    continue
                if cls in ("deg2ns", "deg2") and i == j:
                    continue
                out.append(Fraction(counts[i] * counts[j]))
    if cls == "deg2":
        out.extend(Fraction(c * c) for c in counts)
    return out


def replay(m, canon):
    st = W_blocks(m)
    for (i, j) in canon:
        if i >= len(st) or j >= len(st):
            return None
        x = st[i][0]
        y = st[j][1]
        if x == y or x == y + 2:
            return None
        st = sym_apply(st, i, j)
        if st is None:
            return None
    return st


def main():
    with open(LOG1) as f:
        data = json.load(f)
    ok(data["checks"] == 273, "input log checks != 273")
    clean = [g for g in data["groups"] if g["kind"] == "ray"]
    ok(len(clean) == 226, "clean rays != 226")
    with open(LOG3) as f:
        fam3 = json.load(f)
    ok(fam3["checks"] == 297, "fam3 log checks != 297")
    table = {tuple(tuple(p) for p in t["template"]): t
             for t in fam3["table"]}
    ok(len(table) == 44, "fam3 templates != 44")

    by_tpl = defaultdict(list)
    for g in clean:
        by_tpl[tuple(p for p, _c in collapse(g["canon"]))].append(g)
    ok(len(by_tpl) == 44, "clean templates != 44")

    results = []
    n_linear = 0
    n_mlo_match = 0
    n_mlo_total = 0
    for tpl, mem in sorted(by_tpl.items(),
                           key=lambda kv: (-len(kv[1]), kv[0])):
        entry = table[tpl]
        cls = entry["class"]
        if cls == "single":
            continue
        coeffs = [[Fraction(x) for x in b]
                  for b in entry["coeffs"][0]]
        ncoef = len(coeffs)
        nblocks = (ncoef - 2) // 4
        k = len(tpl)
        cnts = [[c for _p, c in collapse(g["canon"])]
                for g in mem]
        varying = [i for i in range(k)
                   if len(set(c[i] for c in cnts)) > 1]
        fixed = {i: cnts[0][i] for i in range(k)
                 if i not in varying}
        kvar = len(varying)
        vv = [[c[i] for i in varying] for c in cnts]
        p0 = vv[0]
        n = len(mem)
        dirs = [[vv[i][j] - p0[j] for j in range(kvar)]
                for i in range(1, n)]
        basis_d = []
        for dv in dirs:
            red = [Fraction(x) for x in dv]
            for eb in basis_d:
                c0 = next((t for t in range(kvar)
                           if eb[t] != 0), None)
                if c0 is not None and red[c0] != 0:
                    f = red[c0] / eb[c0]
                    red = [red[t] - f * eb[t]
                           for t in range(kvar)]
            if any(x != 0 for x in red):
                lead = next(t for t in range(kvar)
                            if red[t] != 0)
                red = [x / red[lead] for x in red]
                basis_d.append(red)
        r = len(basis_d)

        def coords_of(bv):
            if r == 0:
                return []
            rows = [[basis_d[j][t] for j in range(r)]
                    for t in range(kvar)]
            vals = [bv[t] - p0[t] for t in range(kvar)]
            beta = solve_exact(rows, vals)
            if beta is None:
                return None
            out = []
            for x in beta:
                if x.denominator != 1:
                    return None
                out.append(int(x))
            return out

        def predict_blocks(coords, m):
            bs = basis_of(coords, cls)
            vals = []
            for c in range(ncoef):
                s = sum(coeffs[c][j] * bs[j]
                        for j in range(len(bs)))
                ok(s.denominator == 1,
                   "D1: non-integer closed-form value")
                vals.append(int(s))
            return tuple(
                (vals[2 + 4 * b] * m + vals[3 + 4 * b],
                 vals[4 + 4 * b] * m + vals[5 + 4 * b])
                for b in range(nblocks))

        # D1: minimal non-degenerate matching m per box vector
        m0s = []
        anomalies = 0
        for bv in itertools.product(*[range(1, 7)] * kvar):
            co = coords_of(list(bv))
            if co is None:
                continue
            full = [None] * k
            vi = 0
            for i in range(k):
                if i in varying:
                    full[i] = bv[vi]
                    vi += 1
                else:
                    full[i] = fixed[i]
            canon = []
            for (pair, c) in zip(tpl, full):
                canon.extend([pair] * c)
            canon = [tuple(p) for p in canon]
            m0 = None
            for m in range(1, MHI0 + 1):
                blocks = predict_blocks(co, m)
                degen = any(b[0] > b[1] for b in blocks) or \
                    any(a[1] + 1 >= b[0]
                        for a, b in zip(blocks, blocks[1:]))
                if degen:
                    continue
                st = replay(m, canon)
                if st == blocks:
                    m0 = m
                    break
                anomalies += 1
                break  # contradicts BV2; record and stop
            if m0 is not None:
                m0s.append((bv, m0))
        ok(anomalies == 0,
           "D1: non-degenerate prediction without replay match")
        # D2: exact linear fit, 0 violations
        ok(len(m0s) >= kvar + 1, "D2: too few sampled points")
        A = [[Fraction(1)] + [Fraction(v) for v in bv]
             for bv, _ in m0s]
        bvec = [Fraction(m0) for _, m0 in m0s]
        beta = solve_exact(A, bvec)
        ok(beta is not None,
           "D2: m0 is not an exact linear form")
        viol = [bv for bv, m0 in m0s
                if sum(beta[j]
                       * Fraction(([1] + list(bv))[j])
                       for j in range(len(beta))) != m0]
        ok(len(viol) == 0, "D2: linear-form violations")
        lin = [int(x) for x in beta]
        n_linear += 1
        # D3: census ray mlo == fitted m0 at member counts
        mlo_ok = 0
        mlo_bad = []
        for g in mem:
            c = [cc for _p, cc in collapse(g["canon"])]
            bv = [c[i] for i in varying]
            co = coords_of(bv)
            ok(co is not None, "D3: member outside hull")
            pred = lin[0] + sum(lin[1 + j] * bv[j]
                                for j in range(kvar))
            n_mlo_total += 1
            if g["mlo"] == pred:
                mlo_ok += 1
                n_mlo_match += 1
            else:
                mlo_bad.append({"counts": c, "mlo": g["mlo"],
                                "m0_pred": pred})
        results.append({
            "template": [list(p) for p in tpl],
            "class": cls, "n_census": n,
            "domain_form": {"const": lin[0],
                            "coeffs": lin[1:]},
            "n_sampled": len(m0s),
            "mlo_match": mlo_ok, "mlo_bad": mlo_bad,
        })
        note(f"D1/D2: template "
             f"{tuple(map(tuple, tpl))} (class {cls}): "
             f"natural domain m >= {lin[0]}"
             + "".join(f" + {lin[1+j]}*v{j}"
                       for j in range(kvar))
             + f" (exact linear, {len(m0s)} sampled box "
               f"vectors, 0 violations); census mlo matches "
               f"{mlo_ok}/{n}"
             + (f" (exceptions recorded)" if mlo_bad else ""))
    ok(n_linear == 22, "fitted templates != 22")
    note(f"D2: the natural-domain boundary m0 is an EXACT "
         f"LINEAR form in the varying counts for ALL "
         f"{n_linear} fitted templates (0 violations on the "
         f"sampled boxes); e.g. the 67-member template: "
         f"m >= b + 2d + 5")
    note(f"D3: census ray spans begin exactly at the domain "
         f"boundary: {n_mlo_match}/{n_mlo_total} member rays "
         f"have mlo == m0(counts)"
         + ("; ALL match" if n_mlo_match == n_mlo_total
            else "; exceptions recorded in the machine log"))

    out = {
        "checks": CHECKS[0],
        "mhi0": MHI0,
        "n_linear": n_linear,
        "mlo_match": n_mlo_match,
        "mlo_total": n_mlo_total,
        "templates": results,
        "notes": NOTES,
    }
    os.makedirs(os.path.join(HERE, "..", "output"), exist_ok=True)
    with open(os.path.join(HERE, "..", "output",
                           "b4fam5-log.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"),
                  ensure_ascii=False)
        f.write("\n")
    print(f"B4FAM5_OK checks={CHECKS[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

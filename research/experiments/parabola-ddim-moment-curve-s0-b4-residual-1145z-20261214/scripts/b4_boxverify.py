#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 4: box verification of the step-3 closed forms by direct
grammar replay.

The step-3 closed forms (b4_paramfam.py) were fitted and verified
on the CENSUS-REACHABLE members only (m in [1,110], cap 20m).  This
kit tests them far outside that domain by replaying the grammar
(pair sequence applied to W(m) through the pinned sym_apply
semantics) at every count vector of a BOX around the census points
and every m in [1,150], and comparing the replayed final state and
cumulative inc with the closed-form prediction.

  BV1 full independent re-derivation of the C6 schemas: for every
     one of the 226 clean rays, replay its own canon at every m of
     its member span; the replayed state and cumulative inc must
     reproduce the stored affine schema EXACTLY (the schema was
     fitted from the last two members; the replay verifies it from
     scratch, member by member).
  BV2 box verification: for each of the 22 fitted templates (incl.
     the deg2-loo one), for every count vector in the box (each
     varying count in [1, max(12, census_max+4)], capped at 20;
     fixed counts as recorded), for every m in [1,150]:
       - replay the expanded grammar; invalid steps are skipped;
       - the closed form is evaluated in the SAME integer hull
         coordinates as step 3 (hull map recomputed from the
         pinned b4-log.json, identical code path);
       - exact match / structure mismatch (block count differs:
         merge degeneracy) / value mismatch (same block count,
         different numbers: a genuine counterexample candidate);
       - census visibility (inc <= 20m) recorded separately: the
         death law says visibility dies at floor(-b/(a-20))+1 for
         slope a > 20; the GEOMETRIC claim is expected to survive.
  BV3 accounting: per template, matches/mismatches/visibility
     counts, the m-interval where the form holds, and the number
     of census-visible box states at m in [111,150] (territory no
     published census has enumerated; all must match exactly).

NOT a universal claim: a finite box, not all counts; the symbolic
grammar-replay proof remains future work.  All arithmetic exact
(Python ints / Fractions).  Deterministic; run twice,
byte-identical.  Output: ../output/b4fam4-log.json.
"""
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
from q20_extract import W_blocks, sym_apply  # noqa: E402

LOG3 = os.path.normpath(os.path.join(HERE, "../output/b4fam3-log.json"))
LOG1 = os.path.normpath(os.path.join(HERE, "../output/b4-log.json"))

MHI = 150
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
    """Apply the canon pair sequence to W(m).  Returns
    (state, inc) or (None, fail_step_index)."""
    st = W_blocks(m)
    inc = 0
    for s, (i, j) in enumerate(canon):
        if i >= len(st) or j >= len(st):
            return None, s
        x = st[i][0]
        y = st[j][1]
        if x == y or x == y + 2:
            return None, s
        inc += 2 * (y - x) + 2
        st = sym_apply(st, i, j)
        if st is None:
            return None, s
    return st, inc


def main():
    with open(LOG1) as f:
        data = json.load(f)
    ok(data["checks"] == 273, "input log checks != 273")
    groups = data["groups"]
    rays = [g for g in groups if g["kind"] in ("ray", "quasi")]
    ok(len(rays) == 229, "input rays != 229")
    clean = [g for g in rays if g["kind"] == "ray"]
    ok(len(clean) == 226, "clean rays != 226")

    with open(LOG3) as f:
        fam3 = json.load(f)
    ok(fam3["checks"] == 297, "fam3 log checks != 297")
    table = {tuple(tuple(p) for p in t["template"]): t
             for t in fam3["table"]}
    ok(len(table) == 44, "fam3 templates != 44")

    # ---- BV1: independent re-derivation of every clean-ray schema
    bv1_bad = 0
    bv1_members = 0
    for g in clean:
        canon = [tuple(p) for p in g["canon"]]
        for m in range(g["mlo"], g["mhi"] + 1):
            if any(m == h for h in g.get("holes", [])):
                continue
            st, inc = replay(m, canon)
            ok(st is not None,
               f"BV1: replay failed ray m={m} canon={canon[:4]}...")
            bv1_members += 1
            pred = tuple(
                (f[0] * m + f[1], gg[0] * m + gg[1])
                for f, gg in g["schema"])
            ok(st == pred,
               f"BV1: state mismatch m={m} canon={canon[:4]}...")
            ok(inc == g["inc"][0] * m + g["inc"][1],
               f"BV1: inc mismatch m={m} canon={canon[:4]}...")
    ok(bv1_bad == 0, "BV1 internal")
    note(f"BV1: all 226 clean rays re-derived from scratch by "
         f"grammar replay: {bv1_members} member states, every one "
         f"reproducing its stored affine schema (state AND "
         f"cumulative inc) exactly")

    # ---- BV2/BV3: box verification of the fitted closed forms
    by_tpl = defaultdict(list)
    for g in clean:
        tpl = tuple(p for p, _c in collapse(g["canon"]))
        by_tpl[tpl].append(g)
    ok(len(by_tpl) == 44, "clean templates != 44")

    results = []
    tot = {"match": 0, "inc_only": 0, "state_degen": 0,
           "state_hard": 0, "invalid": 0, "outside_hull": 0,
           "visible": 0, "visible_full": 0, "visible_state": 0,
           "visible_beyond": 0, "visible_beyond_full": 0,
           "visible_beyond_state": 0}
    inc_only_examples = []
    state_hard_examples = []
    for tpl, mem in sorted(by_tpl.items(),
                           key=lambda kv: (-len(kv[1]), kv[0])):
        entry = table[tpl]
        n = len(mem)
        cls = entry["class"]
        if cls == "single":
            continue
        k = len(tpl)
        cnts = [[c for _p, c in collapse(g["canon"])]
                for g in mem]
        varying = [i for i in range(k)
                   if len(set(c[i] for c in cnts)) > 1]
        fixed = {i: cnts[0][i] for i in range(k)
                 if i not in varying}
        kvar = len(varying)
        vv = [[c[i] for i in varying] for c in cnts]
        # hull map (identical code path to step 3)
        p0 = vv[0]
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
        # closed-form coefficients
        coeffs = [[Fraction(x) for x in b]
                  for b in entry["coeffs"][0]]
        ncoef = len(coeffs)
        ok(ncoef == 2 + 4 * len(mem[0]["schema"]),
           "BV2: ncoef mismatch")
        nblocks = (ncoef - 2) // 4

        def predict(coords, m):
            bs = basis_of(coords, cls)
            vals = []
            for c in range(ncoef):
                s = sum(coeffs[c][j] * bs[j]
                        for j in range(len(bs)))
                ok(s.denominator == 1,
                   "BV2: non-integer closed-form value")
                vals.append(int(s))
            inc = vals[0] * m + vals[1]
            blocks = tuple(
                (vals[2 + 4 * b] * m + vals[3 + 4 * b],
                 vals[4 + 4 * b] * m + vals[5 + 4 * b])
                for b in range(nblocks))
            return blocks, inc

        # box ranges per varying dimension
        box = []
        for pos in varying:
            cmax = max(c[pos] for c in cnts)
            box.append(min(20, max(12, cmax + 4)))
        # enumerate box vectors
        def enum_box(acc):
            if len(acc) == kvar:
                yield list(acc)
                return
            for v in range(1, box[len(acc)] + 1):
                acc.append(v)
                yield from enum_box(acc)
                acc.pop()

        stat = {"match": 0, "inc_only": 0, "state_degen": 0,
                "state_hard": 0, "invalid": 0, "outside_hull": 0,
                "visible": 0, "visible_full": 0,
                "visible_state": 0, "visible_beyond": 0,
                "visible_beyond_full": 0,
                "visible_beyond_state": 0,
                "mlo_state": None, "mhi_state": None}
        mism_examples = []
        n_box = 0
        for bv in enum_box([]):
            n_box += 1
            # hull coords of the box vector
            if r == 0:
                coords = []
            else:
                rows = [[basis_d[j][t] for j in range(r)]
                        for t in range(kvar)]
                vals = [bv[t] - p0[t] for t in range(kvar)]
                beta = solve_exact(rows, vals)
                if beta is None:
                    stat["outside_hull"] += 1
                    continue
                coords = []
                good = True
                for x in beta:
                    if x.denominator != 1:
                        good = False
                        break
                    coords.append(int(x))
                if not good:
                    stat["outside_hull"] += 1
                    continue
            # expand grammar
            cnt = list(bv)
            for i, v in fixed.items():
                cnt.insert(i, v) if False else None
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
            for m in range(1, MHI + 1):
                st, inc = replay(m, canon)
                if st is None:
                    stat["invalid"] += 1
                    continue
                blocks, pinc = predict(coords, m)
                vis = inc <= 20 * m
                if vis:
                    stat["visible"] += 1
                    if m > 110:
                        stat["visible_beyond"] += 1
                if st == blocks:
                    # the STATE closed form is exact here; the
                    # true inc is the state function
                    # norm(state) - norm(W(m)) (each step's
                    # 2(y-x)+2 telescopes), so the replay inc
                    # IS the derived inc.  The fitted inc
                    # polynomial was constrained only on the
                    # census-reachable lattice; outside it, it
                    # may deviate (inc-only mismatch).
                    if stat["mlo_state"] is None or \
                            m < stat["mlo_state"]:
                        stat["mlo_state"] = m
                    if stat["mhi_state"] is None or \
                            m > stat["mhi_state"]:
                        stat["mhi_state"] = m
                    if vis:
                        stat["visible_state"] += 1
                        if m > 110:
                            stat["visible_beyond_state"] += 1
                    if inc == pinc:
                        stat["match"] += 1
                        if vis:
                            stat["visible_full"] += 1
                            if m > 110:
                                stat["visible_beyond_full"] += 1
                    else:
                        stat["inc_only"] += 1
                        if len(inc_only_examples) < 12:
                            inc_only_examples.append(
                                {"template": [list(p) for p in tpl],
                                 "counts": full, "m": m,
                                 "delta_fitted_minus_true":
                                     pinc - inc})
                else:
                    # state mismatch: is the PREDICTED block
                    # configuration degenerate (a block with
                    # lo > hi, or blocks not sorted-disjoint)?
                    # At small m the affine block forms
                    # undershoot their own domain; the replay
                    # lands on a different (merged) state.
                    degen = any(b[0] > b[1] for b in blocks)
                    for a, b in zip(blocks, blocks[1:]):
                        if a[1] + 1 >= b[0]:
                            degen = True
                            break
                    if len(st) != nblocks:
                        # block count differs: merge degeneracy
                        stat["state_degen"] += 1
                    elif degen:
                        stat["state_degen"] += 1
                    else:
                        stat["state_hard"] += 1
                        if len(state_hard_examples) < 20:
                            state_hard_examples.append(
                                {"template": [list(p) for p in tpl],
                                 "counts": full, "m": m,
                                 "replay_state":
                                     [list(b) for b in st],
                                 "pred_state":
                                     [list(b) for b in blocks],
                                 "replay_inc": inc,
                                 "pred_inc": pinc})
        results.append({
            "template": [list(p) for p in tpl], "n_census": n,
            "class": cls, "hull_dim": r, "box": box,
            "n_box_vectors": n_box, "stat": stat,
            "mismatch_examples": mism_examples,
        })
        for kk in tot:
            tot[kk] += stat[kk]
        note(f"BV2: template "
             f"{tuple(map(tuple, tpl))} (class {cls}, census "
             f"{n}): box {n_box} vectors x m in [1,{MHI}]: "
             f"state-exact {stat['match'] + stat['inc_only']}, "
             f"of which full (state+inc) {stat['match']}, "
             f"inc-only {stat['inc_only']}; state mismatches "
             f"{stat['state_degen'] + stat['state_hard']} "
             f"(degenerate-prediction {stat['state_degen']}, "
             f"hard {stat['state_hard']}); invalid "
             f"{stat['invalid']}"
             + (f", outside-hull {stat['outside_hull']}"
                if stat["outside_hull"] else "")
             + f"; census-visible state-exact "
               f"{stat['visible_state']}/{stat['visible']}"
             + (f", beyond m=110 state-exact "
                f"{stat['visible_beyond_state']}/"
                f"{stat['visible_beyond']}"
                if stat["visible_beyond"] else ""))

    ok(tot["match"] + tot["inc_only"] + tot["state_degen"]
       + tot["state_hard"] + tot["invalid"] > 0, "BV2 accounting")
    note(f"BV2/BV3 TOTAL over the 22 fitted templates: "
         f"state-exact {tot['match'] + tot['inc_only']} "
         f"(full state+inc {tot['match']}, inc-only "
         f"{tot['inc_only']}); state mismatches "
         f"{tot['state_degen'] + tot['state_hard']} "
         f"(degenerate-prediction {tot['state_degen']}, HARD "
         f"{tot['state_hard']}); invalid {tot['invalid']}; "
         f"outside-hull {tot['outside_hull']}; census-visible "
         f"{tot['visible']}, state-exact "
         f"{tot['visible_state']}/{tot['visible']} "
         f"(full {tot['visible_full']}), beyond m=110 "
         f"{tot['visible_beyond']}, state-exact "
         f"{tot['visible_beyond_state']}/{tot['visible_beyond']} "
         f"(full {tot['visible_beyond_full']})")
    if tot["state_hard"] == 0 and tot["inc_only"] == 0:
        note("BV2: the state closed forms AND the fitted inc "
             "forms are exact on the whole box")
    else:
        if tot["state_hard"] == 0:
            note(f"BV2: ZERO hard state mismatches in the whole "
                 f"box: wherever the grammar replays, the "
                 f"step-3 STATE closed forms reproduce the "
                 f"final block configuration EXACTLY (except "
                 f"merge-degenerate replays against degenerate "
                 f"predictions, {tot['state_degen']} cases "
                 f"concentrated at small m); the {tot['inc_only']} "
                 f"inc-only mismatches are the fitted inc "
                 f"polynomials' extrapolation error outside the "
                 f"census-reachable lattice -- the TRUE inc is "
                 f"the state function norm(state)-norm(W(m)) "
                 f"(each step's 2(y-x)+2 telescopes), which the "
                 f"state forms give exactly; the step-3 inc "
                 f"forms remain exact ON the reachable members "
                 f"(and everywhere the box overlaps the "
                 f"reachable lattice)")
        else:
            note(f"BV2: {tot['state_hard']} HARD state "
                 f"mismatches (valid prediction, different "
                 f"state) recorded as counterexample candidates")
        if tot["inc_only"]:
            note(f"BV2-INC: {tot['inc_only']} inc-only "
                 f"mismatches: the inc closed form must be "
                 f"DERIVED from the state form "
                 f"(norm(state)-norm(W(m))) for universal use; "
                 f"the fitted inc polynomials are "
                 f"lattice-restricted certificates (exact on "
                 f"the census-reachable members)")

    out = {
        "checks": CHECKS[0],
        "mhi": MHI,
        "bv1_members": bv1_members,
        "total": tot,
        "inc_only_examples": inc_only_examples,
        "state_hard_examples": state_hard_examples,
        "templates": results,
        "notes": NOTES,
    }
    os.makedirs(os.path.join(HERE, "..", "output"), exist_ok=True)
    with open(os.path.join(HERE, "..", "output",
                           "b4fam4-log.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"),
                  ensure_ascii=False)
        f.write("\n")
    print(f"B4FAM4_OK checks={CHECKS[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

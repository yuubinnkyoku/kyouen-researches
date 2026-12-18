#!/usr/bin/env python3
"""Lemma E2 verification + full edge-channel case attribution (fast lane addendum-5).

Hand-derived case theory for EDGE configs (2 vertical pairs + single) in
W=2 mod 4 classes (all spans/ranges as in a4_lib.subset_spans):

  Lemma W2y (universal, elementary): in a w2 class every in-zone config
  (span <= W+6) has span = range_y strictly > range_x, and range_y = 2 mod 4.
  [span in {W,W+2,W+4,W+6} = 2 mod 4; range_x = 0 mod 4 (K2623 Lemma 0).]

  Cases for edge configs (rungs p,q heights hp,hq; single (sx,sy);
  b=|sy|; container (c,H) iff rung intervals nest, else CROSS):
   D  CONTAIN + deep (b > H):      span_rot = b+H+|sx-c|, delta = |sx-c|   [Lemma E2]
   S0 CONTAIN + shallow + box-in:  span_rot = 2H,          delta = 0
   S+ CONTAIN + shallow + box-out: span_rot = |sx-c|+b+H,  delta = |sx-c|+b-H
   X  CROSS: span_rot >= |p-q|+hp+hq (pair-only), delta >= |p-q|+hp+hq-span.
  box = [c-H, c+H] in BOTH u and v; single box-inside iff
  c-H <= sx-sy <= c+H and c-H <= sx+sy <= c+H.

  Threat (delta <= 6, span_rot <= W+6) possibilities are therefore FULLY
  parametrized:
   D:  |sx-c| = 4 and b+H <= W+2
   S0: 2H <= W+6 (i.e. 2H in {W, W+4} as 2H = 2 mod 4)
   S+: |sx-c|+b in (H, H+6] and 2H <= W+6
   X:  |p-q|+hp+hq <= span+6 (plus single extension)

This script machine-verifies, on data:
  (A) all in-zone edge configs of w2 classes m <= 20000: case attribution,
      per-case delta formula exact, Lemma W2y (span == R_y).
  (B) seeded random sample of w2 classes in (20000, 200000] and
      (200000, 1000000]: same checks (W from the w2 census files).
  (C) wider zone (span <= W+40) at m <= 20000: existence and out-of-zone
      margins of cases S0, S+, X (case D in-zone already known).
  (D) W=0 mod 4 classes m <= 2000: in-zone edge configs with delta <= 6
      (contrast; w2 restriction is essential).

Output: outputs/a4-edge-e2.json
"""
import sys, os, json, csv, random
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kyouen_lib import spf_sieve, coset_B, min_span
from a4_lib import complete_inzone, subset_spans, structure

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "outputs")


def edge_case(S):
    """Return (case_key, params) for an edge config; params has c,H,p2,h2,sx,sy,a,b."""
    pts = [(int(p[0]), int(p[1])) for p in S]
    byx = {}
    for (x, y) in pts:
        byx.setdefault(x, []).append(y)
    pairx = sorted(x for x, v in byx.items() if len(v) == 2 and v[0] == -v[1])
    singx = [x for x, v in byx.items() if len(v) == 1]
    p, q = pairx
    hp = abs(byx[p][0])
    hq = abs(byx[q][0])
    sx, sy = singx[0], byx[singx[0]][0]
    if p - hp >= q - hq and p + hp <= q + hq:
        c, H, p2, h2 = q, hq, p, hp
    elif q - hq >= p - hp and q + hq <= p + hp:
        c, H, p2, h2 = p, hp, q, hq
    else:
        return "X", dict(p=p, q=q, hp=hp, hq=hq, sx=sx, sy=sy)
    b = abs(sy)
    box = (c - H <= sx - sy <= c + H) and (c - H <= sx + sy <= c + H)
    if b > H:
        case = "D"
    else:
        case = "S0" if box else "S+"
    return case, dict(c=c, H=H, p2=p2, h2=h2, sx=sx, sy=sy, a=sx - c, b=b, box=box)


def run_class(m, W, spf, zone, results, collect_wide=None):
    B = coset_B(m, spf)
    if len(B) < 5:
        return
    for S in complete_inzone(B, W + zone):
        if structure(S, m) != "edge":
            continue
        sp, srot, rx, ry = subset_spans(S)
        delta = srot - sp
        case, pr = edge_case(S)
        rec = dict(m=m, W=W, span=sp, srot=srot, delta=delta, case=case,
                   rx=rx, ry=ry, S=[list(p) for p in S], pr=pr)
        results.append(rec)
        if collect_wide is not None and zone > 6:
            collect_wide.append(rec)


def main():
    rnd = random.Random(20261218)
    out = {}
    spf20 = spf_sieve(20002)

    # ---------- (A) in-zone, w2 classes m <= 20000 ----------
    rows = []
    with open(os.path.join(OUTDIR, "census-w2-20000.csv")) as f:
        for d in csv.DictReader(f):
            m = int(d["m"])
            if m <= 20000:
                rows.append((m, int(d["W"])))
    resA = []
    for (m, W) in sorted(rows):
        if m % 2 == 0:
            continue
        run_class(m, W, spf20, 6, resA)
    checksA = Counter()
    bad = []
    for r in resA:
        checksA["n"] += 1
        checksA["case_" + r["case"]] += 1
        if r["span"] != r["ry"]:
            bad.append(("W2y", r))
        checksA["W2y_span_eq_ry"] += (r["span"] == r["ry"])
        pr = r["pr"]
        if r["case"] == "D":
            ok = r["delta"] == abs(pr["a"])
        elif r["case"] == "S0":
            ok = r["delta"] == 0
        elif r["case"] == "S+":
            ok = r["delta"] == abs(pr["a"]) + pr["b"] - pr["H"]
        else:
            bound = abs(pr["p"] - pr["q"]) + pr["hp"] + pr["hq"]
            ok = r["srot"] >= bound
            if ok:
                checksA["X_bound_tight_eq"] += (r["srot"] == bound)
        checksA["formula_ok_" + r["case"]] += ok
        if not ok:
            bad.append(("formula", r))
    out["A_20k_inzone"] = dict(total=len(resA), checks=dict(checksA),
                                bad=[(t, r["m"], r["S"]) for (t, r) in bad[:8]],
                                n_bad=len(bad))

    # ---------- (B) sample beyond 20k ----------
    def sample(path, lo, hi, n):
        cls = []
        with open(os.path.join(OUTDIR, path)) as f:
            for line in f:
                d = json.loads(line)
                if lo < d["m"] <= hi:
                    cls.append((d["m"], d["W"]))
        return rnd.sample(cls, min(n, len(cls)))

    spfB = spf_sieve(1000002)
    resB = []
    for (m, W) in sample("a4-w2-200000.jsonl", 20000, 200000, 40) + \
                  sample("a4-w2-1000000.jsonl", 200000, 1000000, 20):
        run_class(m, W, spfB, 6, resB)
    checksB = Counter()
    badB = []
    for r in resB:
        checksB["n"] += 1
        checksB["case_" + r["case"]] += 1
        checksB["W2y_span_eq_ry"] += (r["span"] == r["ry"])
        pr = r["pr"]
        if r["case"] == "D":
            ok = r["delta"] == abs(pr["a"])
        elif r["case"] == "S0":
            ok = r["delta"] == 0
        elif r["case"] == "S+":
            ok = r["delta"] == abs(pr["a"]) + pr["b"] - pr["H"]
        else:
            ok = r["srot"] >= abs(pr["p"] - pr["q"]) + pr["hp"] + pr["hq"]
        checksB["formula_ok_" + r["case"]] += ok
        if r["span"] != r["ry"] or not ok:
            badB.append((r["m"], r["S"]))
    out["B_sample_inzone"] = dict(total=len(resB), checks=dict(checksB),
                                  n_bad=len(badB), bad=badB[:8])

    # ---------- (C) wide zone (W+40) at 20k: cases S0/S+/X existence ----------
    resC = []
    for (m, W) in sorted(rows):
        if m % 2 == 0:
            continue
        run_class(m, W, spf20, 40, resC)
    wide = Counter()
    margins = {}
    for r in resC:
        wide["n"] += 1
        wide["case_" + r["case"]] += 1
        key = r["case"]
        mg = r["span"] - r["W"]
        if key not in margins or mg < margins[key][0]:
            margins[key] = (mg, r["m"], r["S"], r["delta"])
    out["C_20k_wide40"] = dict(total=len(resC), cases=dict(wide),
                               min_margin_by_case={k: list(v) for k, v in margins.items()})

    # ---------- (D) W=0 mod 4 classes m <= 2000 ----------
    resD = []
    n0 = 0
    for m in range(5, 2001, 2):
        B = coset_B(m, spf20)
        if len(B) < 5:
            continue
        W = min_span(sorted(B))
        if W % 4 != 0:
            continue
        n0 += 1
        for S in complete_inzone(B, W + 6):
            if structure(S, m) != "edge":
                continue
            sp, srot, rx, ry = subset_spans(S)
            if srot - sp <= 6:
                case, pr = edge_case(S)
                resD.append(dict(m=m, W=W, span=sp, delta=srot - sp, case=case,
                                 S=[list(p) for p in S]))
    out["D_w0_contrast"] = dict(n_classes=n0, n_inzone_edge_delta6=len(resD),
                                examples=resD[:12])

    # ---------- (E) formula verification across ALL classes m <= 2000 ----------
    # S+ span_rot = |a|+b+H, S0 span_rot = 2H, X span_rot >= |p-q|+hp+hq,
    # D with |a|=4 has delta=4. (S+/S0/X configs exist mostly in W=0 classes;
    # the w2-only delta formulas follow from span=range_y = Lemma W2y.)
    resE = []
    statsE = Counter()
    for m in range(5, 2001, 2):
        B = coset_B(m, spf20)
        if len(B) < 5:
            continue
        W = min_span(sorted(B))
        for S in complete_inzone(B, W + 40):
            if structure(S, m) != "edge":
                continue
            sp, srot, rx, ry = subset_spans(S)
            case, pr = edge_case(S)
            statsE["n_" + case] += 1
            if case == "S+":
                if srot == abs(pr["a"]) + pr["b"] + pr["H"]:
                    statsE["Splus_srot_ok"] += 1
                else:
                    statsE["Splus_srot_bad"] += 1
                    resE.append(("S+", m, S))
            elif case == "S0":
                if srot == 2 * pr["H"]:
                    statsE["S0_srot_ok"] += 1
                else:
                    statsE["S0_srot_bad"] += 1
                    resE.append(("S0", m, S))
            elif case == "X":
                bound = abs(pr["p"] - pr["q"]) + pr["hp"] + pr["hq"]
                statsE["X_bound_ok"] += (srot >= bound)
                statsE["X_bound_eq"] += (srot == bound)
                if srot < bound:
                    resE.append(("X", m, S))
            else:  # D
                if sp == ry:
                    statsE["D_span_eq_ry"] += 1
                    if srot - sp == abs(pr["a"]):
                        statsE["D_delta_ok"] += 1
                    else:
                        statsE["D_delta_bad"] += 1
                        resE.append(("D", m, S))
                    if abs(pr["a"]) == 4:
                        statsE["D_adjacent4"] += 1
                        statsE["D_adjacent4_delta4"] += (srot - sp == 4)
                else:
                    statsE["D_span_ne_ry"] += 1
    out["E_allclass_formulas"] = dict(checks=dict(statsE), n_bad=len(resE),
                                      bad=resE[:8])

    with open(os.path.join(OUTDIR, "a4-edge-e2.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:4000])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
caps-wmono-20261229 verifier (candidate K8093, fast lane).

d* w-monotonicity as a UNIVERSAL theorem (upgrade of K8092 finite observation).

Setup: I_d(t,w) = G(M) with M = t(w-1), where (v := M-d+1 >= t)
  G(M) = 2*[C(M,t) - C(v,t)] - (t-1)C(v,t-1) - 2d - t + 3
  D_r(v) = 2*[C(v+d-1,r) - C(v,r)] - (t-1)C(v,r-1)
  Delta1 = D_{t-1}(v) = G(M+1) - G(M)  (step identity)

Lemma L (universal, exact):
  (t-1)*D_t(v) = 2*sum_{j=v}^{v+d-2} C(j,t-2)*(j-v) + (v-t+2)*D_{t-1}(v)

Theorem D (dichotomy, universal, hand proof by cases):
  Delta1 > 0  =>  G(M) >= 0.
  Cases: d=2 vacuous (Delta1 = (3-t)C(M-1,t-2) <= 0);
         (t,d)=(3,3) direct: H(v) = v^2+v-6 >= 6;
         t=3,d>=4 and t>=4,d>=3 via Lemma L lower bound
           (t-1)*D_t(v) >= 2(d-2)C(v+1,t-2) + 2 >= (t-1)(2d+t-3).

Theorem S (universal): G(M) < 0 => G(M+1) < 0.
  (If Delta1 > 0 then Theorem D contradicts G(M) < 0; so Delta1 <= 0.)

Corollary W (universal): d*(t,w) is non-decreasing in w
  (I_d(t,w) = G(t(w-1)); apply Theorem S t times; K8092 Theorem U).

Conjecture T (finite evidence only, NOT proved): d* non-decreasing in t.

All gates fail-closed.
"""

import json
import sys
from math import comb

OUT_PATH = "output/wmono_verification.json"


def G(M, t, d):
    v = M - d + 1
    if v < t:
        return None
    return 2 * (comb(M, t) - comb(v, t)) - (t - 1) * comb(v, t - 1) - 2 * d - t + 3


def D_r(v, t, d, r):
    if v < t or r < 1:
        return None
    return 2 * (comb(v + d - 1, r) - comb(v, r)) - (t - 1) * comb(v, r - 1)


def Delta1(M, t, d):
    """Step G(M+1)-G(M), two equivalent closed forms."""
    v = M - d + 1
    if v < t:
        return None
    form1 = 2 * sum(comb(M - k, t - 2) for k in range(1, d)) - (t - 1) * comb(v, t - 2)
    form2 = 2 * (comb(M, t - 1) - comb(v, t - 1)) - (t - 1) * comb(v, t - 2)
    assert form1 == form2
    return form1


def I_d(t, w, d):
    N = t * (w - 1)
    if d < 1 or N - d + 1 < t:
        return None
    return 2 * sum(comb(N - k, t - 1) for k in range(1, d)) - (t - 1) * comb(N - d + 1, t - 1) - 2 * d - t + 3


def dstar(t, w):
    d = 1
    while d + 1 <= w and I_d(t, w, d + 1) is not None and I_d(t, w, d + 1) < 0:
        d += 1
    return d


gates = {}


def gate(name, ok, detail=None):
    gates[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + ("" if detail is None else " :: " + str(detail)))
    return ok


def main():
    all_ok = True
    report = {}

    # ---- W1: Lemma L exact identity
    bad = 0; pts = 0
    for t in range(3, 21):
        for d in range(2, 16):
            for v in range(t, t + 60):
                lhs = (t - 1) * D_r(v, t, d, t)
                rhs = 2 * sum(comb(j, t - 2) * (j - v) for j in range(v, v + d - 1)) + (v - t + 2) * D_r(v, t, d, t - 1)
                pts += 1
                if lhs != rhs:
                    bad += 1
    all_ok &= gate("W1_lemmaL_identity", bad == 0, {"points": pts, "bad": bad})
    report["W1"] = {"points": pts, "bad": bad}

    # ---- W2: step identity G(M+1)-G(M) == Delta1 (both forms)
    bad = 0; pts = 0
    for t in range(3, 21):
        for d in range(2, 16):
            Mmin = t + d - 1
            for M in range(Mmin, Mmin + 60):
                g0 = G(M, t, d); g1 = G(M + 1, t, d); dl = Delta1(M, t, d)
                pts += 1
                if g1 - g0 != dl:
                    bad += 1
    all_ok &= gate("W2_step_identity", bad == 0, {"points": pts, "bad": bad})
    report["W2"] = {"points": pts, "bad": bad}

    # ---- W3: dichotomy Delta1 > 0 => G >= 0 (finite check of Theorem D)
    bad = 0; pts = 0
    for t in range(3, 26):
        for d in range(2, 26):
            Mmin = t + d - 1
            for M in range(Mmin, Mmin + 400):
                dl = Delta1(M, t, d)
                if dl is not None and dl > 0:
                    pts += 1
                    if G(M, t, d) < 0:
                        bad += 1
    all_ok &= gate("W3_dichotomy", bad == 0, {"points": pts, "bad": bad})
    report["W3"] = {"points": pts, "bad": bad}

    # ---- W4: Theorem S: G(M) < 0 => G(M+1) < 0
    bad = 0; pts = 0
    for t in range(3, 26):
        for d in range(2, 26):
            Mmin = t + d - 1
            for M in range(Mmin, Mmin + 400):
                g0 = G(M, t, d)
                if g0 is not None and g0 < 0:
                    pts += 1
                    if G(M + 1, t, d) >= 0:
                        bad += 1
    all_ok &= gate("W4_theoremS", bad == 0, {"points": pts, "bad": bad})
    report["W4"] = {"points": pts, "bad": bad}

    # ---- W5: proof case checks
    # (a) d=2: Delta1 = (3-t)C(M-1,t-2) <= 0 for all t >= 3
    bad_a = 0; pts_a = 0
    for t in range(3, 45):
        for M in range(t + 1, t + 200):
            dl = Delta1(M, t, 2)
            pts_a += 1
            if dl > 0:
                bad_a += 1
    # (b) (t,d)=(3,3): H(v) = v^2+v-6 >= 6 for v >= 3, and Delta1 = 2v+2
    bad_b = 0; pts_b = 0
    for v in range(3, 200):
        pts_b += 1
        if G(v + 2, 3, 3) != v * v + v - 6 or v * v + v - 6 < 6:
            bad_b += 1
        if Delta1(v + 2, 3, 3) != 2 * v + 2:
            bad_b += 1
    # (c) bound inequality 2(d-2)C(v+1,t-2)+2 >= (t-1)(2d+t-3) in regimes (t=3,d>=4), (t>=4,d>=3)
    bad_c = 0; pts_c = 0
    for t in range(3, 45):
        for d in range(2, 45):
            in_regime = (t == 3 and d >= 4) or (t >= 4 and d >= 3)
            if not in_regime:
                continue
            for v in range(t, t + 60):
                pts_c += 1
                if 2 * (d - 2) * comb(v + 1, t - 2) + 2 < (t - 1) * (2 * d + t - 3):
                    bad_c += 1
    all_ok &= gate("W5_proof_cases", bad_a == 0 and bad_b == 0 and bad_c == 0,
                   {"d2_pts": pts_a, "d2_bad": bad_a, "t3d3_pts": pts_b, "t3d3_bad": bad_b,
                    "bound_pts": pts_c, "bound_bad": bad_c})
    report["W5"] = {"d2_bad": bad_a, "t3d3_bad": bad_b, "bound_bad": bad_c}

    # ---- W6: step-t implication I_d(t,w) < 0 => I_d(t,w+1) < 0 (the w-step used by Corollary W)
    bad = 0; pts = 0
    for t in range(3, 41):
        for w in range(3, 26):
            for d in range(2, w + 1):
                a = I_d(t, w, d); b = I_d(t, w + 1, d)
                if a is None or b is None:
                    continue
                if a < 0:
                    pts += 1
                    if b >= 0:
                        bad += 1
    all_ok &= gate("W6_step_t_implication", bad == 0, {"points": pts, "bad": bad})
    report["W6"] = {"points": pts, "bad": bad}

    # ---- W7: d* non-decreasing in w, directly (finite check of Corollary W)
    bad = 0; pts = 0
    for t in range(3, 41):
        for w in range(3, 30):
            pts += 1
            if dstar(t, w + 1) < dstar(t, w):
                bad += 1
    all_ok &= gate("W7_dstar_w_monotone", bad == 0, {"points": pts, "bad": bad})
    report["W7"] = {"points": pts, "bad": bad}

    # ---- W8: Conjecture T finite evidence: I_d(t,w) < 0 => I_d(t+1,w) < 0 (NOT proved)
    bad = 0; pts = 0
    for t in range(3, 40):
        for w in range(3, 26):
            for d in range(2, w + 1):
                a = I_d(t, w, d); b = I_d(t + 1, w, d)
                if a is None or b is None:
                    continue
                if a < 0:
                    pts += 1
                    if b >= 0:
                        bad += 1
    all_ok &= gate("W8_conjectureT_evidence", bad == 0, {"points": pts, "bad": bad})
    report["W8"] = {"points": pts, "bad": bad, "note": "conjecture, finite evidence only"}

    # ---- W9: K8092 regression: d* values agree with K8092 U6 table on overlap (recompute)
    bad = 0; pts = 0
    for t in range(3, 31):
        for w in range(3, 16):
            pts += 1
            # K8092 definition: max{d <= w : B1(0) < Phi(d)}
            N = t * (w - 1)
            def Phi(d):
                if N - d + 1 < t: return None
                return 2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)
            B10 = 2 * comb(N, t) - 2 * (w - 1)
            ds = 1
            while ds + 1 <= w and Phi(ds + 1) is not None and B10 < Phi(ds + 1):
                ds += 1
            if ds != dstar(t, w):
                bad += 1
    all_ok &= gate("W9_k8092_regression", bad == 0, {"points": pts, "bad": bad})
    report["W9"] = {"points": pts, "bad": bad}

    all_pass = all_ok
    out = {"kit": "caps-wmono-20261229",
           "candidate_k": "K8093",
           "all_pass": all_pass,
           "gates": gates,
           "report": report}
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print("ALL PASS" if all_pass else "SOME GATE FAILED")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()

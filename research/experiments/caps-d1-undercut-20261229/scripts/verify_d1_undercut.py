#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
caps-d1-undercut-20261229 verifier (candidate K8092, fast lane).

d=1 chain undercut structure (general cross-divisor existence side):
  (1) Lemma I_d (universal): B1(0) - Phi(d) = 2*sum_{k=1}^{d-1} C(N-k, t-1)
      - (t-1)C(N-d+1, t-1) - 2d - t + 3      (d in [1, w])
  (2) Theorem U (universal): I_{d+1} - I_d = 2C(N-d, t-1) + (t-1)C(N-d, t-2) - 2
      >= (t-1)^2 >= 4 > 0, so I_d is strictly increasing in d and there is a
      single undercut boundary d*(t,w) := max{d <= w : B1(0) < Phi(d)} >= 2
      (I_2 = (3-t)C(N-1,t-1) - t - 1 < 0 for all t >= 3).
      The d=1 chain undercuts exactly the spine levels 2..d*.
  (3) d* >= 3 map == K8091 Lemma I2 (t >= 7, or t=6 & w >= 4) - regression.
  (4) d* table (finite observation): non-decreasing in t and w on the scan grid;
      d* >= 4 region recorded (w=3 starts at t=15, etc.).
  (5) n_d consistency (K8090 j-form): intrusion below Phi(d) <=> n_d <= t-1
      <=> I_d < 0 <=> d <= d*.

Engine conventions (K8069/K8086/K8090/K8091, identical).

All gates fail-closed: any mismatch sets all_pass = False and exits nonzero.
"""

import json
import sys

from math import comb

OUT_PATH = "output/d1_undercut_verification.json"

# ---------------- engine ----------------

def N_of(t, w):
    return t * (w - 1)


def Phi(d, t, w):
    N = N_of(t, w)
    if N - d + 1 < t:
        return None
    return (2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1)
            - 2 * (w - d) + (t - 1))


def B1_0(t, w):
    N = N_of(t, w)
    return 2 * comb(N, t) - 2 * (w - 1)


def I_d(t, w, d):
    """Lemma I_d closed form: B1(0) - Phi(d)."""
    N = N_of(t, w)
    if d < 1 or N - d + 1 < t:
        return None
    return (2 * sum(comb(N - k, t - 1) for k in range(1, d))
            - (t - 1) * comb(N - d + 1, t - 1) - 2 * d - t + 3)


def I_step(t, w, d):
    """Theorem U step: I_{d+1} - I_d closed form (requires d+1 <= w valid)."""
    N = N_of(t, w)
    if d < 1 or d + 1 > w or N - (d + 1) + 1 < t:
        return None
    return 2 * comb(N - d, t - 1) + (t - 1) * comb(N - d, t - 2) - 2


def step_s(t, w):
    N = N_of(t, w)
    return comb(N, t - 1) + 1


def dstar(t, w):
    """Single undercut boundary (Theorem U)."""
    d = 1
    while d + 1 <= w and Phi(d + 1, t, w) is not None and B1_0(t, w) < Phi(d + 1, t, w):
        d += 1
    return d


# ---------------- gates ----------------

gates = {}


def gate(name, ok, detail=None):
    gates[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + ("" if detail is None else " :: " + str(detail)))
    return ok


def main():
    all_ok = True
    report = {}

    # ---- U1: Lemma I_d identity vs engine (wide grid, all valid d)
    bad = 0
    pts = 0
    for q in range(4, 25):
        t = q - 1
        for w in range(3, 13):
            for d in range(1, w + 1):
                P = Phi(d, t, w)
                if P is None:
                    break
                pts += 1
                if I_d(t, w, d) != B1_0(t, w) - P:
                    bad += 1
    all_ok &= gate("U1_lemma_Id_identity", bad == 0, {"points": pts, "bad": bad})
    report["U1"] = {"points": pts, "bad": bad}

    # ---- U2: Theorem U step identity + strict positivity + (t-1)^2 bound
    bad = 0
    lb_bad = 0
    pts = 0
    for q in range(4, 25):
        t = q - 1
        for w in range(3, 13):
            for d in range(1, w):
                step = I_step(t, w, d)
                if step is None:
                    continue
                pts += 1
                if I_d(t, w, d + 1) - I_d(t, w, d) != step:
                    bad += 1
                if step <= 0 or step < (t - 1) ** 2:
                    lb_bad += 1
    all_ok &= gate("U2_theoremU_step", bad == 0 and lb_bad == 0,
                   {"points": pts, "bad": bad, "lb_bad": lb_bad})
    report["U2"] = {"points": pts, "bad": bad, "lb_bad": lb_bad}

    # ---- U3: d* >= 2 universal (I_2 < 0) + I_2 closed form
    bad = 0
    pts = 0
    for q in range(4, 45):
        t = q - 1
        for w in range(3, 26):
            pts += 1
            I2 = I_d(t, w, 2)
            cf = (3 - t) * comb(N_of(t, w) - 1, t - 1) - t - 1
            if I2 != cf or I2 >= 0:
                bad += 1
    all_ok &= gate("U3_dstar_ge2_universal", bad == 0, {"points": pts, "bad": bad})
    report["U3"] = {"points": pts, "bad": bad}

    # ---- U4: d* consistency: I_d < 0 for d <= d*, >= 0 for d* < d <= w
    bad = 0
    pts = 0
    for q in range(4, 25):
        t = q - 1
        for w in range(3, 13):
            ds = dstar(t, w)
            for d in range(1, w + 1):
                P = Phi(d, t, w)
                if P is None:
                    break
                pts += 1
                if d <= ds and not (B1_0(t, w) < P):
                    bad += 1
                if d > ds and B1_0(t, w) < P:
                    bad += 1
    all_ok &= gate("U4_dstar_boundary", bad == 0, {"points": pts, "bad": bad})
    report["U4"] = {"points": pts, "bad": bad}

    # ---- U5: d* >= 3 map == K8091 Lemma I2 (regression)
    bad = 0
    pts = 0
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 26):
            if Phi(3, t, w) is None:
                continue
            pts += 1
            pred = (t >= 7) or (t == 6 and w >= 4)
            if (dstar(t, w) >= 3) != pred:
                bad += 1
    all_ok &= gate("U5_dstar3_map_k8091", bad == 0, {"points": pts, "bad": bad})
    report["U5"] = {"points": pts, "bad": bad}

    # ---- U6: d* table + monotonicity in (t, w) (finite observation)
    T_MAX, W_MAX = 30, 15
    table = {}
    mono_bad = 0
    for t in range(3, T_MAX + 1):
        for w in range(3, W_MAX + 1):
            if Phi(1, t, w) is None:
                continue
            table[f"{t},{w}"] = dstar(t, w)
    for t in range(3, T_MAX):
        for w in range(3, W_MAX + 1):
            if f"{t},{w}" in table and f"{t + 1},{w}" in table:
                if table[f"{t + 1},{w}"] < table[f"{t},{w}"]:
                    mono_bad += 1
    for t in range(3, T_MAX + 1):
        for w in range(3, W_MAX):
            if f"{t},{w}" in table and f"{t},{w + 1}" in table:
                if table[f"{t},{w + 1}"] < table[f"{t},{w}"]:
                    mono_bad += 1
    # d* >= 4 region at w = 3 (finite): first t
    first_t_w3 = min((t for t in range(3, T_MAX + 1) if table.get(f"{t},3", 0) >= 4), default=None)
    all_ok &= gate("U6_dstar_table_monotone", mono_bad == 0,
                   {"grid": f"t=3..{T_MAX}, w=3..{W_MAX}", "mono_bad": mono_bad,
                    "first_dstar4_at_w3": first_t_w3})
    report["U6"] = {"grid": f"t=3..{T_MAX}, w=3..{W_MAX}", "mono_bad": mono_bad,
                    "first_dstar4_at_w3": first_t_w3,
                    "dstar_table": table}

    # ---- U7: n_d consistency (K8090 j-form): intrusion <=> n_d <= t-1 <=> d <= d*
    bad = 0
    pts = 0
    for q in range(4, 25):
        t = q - 1
        for w in range(3, 13):
            s = step_s(t, w)
            P1 = Phi(1, t, w)
            ds = dstar(t, w)
            for d in range(2, w + 1):
                P = Phi(d, t, w)
                if P is None:
                    break
                G = P1 - P
                n_d = sum(1 for j in range(t) if j * s < G)
                pts += 1
                if (n_d <= t - 1) != (d <= ds):
                    bad += 1
    all_ok &= gate("U7_n_d_consistency", bad == 0, {"points": pts, "bad": bad})
    report["U7"] = {"points": pts, "bad": bad}

    all_pass = all_ok
    out = {"kit": "caps-d1-undercut-20261229",
           "candidate_k": "K8092",
           "all_pass": all_pass,
           "gates": gates,
           "report": report}
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print("ALL PASS" if all_pass else "SOME GATE FAILED")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()

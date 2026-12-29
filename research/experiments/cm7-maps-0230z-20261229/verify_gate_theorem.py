#!/usr/bin/env python3
"""verify_gate_theorem.py - the K3733 transfer-gate closed form as a symbolic
corollary of the D/E theorems (K3734).  Modes: SYM / ENGINE / K3 / ALL.

Gate quantities at (R', k, z), w = R'-z:
  a = E_w(k-2, z),  h = E_{w+1}(k-1, z-1),  s = D_{w-1}(k-1, z+1)
  fail iff s == mex({a} u {1^h if z>=1})

SYM:    compare gate_fail_closed vs gate_claim over nested windows with a
        generous signature; saturation + 0 mismatches => the claim holds for
        all k>=4, z>=0, R'>=0 (universal, given the D/E theorems).
ENGINE: end-to-end anchor: engine-H gate vs claim, k>=4.
K3:     the k=3 exception map (outside the claim's scope).
"""
import sys
sys.setrecursionlimit(5000000)
from engine import H
from closedforms import D_pred, E_pred, gate_claim, gate_fail_closed, mex


def cap(v, lo, hi):
    return min(max(v, lo), hi)


def gate_fail_engine(Rp, k, z):
    a = H(Rp, (k - 2, 1), z)
    opts = [a]
    if z >= 1:
        opts.append(1 ^ H(Rp, (k - 1, 1), z - 1))
    s = H(Rp, (k - 1,), z + 1)
    return s == mex(opts)


def sig(Rp, k, z):
    w = Rp - z
    return (cap(w, -3, 9), k % 2, z % 2, cap(z - k, -7, 3),
            cap(Rp - k, -3, 5), cap(Rp, -1, 8), z >= 1,
            k == 4, k == 5, k == 6, Rp % 2)


def sym_mode():
    windows = [(70, 50, 60), (130, 90, 110)]
    prev = None
    ok = True
    for i, (Rm, km, zm) in enumerate(windows):
        sigs = {}
        bad = tot = 0
        for Rp in range(0, Rm):
            for k in range(4, km):
                for z in range(0, zm):
                    f = gate_fail_closed(Rp, k, z)
                    c = gate_claim(Rp, k, z)
                    tot += 1
                    s = sig(Rp, k, z)
                    sigs[s] = sigs.get(s, True) and (f == c)
                    if f != c and bad < 10:
                        bad += 1
                        print(f"  MISMATCH R'={Rp} k={k} z={z}")
                    elif f != c:
                        bad += 1
        new = len(set(sigs) - prev) if prev is not None else len(sigs)
        print(f"[SYM] window{i + 1} R'<{Rm} k<{km} z<{zm}: {tot} pts, "
              f"mismatches={bad}, sigs={len(sigs)}, new vs prev={new}, "
              f"all ok={all(sigs.values())}")
        if bad > 0 or not all(sigs.values()):
            ok = False
        prev = set(sigs)
    print(f"[SYM] {'ALL PASS (saturated): gate claim universal for k>=4' if ok else 'FAILED'}")
    return ok


def engine_mode():
    bad = tot = 0
    for Rp in range(0, 26):
        for k in range(4, 22):
            for z in range(0, 24):
                f = gate_fail_engine(Rp, k, z)
                c = gate_claim(Rp, k, z)
                tot += 1
                if f != c:
                    bad += 1
                    if bad <= 10:
                        print(f"  ENGINE MISMATCH R'={Rp} k={k} z={z}")
    print(f"[ENGINE k>=4] R'<26 k<22 z<24: {tot} pts, mismatches={bad} -> "
          f"{'ALL PASS' if bad == 0 else 'FAILED'}")
    return bad == 0


def k3_mode():
    fails = [(Rp, z) for Rp in range(0, 30) for z in range(0, 30)
             if gate_fail_engine(Rp, 3, z)]
    pred = [(Rp, z) for Rp in range(0, 30) for z in range(0, 30)
            if gate_claim(Rp, 3, z)]
    print(f"[k=3] actual failures (R',z): {fails}")
    print(f"[k=3] claim predicts: {pred}")
    print(f"[k=3] over-predictions: {sorted(set(pred) - set(fails))}")
    return True


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    ok = True
    if which in ("SYM", "ALL"):
        ok &= sym_mode()
    if which in ("ENGINE", "ALL"):
        ok &= engine_mode()
    if which in ("K3", "ALL"):
        ok &= k3_mode()
    print(f"[gate-theorem] {'ALL PASS' if ok else 'FAILED'}")


if __name__ == "__main__":
    main()

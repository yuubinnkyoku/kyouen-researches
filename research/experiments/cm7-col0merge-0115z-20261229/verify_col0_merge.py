#!/usr/bin/env python3
"""verify_col0_merge.py - Verification suite for the col-0 pile-merger theorem
package (K3736, renumbered from candidate K3735 taken by parallel lane). Engine pin 447f639d (mirror engine.py).

CLAIMS:
(C-THM)  [PROVED by R-induction; verified here] For every S>=2, every split
         m+b=S (m>=b>=1), every R<=z:  H(R,(m,b),z) = H(R,(S,),z+1).
(C-FORM) Consequence of C-THM x K3734 Theorem D (saturated branch w<=0):
         for R<=z:  H(R,(m,b),z) = 2*[R odd]  if R < S + [S odd]
                                       S mod 2     if R >= S + [S odd].
         (Independent re-derivation of the D saturated branch on two-pile
          cells; must also agree with K3734 Theorem E on (n,1) rows.)
(E-CONS) Analytic consistency: on (n,1) rows with R<=z, the C x D formula
         equals K3734's Theorem E saturated branch:
         E: R <= n+[n even] -> 2*[R odd]; else [n even].
         (n,1) with n=m, S=m+1: boundaries n+[n even] vs (m+1)+[m+1 odd]
         = m+1+[m even]; value below identical; above (m+1) mod 2 = [m even].
(U-THM)  [PROVED; verified] For every S>=3 split family and R<=z+1, all
         splits of S are mutually uniform at (R,z). (S=2 trivial.)
(W-THM)  [PROVED; verified] At every cell (R,S,z) with delta:=R-z>=2,
         all splits with b>=delta are mutually uniform. (Frontier/T6
         uniform half; deviation half is checked empirically in DEVIATE.)
(TRANS)  [joint with K3733 j>=1 step; verified] Transfer
         H(R,(m,b,1^j),z) = H(R,(k-1,1,1^j),z) (m>=b>=2, k=m+b) holds
         whenever R <= z+2j+1  (lens t=k+2j+z-R: equivalently k <= t+1).
(C-FAIL) Empirical exact map of C outside the certified zone (R>z):
         record per (R,S,z) whether C holds for all splits / fails for
         some / fails for all; compare with band prediction
         (t = S+z-R >= 1  ->  fails for at least one split when R>=z+1)
         and with the certified predicate predC (gate-chain from raw
         single-pile z=0/1 values). Coincidence cells = actual-hold but
         not certified.
(DEVIATE)Empirical: for delta>=2 on band t>=1, splits b=delta-1 deviate
         from the uniform class b>=delta (witness), and class-vs-subclass
         coincidences are censused.
(C3-PROBE) Probe: for triples (a,b,c), a>=b>=c>=2, R<=z:
         H(R,(a,b,c),z) =? H(R,(S,),z+1) with S=a+b+c. Empirical only.

All finite windows on the pinned engine. No universal claim beyond the
proved theorems listed; 11x11 empty board out of scope (UNKNOWN invariant).
"""
import sys
sys.setrecursionlimit(3000000)
from functools import lru_cache
from engine import H


def splits(S):
    return [(S - b, b) for b in range(1, S // 2 + 1)]


def mex(vs):
    s = set(vs)
    g = 0
    while g in s:
        g += 1
    return g


def c_value_formula(R, S):
    """C x K3734-D saturated branch, valid for R<=z (w=R-(z+1)<=-1)."""
    return 2 * (R % 2) if R < S + (S % 2) else S % 2


def e_value_formula(R, n):
    """K3734 Theorem E saturated branch (w<=0), for cross-check."""
    return 2 * (R % 2) if R <= n + (1 - n % 2) else (1 - n % 2)


def mode_C_THEOREM():
    Smax, Rmax, Zmax = 26, 26, 52
    bad = chk = 0
    for S in range(2, Smax + 1):
        for (m, b) in splits(S):
            for z in range(0, Zmax + 1):
                for R in range(0, min(Rmax, z) + 1):
                    chk += 1
                    if H(R, (m, b), z) != H(R, (S,), z + 1):
                        bad += 1
                        if bad <= 10:
                            print(f"  C-BAD R={R} S={S} m={m} b={b} z={z}: "
                                  f"{H(R,(m,b),z)} != {H(R,(S,),z+1)}")
    print(f"[C-THM] S<={Smax} R<={Rmax} z<={Zmax} (R<=z): {chk} cells BAD={bad} -> "
          f"{'ALL PASS' if bad == 0 else 'FAILED'}")


def mode_C_FORM():
    Smax, Rmax, Zmax = 26, 26, 52
    bad = chk = 0
    for S in range(2, Smax + 1):
        for (m, b) in splits(S):
            for z in range(0, Zmax + 1):
                for R in range(0, min(Rmax, z) + 1):
                    chk += 1
                    v = H(R, (m, b), z)
                    if v != c_value_formula(R, S):
                        bad += 1
                        if bad <= 10:
                            print(f"  C-FORM-BAD R={R} S={S} m={m} b={b} z={z}: "
                                  f"engine={v} formula={c_value_formula(R,S)}")
    print(f"[C-FORM] S<={Smax} R<={Rmax} z<={Zmax} (R<=z): {chk} cells BAD={bad} -> "
          f"{'ALL PASS' if bad == 0 else 'FAILED'}")


def mode_E_CONS():
    # analytic identity C x D vs E on (n,1), R<=z  + engine anchor
    nmax, Rmax, Zmax = 26, 26, 52
    bad = chk = 0
    for n in range(1, nmax + 1):
        for z in range(0, Zmax + 1):
            for R in range(0, min(Rmax, z) + 1):
                chk += 1
                cf = c_value_formula(R, n + 1)     # C merges (n,1)->(n+1,)@z+1
                ef = e_value_formula(R, n)
                eng = H(R, (n, 1), z)
                if not (cf == ef == eng):
                    bad += 1
                    if bad <= 10:
                        print(f"  E-CONS-BAD R={R} n={n} z={z}: eng={eng} "
                          f"CxD={cf} E={ef}")
    print(f"[E-CONS] n<={nmax} R<={Rmax} z<={Zmax} (R<=z): {chk} cells "
          f"(engine == CxD == E) BAD={bad} -> {'ALL PASS' if bad == 0 else 'FAILED'}")


def mode_U_THEOREM():
    Smax, Rmax, Zmax = 26, 26, 52
    bad = chk = 0
    for S in range(3, Smax + 1):
        sp = splits(S)
        for z in range(0, Zmax + 1):
            for R in range(0, min(Rmax, z + 1) + 1):
                chk += 1
                vals = {H(R, (m, b), z) for (m, b) in sp}
                if len(vals) > 1:
                    bad += 1
                    if bad <= 10:
                        print(f"  U-BAD R={R} S={S} z={z}: {sorted(vals)}")
    print(f"[U-THM] S<={Smax} R<=z+1<={Rmax}: {chk} cells BAD={bad} -> "
          f"{'ALL PASS' if bad == 0 else 'FAILED'}")


def mode_W_THEOREM():
    Rmax, Zmax, Smax = 30, 40, 34
    bad = chk = vac = 0
    for z in range(0, Zmax + 1):
        for R in range(z + 2, min(Rmax, z + 12) + 1):
            delta = R - z
            for S in range(2 * delta, Smax + 1):
                sp = [(S - b, b) for b in splits(S)[0][1] and range(delta, S // 2 + 1)]
                if len(sp) < 2:
                    vac += 1
                    continue
                chk += 1
                vals = {H(R, (m, b), z) for (m, b) in sp}
                if len(vals) > 1:
                    bad += 1
                    if bad <= 10:
                        print(f"  W-BAD R={R} S={S} z={z} delta={delta}: {sorted(vals)}")
    print(f"[W-THM] R-z in 2..12, S<={Smax}: {chk} class cells BAD={bad} "
          f"(vacuous {vac}) -> {'ALL PASS' if bad == 0 else 'FAILED'}")


def mode_TRANS():
    Rmax, Kmax, Jmax, Zmax = 30, 24, 8, 30
    bad = chk = 0
    for j in range(0, Jmax + 1):
        for k in range(4, Kmax + 1):
            ref = tuple(sorted((k - 1, 1) + (1,) * j, reverse=True))
            for b in range(2, k // 2 + 1):
                m = k - b
                X = tuple(sorted((m, b) + (1,) * j, reverse=True))
                for z in range(0, Zmax + 1):
                    hi = min(Rmax, z + 2 * j + 1)
                    for R in range(0, hi + 1):
                        chk += 1
                        if H(R, X, z) != H(R, ref, z):
                            bad += 1
                            if bad <= 10:
                                print(f"  TRANS-BAD R={R} k={k} m={m} b={b} j={j} z={z}")
    print(f"[TRANS] k<={Kmax} j<={Jmax} z<={Zmax} R<=z+2j+1: {chk} cells BAD={bad} -> "
          f"{'ALL PASS' if bad == 0 else 'FAILED'}")


def gate_fails_raw(Rp, Sp):
    """C-chain gate: 1^H(Rp,(Sp,),0) == mex({H(Rp,(Sp-1,),1)})."""
    if Sp < 2:
        return False
    return (1 ^ H(Rp, (Sp,), 0)) == mex([H(Rp, (Sp - 1,), 1)])


@lru_cache(maxsize=None)
def predC(R, S, z):
    """Certified-hold predicate for C (sufficient condition from the
    option-set identity induction, incl. z=0 gate chain)."""
    if R == 0:
        return True
    if S == 2:
        if z >= 1:
            return predC(R - 1, 2, z - 1)
        return not gate_fails_raw(R - 1, 2)
    if z >= 1:
        return predC(R - 1, S - 1, z) and predC(R - 1, S, z - 1)
    return predC(R - 1, S - 1, 0) and not gate_fails_raw(R - 1, S)


def mode_C_FAIL():
    Rmax, Zmax, Smax = 22, 22, 26
    band_pred_bad = 0
    cert_bad = 0
    coinc = 0
    offband = {}
    chk = 0
    for z in range(0, Zmax + 1):
        for R in range(z + 1, Rmax + 1):
            for S in range(2, Smax + 1):
                sp = splits(S)
                holds = all(H(R, (m, b), z) == H(R, (S,), z + 1) for (m, b) in sp)
                fails_all = all(H(R, (m, b), z) != H(R, (S,), z + 1) for (m, b) in sp)
                t = S + z - R
                chk += 1
                # band prediction: t>=1 and R>=z+1  ->  C fails (some split)
                if t >= 1 and R >= z + 1 and holds:
                    band_pred_bad += 1
                    if band_pred_bad <= 10:
                        print(f"  C-FAIL-BANDVIOLATION R={R} S={S} z={z} t={t}: C holds")
                # certified predicate must imply actual hold
                pc = predC(R, S, z)
                if pc and not holds:
                    cert_bad += 1
                    if cert_bad <= 10:
                        print(f"  C-FAIL-CERTVIOLATION R={R} S={S} z={z} t={t}")
                if (not pc) and holds:
                    coinc += 1
                if t <= 0:
                    offband[(R - z, S)] = (holds, fails_all)
    print(f"[C-FAIL] R<={Rmax} z<={Zmax} S<={Smax} (R>z): {chk} cells")
    print(f"  band (t>=1) violations: {band_pred_bad} (expect 0)")
    print(f"  certified-but-actually-fails: {cert_bad} (expect 0)")
    print(f"  coincidence (holds but not certified): {coinc}")
    ob = sorted(offband.items())
    print(f"  off-band (t<=0) sample map (dw=R-z,S)->(holds,failsAll): {ob[:24]}")


def mode_DEVIATE():
    Rmax, Zmax, Smax = 30, 34, 30
    dev0 = 0
    chk = 0
    coinc_sub = 0
    for z in range(0, Zmax + 1):
        for R in range(z + 2, min(Rmax, z + 10) + 1):
            delta = R - z
            for S in range(2 * delta, Smax + 1):
                cls = [(S - b, b) for b in range(delta, S // 2 + 1)]
                sub = [(S - b, b) for b in range(1, delta)]
                if not cls or not sub:
                    continue
                chk += 1
                cvals = {H(R, (m, b), z) for (m, b) in cls}
                cv = next(iter(cvals))
                devs = [(m, b) for (m, b) in sub if H(R, (m, b), z) != cv]
                if devs:
                    dev0 += 1
                else:
                    coinc_sub += 1
                    if coinc_sub <= 8:
                        print(f"  DEVIATE-COINCIDENCE R={R} S={S} z={z} delta={delta}")
    print(f"[DEVIATE] delta in 2..10, S<={Smax}: {chk} cells; class-deviation "
          f"present {dev0}, subclass-coincides {coinc_sub} -> "
          f"{'frontier exact (no coincidence)' if coinc_sub == 0 else 'COINCIDENCES FOUND'}")


def mode_C3_PROBE():
    amax, Rmax, Zmax = 9, 16, 32
    bad = chk = 0
    for a in range(3, amax + 1):
        for b in range(2, a + 1):
            for c in range(2, b + 1):
                S = a + b + c
                X = (a, b, c)
                for z in range(0, Zmax + 1):
                    for R in range(0, min(Rmax, z) + 1):
                        chk += 1
                        if H(R, X, z) != H(R, (S,), z + 1):
                            bad += 1
                            if bad <= 12:
                                print(f"  C3-BAD R={R} X={X} z={z}: "
                                      f"{H(R,X,z)} != {H(R,(S,),z+1)}")
    print(f"[C3-PROBE] a<={amax} b,c>=2, R<=z<={Zmax}: {chk} cells BAD={bad} -> "
          f"{'HOLDS (empirical)' if bad == 0 else 'FAILS (see samples)'}")


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    modes = [mode_C_THEOREM, mode_C_FORM, mode_E_CONS, mode_U_THEOREM,
             mode_W_THEOREM, mode_TRANS, mode_C_FAIL, mode_DEVIATE, mode_C3_PROBE]
    names = ["C-THM", "C-FORM", "E-CONS", "U-THM", "W-THM", "TRANS",
             "C-FAIL", "DEVIATE", "C3-PROBE"]
    todo = list(zip(names, modes))
    if which != "ALL":
        todo = [(n, f) for (n, f) in todo if n == which]
    for name, f in todo:
        f()
    print("DONE")


if __name__ == "__main__":
    main()

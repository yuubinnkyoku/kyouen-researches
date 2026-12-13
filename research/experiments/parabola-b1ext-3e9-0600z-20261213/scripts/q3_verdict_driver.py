#!/usr/bin/env python3
"""q=3 verdict driver for the two new b1ext (1e9,3e9] moment-survivors.
0600z long lane, 2026-12-13 (post-reset recovery session).

Boards (discovered by the published b1fast_scan_bigint.mjs pin, sha256
4813109f..., chunk sweeps of (1e9,2e9] and (2e9,3e9], calibrated on [4,1e7]):
  k=1663807492  chunk1 survivor, 20th moment-survivor, q2 SURVIVES
                (balanced c=[831903746,831903746], hybrid_q2_cubic.mjs pin
                sha256 39989c33...)
  k=2389840764  chunk2 survivor, 21st moment-survivor, q2 KILLED (0 feasible)

Method: K2237 q=3 b-resultant elimination, using the published third-party
xcheck implementation xcheck_k2237.py (sha256 c08bc2b6..., S1-S4 parametric
identities ALL_OK, 213.5s wall, commit 236f71f6) as a module. New content in
this driver (independent of the xcheck's own main()):
  1. fast closed-form qmin/qmax, calibrated against the published O(k) loop
  2. complete independent moment-candidate scan via CRT over small prime
     factors of D (calibrated on k=115965452 against the published filtered
     scan result in the xcheck kit)
  3. degenerate p2=0 point handling (k = 2 mod 3), calibrated on
     k=115965452 whose only R_A root is the spurious degenerate point
     a0 = 38655150

Note on the q=2 record: hybrid_q2_cubic.mjs works in PARITY classes
(c_even, c_odd); the recorded "balanced c=[831903746,831903746]" for
k=1663807492 is the parity-class distribution (k/2, k/2), NOT a mod-3
distribution. The q=3 pipeline here works in mod-3 classes (a,b,c2) and
is complete on its own (K2237 resultant method); the q=2 verdict is
re-verified separately by re-running the published hybrid_q2_cubic.mjs
pin on both boards (see output/q2_*.log).

Verdict semantics (as in all published kits): total q3-feasible = 0 over all
moment candidates => KILLED at q=3. This is a counting-feasible kill, NOT an
existence claim about the game. The 11x11 empty board remains UNKNOWN.
"""
import json, os, sys, time
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xcheck_k2237 as X

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

LOG_LINES = []
SUMMARY = {"driver": "q3_verdict_driver.py", "xcheck_sha256":
           "c08bc2b65ad6589ee3f607320089fe10ab99c646bb930b3f991d60682e29a446"}

def log(msg):
    line = f"[{time.time()-T0:8.1f}s] {msg}"
    print(line, flush=True)
    LOG_LINES.append(line)
    with open(os.path.join(OUT, "q3_verdict_run.log"), "w") as f:
        f.write("\n".join(LOG_LINES) + "\n")
    with open(os.path.join(OUT, "q3_verdict_summary.json"), "w") as f:
        json.dump(SUMMARY, f, indent=1, default=str)

# ---------------------------------------------------------------- fast qmin/qmax
def sqsum(u):
    return u * (u + 1) * (2 * u + 1) // 6

def fast_qmin_qmax(n, k):
    # qmin: one stone at 0, then pairs at 1,2,3,...  (matches X.qmin_qmax loop)
    m1 = (k - 1) // 2
    qmin = 2 * sqsum(m1)
    if (k - 1) % 2 == 1:
        qmin += (m1 + 1) ** 2
    # qmax: pairs at n, n-1, ..., plus one at n-m2 if k odd
    m2 = k // 2
    qmax = 2 * (sqsum(n) - sqsum(n - m2))
    if k % 2 == 1:
        qmax += (n - m2) ** 2
    return qmin, qmax

def calib_qminqmax():
    ok = True
    n_cases = 0
    for k in list(range(4, 120)) + [258, 1001, 4096]:
        n = X.n_b(k)
        a = X.qmin_qmax(n, k)
        b = fast_qmin_qmax(n, k)
        n_cases += 1
        if a != b:
            ok = False
            log(f"QMISMATCH n={n} k={k}: loop={a} fast={b}")
    log(f"C1 qmin/qmax fast-vs-loop: {'OK' if ok else 'FAIL'} ({n_cases} cases)")
    return ok

# ------------------------------------------------------- complete CRT moment scan
def moment_scan_crt(k, n, prime_factors, tag):
    D, A, N_, Smax = X.moment_params(k, n)
    qmin, qmax = fast_qmin_qmax(n, k)
    g = None
    from math import gcd
    g = gcd(2 * A, D)
    log(f"[{tag}] D={D} gcd(2A,D)={g} Smax={Smax} qmin..qmax ok={qmin <= qmax}")
    sets = {}
    for f in prime_factors:
        Nf, Af = N_ % f, (2 * A) % f
        assert Af != 0, f"2A ≡ 0 mod {f} (unexpected; g={g})"
        inv = pow(Af, -1, f)
        c = (-Nf * inv) % f
        sols = [r for r in range(f) if (r * r - c) % f == 0]
        sets[f] = sols
        log(f"[{tag}] filter f={f}: |S mod f sols|={len(sols)}"
            + (f" {sols}" if len(sols) <= 8 else ""))
    M = 1
    for f in prime_factors:
        M *= f
    residues = set()
    for combo in product(*[sets[f] for f in prime_factors]):
        R = 0
        for r, f in zip(combo, prime_factors):
            mf = M // f
            R += r * mf * pow(mf, -1, f)
        residues.add(R % M)
    residues = sorted(residues)
    log(f"[{tag}] CRT modulus M={M}, {len(residues)} residue classes, "
        f"range 2*Smax={2*Smax}")
    cands = []
    for R in residues:
        start = -Smax + ((R - (-Smax)) % M)
        S = start
        while S <= Smax:
            v = N_ + 2 * A * S * S
            if v % D == 0:
                Q = v // D
                if (Q - S) % 2 == 0 and qmin <= Q <= qmax:
                    cands.append((S, Q))
            S += M
    cands = sorted(cands)
    log(f"[{tag}] complete moment scan: {len(cands)} candidates: "
        f"{[(S, str(Q)[:20]+'...') for (S, Q) in cands]}")
    return cands, dict(D=D, A=A, N=N_, Smax=Smax, qmin=qmin, qmax=qmax,
                       g=g, sets={f: len(sets[f]) for f in sets}, M=M)

# ------------------------------------------------------------- q3 roots pipeline
def q3_pipeline(k, cands, tag, primes=(1000003, 1000033)):
    n = X.n_b(k)
    B = X.board_counts(n)
    assert B[0] + B[1] + B[2] == 2 * n + 1
    total = 0
    per_S = []
    kmod3 = k % 3
    a0 = (k - 2) // 3 if kmod3 == 2 else None
    log(f"[{tag}] n={n} B={B} k mod 3={kmod3} degenerate a0={a0}")
    for (S, Q) in cands:
        su = X.su_of(S, k)
        e0v = 1 if su == 0 else 0
        e1v = 1 if su == 1 else 0
        RB, RA, polys = X.RB_RA(k, B[0], B[2], e0v, e1v)
        p2 = polys[0]
        assert X.poly_trim(X.poly_sub(RA, X.poly_mul(X.poly_pow(p2, 2), RB))) == [], \
            f"k={k} S={S}: R_A != p2^2 * R_B"
        scans = None
        for pl in (list(primes), [1000033, 1000003], [999983, 1000003]):
            scans = X.int_roots_modscan(RB, k, pl)
            if scans is not None:
                break
        assert scans is not None, "no usable prime for modscan"
        per_prime = [sorted(ex) for _, ex in scans]
        same = all(p == per_prime[0] for p in per_prime)
        allroots = sorted(set(x for _, ex in scans for x in ex))
        log(f"[{tag}] S={S} su={su} e0={e0v} e1={e1v} RB deg={len(RB)-1} "
            f"roots/prime {[len(p) for p in per_prime]} agree={same} roots={allroots[:20]}")
        cand_a = list(allroots)
        if a0 is not None and a0 not in cand_a:
            cand_a.append(a0)
        feas = []
        for a in cand_a:
            bs = X.solve_b_for_a(a, polys)
            if bs is None:
                bs = []
            for b in bs:
                if X.E2m_eval(a, b, polys) == 0 and X.feasible(a, b, k, B, S, Q, su):
                    feas.append((a, b, k - a - b))
        total += len(feas)
        per_S.append(dict(S=S, Q=str(Q), su=su, roots=allroots[:20],
                          degenerate_a0=a0, n_feas=len(feas),
                          feas=[list(t) for t in feas[:5]]))
        log(f"[{tag}] S={S}: q3-feasible distributions = {len(feas)} {feas[:3]}")
    verdict = "KILLED" if total == 0 else "SURVIVES"
    log(f"[{tag}] VERDICT at q=3: {verdict} (total feasible = {total})")
    return total, verdict, per_S

# ----------------------------------------------------------------- board records
CALIB = dict(
    tag="calib-115965452", k=115965452, n=129958478442598773954675,
    factors=[11, 7001],
    exp_cands=sorted([(-10614118, 217618272811422009401577228183261292196169365559805574),
                      (10614118, 217618272811422009401577228183261292196169365559805574)]),
    exp_verdict="KILLED", exp_feas=0,
    exp_a0=38655150)

BOARDS = [
    dict(tag="chunk1-k1663807492", k=1663807492,
         n=383820334732897613665042435,
         S=167550400,
         sumsq=27234319390826109946655036963963455167438970846035004032096270,
         D=2768255362116292612, Smax=831903746, g=4,
         factors=[43, 977, 788621],
         q2_verdict="SURVIVES",
         q2_note="balanced c=[831903746,831903746] unique feasible (hybrid_q2_cubic.mjs sha256 39989c33..)",
         balanced_comps=[0, 831903746, 831903746]),
    dict(tag="chunk2-k2389840764", k=2389840764,
         n=1137432537399867440256856563,
         S=437476003,
         sumsq=343540347547232062522041987948250783009853218504246591655630473,
         D=5711338865326899884, Smax=1194920382, g=4,
         factors=[193],
         q2_verdict="KILLED",
         q2_note="0 feasible (hybrid_q2_cubic.mjs)",
         balanced_comps=None),
]

def verify_recorded(bd, cands, params):
    """Verify the recorded survivor fields against recomputed values."""
    k = bd["k"]
    checks = {}
    checks["n_match"] = X.n_b(k) == bd["n"]
    checks["Smax_match"] = params["Smax"] == bd["Smax"]
    checks["D_match"] = params["D"] == bd["D"]
    checks["g_match"] = params["g"] == bd["g"]
    rec = sorted([(-bd["S"], bd["sumsq"]), (bd["S"], bd["sumsq"])])
    checks["recorded_cands_are_candidates"] = rec == sorted(cands)
    # per-candidate exact moment conditions
    D, A, N_, Smax = params["D"], params["A"], params["N"], params["Smax"]
    for (S, Q) in cands:
        v = N_ + 2 * A * S * S
        assert v % D == 0 and v // D == Q and (Q - S) % 2 == 0
        assert params["qmin"] <= Q <= params["qmax"] and abs(S) <= Smax
    checks["moment_conditions_exact"] = True
    log(f"[{bd['tag']}] recorded-field checks: {checks}")
    return checks

def main():
    log("== C1: fast qmin/qmax calibration vs published O(k) loop ==")
    SUMMARY["C1_qminqmax"] = calib_qminqmax()

    log("== C2: calibration board k=115965452 (published xcheck kit) ==")
    cb = CALIB
    cands, params = moment_scan_crt(cb["k"], cb["n"], cb["factors"], cb["tag"])
    c2_scan_match = sorted(cands) == cb["exp_cands"]
    log(f"C2 CRT scan match published candidates: {c2_scan_match}")
    total, verdict, per_S = q3_pipeline(cb["k"], cands, cb["tag"])
    c2_ok = (c2_scan_match and total == cb["exp_feas"]
             and verdict == cb["exp_verdict"])
    # degenerate point must be the published spurious root 38655150
    a0_seen = any(d["degenerate_a0"] == cb["exp_a0"] for d in per_S)
    log(f"C2 pipeline repro: feas={total} verdict={verdict} a0_handled={a0_seen}")
    SUMMARY["C2_calib"] = dict(scan_match=c2_scan_match, feas=total,
                               verdict=verdict, a0_handled=a0_seen,
                               OK=bool(c2_ok and a0_seen))

    for bd in BOARDS:
        log(f"== board {bd['tag']} ==")
        cands, params = moment_scan_crt(bd["k"], bd["n"], bd["factors"], bd["tag"])
        checks = verify_recorded(bd, cands, params)
        total, verdict, per_S = q3_pipeline(bd["k"], cands, bd["tag"])
        bal = None
        SUMMARY[bd["tag"]] = dict(
            k=bd["k"], n=str(bd["n"]), recorded_checks=checks,
            moment_candidates=[[S, str(Q)] for (S, Q) in cands],
            scan_params={kk: (str(vv) if isinstance(vv, int) else vv)
                        for kk, vv in params.items() if kk != "sets"},
            q2_verdict=bd["q2_verdict"], q2_note=bd["q2_note"],
            q3_total_feasible=total, q3_verdict=verdict, per_S=per_S)
        log(f"[{bd['tag']}] DONE: q2={bd['q2_verdict']} -> q3={verdict} "
            f"(feas={total})")

    SUMMARY["wall_s"] = round(time.time() - T0, 1)
    ok_boards = []
    for bd in BOARDS:
        ok_boards.append(SUMMARY[bd["tag"]]["recorded_checks"].get(
            "recorded_cands_are_candidates", False))
    SUMMARY["ALL_CALIB_OK"] = bool(SUMMARY["C1_qminqmax"] and SUMMARY["C2_calib"]["OK"])
    log(f"==== DRIVER COMPLETE wall={SUMMARY['wall_s']}s "
        f"calib_ok={SUMMARY['ALL_CALIB_OK']} ====")
    log("EPISTEMICS: q3 kill = counting-feasible kill, NOT an existence claim. "
        "11x11 empty board: UNKNOWN.")

if __name__ == "__main__":
    main()

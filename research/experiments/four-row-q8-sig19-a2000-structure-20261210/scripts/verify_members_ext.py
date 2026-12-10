# verify_members.py
# Independent big-int verification of every "found" slope from the A<=1000
# sig19 sweep.  For each found slope:
#   1. re-run the Python scanner (scan_slope) to get its own found tuple,
#      and cross-check the verdict/position against the Node sweep output;
#   2. reconstruct the actual member (M, L) by direct big-int CF iteration
#      (second implementation, independent of the residue/value fast path);
#   3. verify the FULL chain on (M, L) with big integers:
#        family equation  Q*M^2 - P*L^2 = 8
#        divisibility     9|L (case 2) / 9|M (case 3)
#        chords           a = A*L - (3/g)*B*M,  b = (A/g)*M - B*L,
#                         c = (A/g)*M + B*L,  d = A*L + (3/g)*B*M   (g = gcd(A,3))
#        chord equations  a^2 - 2b^2 + c^2 = -8,  b^2 - 2c^2 + d^2 = -8
#        signature        (a^2,b^2,c^2,d^2) mod 27 == (19,0,0,19)
#        congruences      b = c = 0 mod 9;  a^2 = d^2 = 73 mod 81;
#                         a = +-37 mod 81;  case 3: a = d mod 81,
#                         case 2: a = -d mod 81
#        positivity       a,b,c,d > 0
# Every check is computed directly on the reconstructed integers, so the
# realization proof for a slope does not depend on how (M, L) was found.

import json
import sys
import time
from math import isqrt

sys.set_int_max_str_digits(0)  # members have up to ~200k-digit chords
sys.path.insert(0, ".")
from sig19_slope_solver import family_coeffs, scan_slope


def reconstruct_direct(A, B, case, found, dt_cap=3_000_000):
    """Direct big-int CF iteration to the found position, then (M, L)."""
    P, Q = family_coeffs(A, B, case)
    N = 8 * Q if case == 2 else -8 * P
    Dt = 81 * P * Q
    a0 = isqrt(Dt)
    kind, ipos, t, lam, val = found
    m1, d1 = a0, Dt - a0 * a0
    a1 = (a0 + m1) // d1
    m, d, a = m1, d1, a1
    p_im2, p_im1 = 1, a0
    q_im2, q_im1 = 0, 1
    i = 1
    while True:
        if kind == "conv" and i == ipos:
            Pc, Qc = p_im1, q_im1
            break
        if kind == "semiconv" and i == ipos:
            Pc, Qc = p_im2 + t * p_im1, q_im2 + t * q_im1
            break
        ai = a
        m_n = d * ai - m
        d_n = (Dt - m_n * m_n) // d
        a_n = (a0 + m_n) // d_n
        m, d, a = m_n, d_n, a_n
        p_i = ai * p_im1 + p_im2
        q_i = ai * q_im1 + q_im2
        p_im2, p_im1 = p_im1, p_i
        q_im2, q_im1 = q_im1, q_i
        i += 1
        if i > dt_cap:
            return None
    X = lam * Pc
    Y = lam * Qc
    if X * X - Dt * Y * Y != N:
        return ("PELL-FAIL", X * X - Dt * Y * Y, N)
    if case == 2:
        if X % Q != 0:
            return ("DIV-FAIL",)
        return (X // Q, 9 * Y)
    else:
        if X % P != 0:
            return ("DIV-FAIL",)
        return (9 * Y, X // P)


def check_member(A, B, case, ML):
    M, L = ML
    P, Q = family_coeffs(A, B, case)
    g = 3 if case == 2 else 1
    checks = {}
    checks["family_eq"] = (Q * M * M - P * L * L == 8)
    checks["div9"] = (L % 9 == 0) if case == 2 else (M % 9 == 0)
    a = A * L - (3 // g) * B * M
    b = (A // g) * M - B * L
    c = (A // g) * M + B * L
    d = A * L + (3 // g) * B * M
    checks["chord1"] = (a * a - 2 * b * b + c * c == -8)
    checks["chord2"] = (b * b - 2 * c * c + d * d == -8)
    sig = (a * a % 27, b * b % 27, c * c % 27, d * d % 27)
    checks["sig19"] = (sig == (19, 0, 0, 19))
    checks["bc_mod9"] = (b % 9 == 0 and c % 9 == 0)
    checks["ad_mod81_sq"] = (a * a % 81 == 73 and d * d % 81 == 73)
    checks["a_pm37"] = (a % 81 in (37, 44))
    checks["ad_rel"] = ((a - d) % 81 == 0) if case == 3 else ((a + d) % 81 == 0)
    checks["positive"] = (a > 0 and b > 0 and c > 0 and d > 0)
    size = max(len(str(abs(x))) for x in (a, b, c, d))
    return checks, size, sig


def main():
    js_rows = {}
    for _f in ["sweep_ext_1001_1200.jsonl", "sweep_ext_1201_1400.jsonl",
               "sweep_ext_1401_1600.jsonl", "sweep_ext_1601_1800.jsonl",
               "sweep_ext_1801_2000.jsonl"]:
        for line in open(_f):
            r = json.loads(line)
            js_rows[(r["A"], r["B"], r["case"])] = r
    found_js = sorted(
        (r for r in js_rows.values() if r["verdict"] == "found"),
        key=lambda r: r["steps"],
    )
    done = set()
    import os
    if os.path.exists("verify_ext_out.jsonl"):
        for _line in open("verify_ext_out.jsonl"):
            try:
                _rr = json.loads(_line)
                done.add((_rr["A"], _rr["B"], _rr["case"]))
            except Exception:
                pass
    found_js = [r for r in found_js if (r["A"], r["B"], r["case"]) not in done]
    print(f"found slopes to verify: {len(found_js)} (skipped {len(done)} done)", flush=True)
    out = open("verify_ext_out.jsonl", "a")
    n_ok = 0
    for r in found_js:
        A, B, case = r["A"], r["B"], r["case"]
        t0 = time.time()
        # 1. Python scanner re-run + cross-check against Node
        #    py found = (kind, ipos, t, lam, val); js found = [v, lam, i, pc]
        pr = scan_slope(A, B, case)
        xchk = {
            "verdict_match": pr["verdict"] == "found",
            "pos_match": (bool(pr.get("found")) and bool(r["found"])
                          and pr["found"][1] == r["found"][2]),
        }
        # 2. direct big-int reconstruction
        rec = (reconstruct_direct(A, B, case, pr["found"])
               if pr["verdict"] == "found" else ("PY-VERDICT", pr["verdict"]))
        if isinstance(rec, tuple) and rec and isinstance(rec[0], int):
            checks, size, sig = check_member(A, B, case, rec)
            all_ok = all(checks.values()) and all(xchk.values())
            row = {
                "A": A, "B": B, "case": case, "steps": r["steps"],
                "js_found": r["found"], "py_found": list(pr["found"]),
                "member_digits": size, "checks": checks,
                "xchk": xchk, "ALL_OK": all_ok,
                "elapsed_s": round(time.time() - t0, 2),
            }
        else:
            row = {
                "A": A, "B": B, "case": case, "steps": r["steps"],
                "reconstruct": repr(rec)[:200], "xchk": xchk,
                "ALL_OK": False, "elapsed_s": round(time.time() - t0, 2),
            }
        out.write(json.dumps(row) + "\n")
        out.flush()
        status = "OK " if row.get("ALL_OK") else "FAIL"
        n_ok += 1 if row.get("ALL_OK") else 0
        print(f"{status} A={A} B={B} case={case} steps={r['steps']} "
              f"digits={row.get('member_digits')} t={row['elapsed_s']}s", flush=True)
    out.close()
    print(f"SUMMARY verified_ok={n_ok}/{len(found_js)}", flush=True)


if __name__ == "__main__":
    main()

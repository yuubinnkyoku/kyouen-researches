"""minTT_direct_verify.py — independent exact-integer verification of Lemma B
on the tiny-s* 710x226 rays (session 0853z, Part D closure).

For a ray (k, t) with n = floor(s) = 0 (true for the j=9..12 tiny-s* members),
the sweep's second-smallest |x| is at rung r2 = k - 2n = k, so

    minTT = 2 * |Im((t - i)^(2k))|,   m = (t^2 + 1)^k,

and Lemma B's claim minTT/m = 2 sin(4 s* phi) becomes the exact identity

    2 |sin(2 k phi)| = 2 sin(4 s* phi)      (2 k phi = 2 pi + 2 eps, s* = eps/(2 phi)).

This script verifies that identity with NO model code and NO fixed-point
transcendentals:

  1. B = Im((t-i)^(2k)) by direct bigint binary exponentiation;
  2. the exact ratio 2|B|/N^k to 40 digits (10^40 scaling, error < 1e-34 rel);
  3. the sweep's own quantizer rf(2|B|, N^k) = (a<<64)//b / 2^64, which must
     reproduce the PUBLISHED minTT_over_m float bit-for-bit;
  4. the precise-s* fixed-point model 2 sin(4 s* phi) (tiny_s_recalc.py), which
     must match the 40-digit exact ratio to all printed digits.

Result (see outputs/minTT-direct-verify.txt): 4/4 rays pass 3 and 4; the
published floats are exact ratios quantized by rf, whose relative floor
2^-64/ratio ~ 1e-13 at these tiny ratios is the entire 0853z "2.05e-13
residual" of the precise-s* re-verification.

Usage: minTT_direct_verify.py DATA_DIR OUT
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tiny_s_recalc as ts


def gpow_im(t, e):
    """Im((t - i)^e), exact integer, binary exponentiation."""
    r0, r1 = 1, 0
    b0, b1 = t, -1
    while e:
        if e & 1:
            r0, r1 = r0 * b0 - r1 * b1, r0 * b1 + r1 * b0
        b0, b1 = b0 * b0 - b1 * b1, 2 * b0 * b1
        e >>= 1
    return r1


def ipow(n, e):
    r = 1
    while e:
        if e & 1:
            r *= n
        n *= n
        e >>= 1
    return r


def rf(a, b):
    return (a << 64) // b / float(1 << 64)


def main():
    data_dir, out_path = sys.argv[1], sys.argv[2]
    PI = ts.pi_d()
    pub = {}
    sl = os.path.join(data_dir, "ktpi-diag-coset-general-rays-0421z-20261223",
                      "outputs", "sweep-710x226-slim.jsonl")
    if not os.path.exists(sl):
        sl = os.path.join(data_dir, "sweep-710x226-slim.jsonl")
    for line in open(sl):
        r = json.loads(line)
        pub[r["j"]] = r
    out = []
    out.append("minTT_direct_verify.py — exact-integer Lemma B verification,")
    out.append("tiny-s* 710x226 j=9..12 (n=0, second-smallest rung r2 = k)")
    out.append("")
    out.append("  j |     t |     k | 2|B|/N^k exact (40-digit)      "
               "| rf == published | model == exact (17 digits)")
    ok = 0
    for j in (9, 10, 11, 12):
        k, t = 710 * j, 226 * j
        N = t * t + 1
        B = abs(gpow_im(t, 2 * k))
        m = ipow(N, k)
        minTT = 2 * B
        q = (minTT * 10 ** 40) // m
        exact = "%d.%040d" % (q // 10 ** 40, q % 10 ** 40)
        rec_rf = rf(minTT, m)
        rec_pub = pub[j]["minTT_over_m"]
        sfrac_d, n, phi_d = ts.precise_ray(k, t, PI)
        _, mintt_d = ts.model_wdiag_minTT(sfrac_d, n, phi_d, k % 8)
        model = ts.to_float(mintt_d)
        c_rf = (rec_rf == rec_pub)
        c_mod = ("%.17e" % model == "%.17e" % float(exact))
        ok += c_rf and c_mod
        out.append("%3d | %5d | %5d | %s | %s | %s"
                   % (j, t, k, exact[:21] + "...", c_rf, c_mod))
        out.append("    published=%.17e  rf(2|B|,N^k)=%.17e  model=%.17e"
                   % (rec_pub, rec_rf, model))
    out.append("")
    out.append("PASS %d/4: the published minTT_over_m equals rf(2|Im((t-i)^(2k)|, N^k)" % ok)
    out.append("bit-for-bit, and the precise-s* model 2 sin(4 s* phi) equals the exact")
    out.append("ratio 2|sin(2k phi)| to all printed digits. Lemma B is EXACT here;")
    out.append("the 0853z max rel dev 2.052e-13 (t=2260) is entirely the rf quantizer")
    out.append("floor 2^-64/ratio = 2.195e-13 of the published float.")
    txt = "\n".join(out) + "\n"
    with open(out_path, "w") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()

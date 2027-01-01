# 2027-01-01 0820z fast lane: caps-m4 T4-EXACT (K8413)

Session: fast lane, continuation after K8411 (T3-EXACT, 0735z lane).

## Result

Theorem T4-EXACT published as K8413 with kit
research/experiments/caps-m4row-t4exact-20270101/:

    d_4(0)|(a,v) = 0  <=>  0 <= v <= (a-5)//4,
    strictly positive outside; all a >= 6, v >= 0 (universal).

This resolves the k=4 case of the K8409 open task "general-k EXACT"
(the DK-ZEROS converse: no extra zeros beyond the band) and promotes
the k=4 slice of the K8411 G7-KMAP finite observation (K-EXACT-FIXED
pattern) to a universal theorem. The t=0 column is now exactly
resolved for all k <= 4 (K8409 k=2, K8411 k=3, K8413 k=4).

## New technique: two-lane s-coefficient domination (F-POS)

The mid2 comparison for k=4 requires
    F_a(v) := 4^(a-4) Q_4(v) - 4*3^(a-4) Q_3(v)(3v-a+4) > 0
on v >= v1. Unlike the k=3 case (K8411), which used monotonicity of a
quadratic E_a on [v_lo, inf) with parity closed forms, the k=4 cubic
is NOT monotone from v1 (F'(v1) < 0 for a >= ~27); instead the proof
dominates coefficient-by-coefficient after the threshold substitution
s = 3v-a+3 (the K8407 substitution applied to the 3-lane):
    27F = 4^(a-4) R_4(a,s) - 4*3^(a-4) R_3(a,s),
R_4/R_3 cubic in s with P_i/S_i coefficient polynomials; the
exponential bound (3/4)^(a-4) <= 9/16 (a >= 6) plus S_i > 0 reduces
each s-coefficient to the certificate E_i = 4P_i - 9S_i, and all
S_i, E_i (and P_i) have all-positive Taylor certificates at a = 6,
giving positivity for all real a >= 6 and all s >= 0 (hence all real
v >= (a-3)/3, stronger than the integer claim). This is a clean
generalization route for k >= 5: per-k exponential bound + per-k
Taylor-basis search for E_i = (k+1)P_i - c_k S_i certificates.

## Verification

Kit: 7 gates, 43,992 checks, ALL PASS ~1.1 s, deterministic
(byte-identical, md5 a68eb6114f4a17120c23b61a8a71ac3d), stdlib only,
exact Fractions, fail-closed. 8/8 tamper tests detected. Independent
preliminary: real-valued positivity of F via critical-point analysis
(Decimal, a in [6,150], 0 violations, worst min 7728 at a=6).
check.py/build.py not run (PC unreachable). Verdicts not consumed.

## Notes for the next session

- K-EXACT-FIXED (k >= 5 slices) remains conjectural; the F-POS
  method is the designated attack: for k=5 the comparison is
  5^{a-5}Q_5 - 5*4^{a-5}Q_4(4v-a+5), s = 4v-a+4, bound
  (4/5)^{a-5} <= 16/25 (a >= 6? check), certificates
  E_i = 5P_i - (25/4)S_i or similar; needs Q_5 closed form
  (T-FACTOR Q_poly t=5) and a Taylor-basis search (K8407 found
  base 7 for t=5 threshold certificates; the two-lane comparison
  may need a different base).
- lead(Q_t) = 3 t^t (a-5) observed for t in [1,4] (3, 12, 81, 768):
  worth stating as a lemma if the general-t proof is easy from the
  T-FACTOR product formula.
- The 0745z parallel lane was active during this session: K8410 at
  07:37Z, then K8412 (V4-LOW-J9) at 07:49:49Z, taken between this
  session's initial check and publish. Per AGENTS.md convention the
  kit was renumbered K8412 -> K8413 (same as K8410 -> K8411 in the
  0735z lane). Latest main re-fetched immediately before push.

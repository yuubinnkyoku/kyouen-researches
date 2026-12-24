# Claim (1308z fastlane, 2026-12-24): KAP-CHI-EXT — the 10-4 chi-level bit investigated; norm characters = class parities; extended negative search

Kit: research/experiments/oddq-kapchi-ext-1308z-20261224/
Items: K3191 (new), K3187 (update: 10-4 progress note extended)

## Claims

1. **N-ANCHOR-GEN (proved)**: chi(N(y)) = (-1)^{cls(y)} for ALL
   y in K*. Proof: the section decomposition y = kap(y)*g2^{cls(y)}
   (K3190) gives N(y) = kap(y)^2*eta^{cls(y)}, and chi(eta) = -1
   (CHI-ETA, K3189). Numerically 0 failures on Nu, Nv, n (51 rows)
   and W (7 frame constants). Consequences: (a) every "norm
   character" factor in any invariant pool is just a class parity --
   the K3190 18-factor pool contained chi(N(Nu)) and
   (-1)^{cls(Nu)}, the same factor twice; (b) scale information
   never enters through norms; the only chi-level window onto a
   scale is chi(kap(y)) itself.

2. **C0-KAP (proved, 11/11)**: on C=0 rows, Y1 = A*Nu (model
   construction), hence cls(Y1) = cls(Nu), kap_1 = A*kap(Nu), and
   u_a = chi(A)*chi(kap(Nu)). The 10-4 bit reduces to the scale
   character of Nu on C=0 rows. No analogous factorization on
   C!=0 rows (Y1 = C*n + 2(A-s)*Nu is composite; the same
   expression fits only 23/40 C!=0 rows).

3. **Extended negative search (computed, NOT a nonexistence
   proof)**: 33-factor pool = the K3190 18-factor pool plus the
   scale characters chi(kapNu), chi(kapNv), chi(kapN) (the
   original pool had NO scale information at all, by claim 1),
   class parities (-1)^{cls(Nv)}, (-1)^{cls(N)}, (-1)^{cls(W)},
   six mod-4 class bits, chi(A-s), chi(A+s), chi(N(n)), and the
   frame scale character chi(kapW). All products of <= 4 distinct
   factors (GF(2)-linear functions of the factor log-bits; not
   arbitrary boolean functions), tested against u_a, chi(kap_2),
   chi(r) on all 51 rows and on the 40 C!=0 rows alone, plus the
   pair product u_a * u_{rho a} on the 27 rho-pairs. NO candidate
   fits anything: best 38-39/51 (all rows), 31-32/40 (C!=0),
   24/27 (pairs). The best candidates consistently involve the new
   scale characters (chkapN, chkapNv): strong correlation, no
   exact product formula.

4. **Strategic conclusion (observed, not a theorem)**: after two
   independent negative searches (K3190: 18 factors, <= 3; K3191:
   33 factors, <= 4, plus row subsets and pair products), the
   kappa_1 chi-level value formula likely does not exist as a
   small product of chi-invariants. RHO-TRANSFER (K3181) should
   be restructured: all pair-level products are already proved
   (C2b, SCALE-C2B), so if the transfer only needs pair products,
   10-4 becomes unnecessary; the chart rank-1 identity (1100z 8-4)
   is the remaining open ingredient and may subsume the rest.

## Status discipline

- proved (from proved ingredients): N-ANCHOR-GEN, C0-KAP.
- verified (consistency check of a known theorem): CLSW-ODD --
  cls(W) odd for all 7 primes, the class-level form of
  chi(N(mu^2)) = -1 (mu^2 = W a K-nonsquare, K3187/K3188).
- computed (finite searches, not part of proofs): the extended
  negative search; row invariants of the extended JSON
  cross-checked 51/51 against the published kap_scale_q5-23.json.
- observed: the strategic conclusion.

## Verification

- check_kapchi_ext.py: N-ANCHOR-GEN (Nu, Nv, n, W), N-ANCHOR on
  the anchors, C0-KAP, CLSW-ODD. ALL PASS (0 failures).
- search_kap_chi_ext.py: NONE for all targets/settings.
- probe_kap_ext.py: 51 rows, q = 5..23; row invariants match the
  published K3190 kit data 51/51 (an earlier draft of the probe
  had a wrong t field -- the Gk correction was applied and the
  cross-check now passes; the search results are unchanged).
- Dependencies: oddq_norm_model.py, oddq_norm_model_fast.py,
  oddq_census_q19.py, probe_t3proof.py (sha256s in
  MANIFEST-dependencies.txt).

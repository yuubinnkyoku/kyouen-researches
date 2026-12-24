# oddq-deck-tclosed-0630z-20261224

DECK-FACTOR direct proof (K3175) + CLASS-ELEM + TDEC cross-confirmation
(K3174 PN-deck) + q=41 coverage + q=47/53 E_q extraction kit
(0630z fastlane, 2026-12-24; continuation of the 0500z→0600z
pencil-trace line).

## Claims verified

For every odd prime q:

1. **TDEC deck→t closed form (composition; coincides with K3174
   corollary PN-deck — independently and simultaneously derived,
   filed as mutual confirmation, NOT republished as a new item)** —
   for every asymmetric M-pair rep line with deck (Nu, n, Nv)
   (normalized basis m(u0,v2) = tau*tau_K), m2 = n^2 - 4*Nu*Nv,
   A = -det(Nu,Nv), B = det(Nv,n), C = det(Nu,n), s^2 = A^2 + BC,
   W = C*n + 2*A*Nu:

       C != 0:  t_j = Tr(m2 * (W - 2*s*Nu)^(q-1)) / 2
                 = Tr(m2 * (W + 2*s*Nu)^(q-1)) / 2
                 (classes of W -+ 2*s*Nu are the tangent pair tau_j,
                  K3171 (P5a))
       C == 0:  t_j = Tr(m2 * Nu^(q-1)) / 2
                 = Tr(m2 * (lambda^2*Nu - 4*Nv)^(q-1)) / 2
                 (n = lambda*Nu; the K3173 degenerate-tangent rows;
                  tau_j = {class(Nu), class(lambda^2 Nu - 4 Nv)},
                  K3171 (P5b))

   against the deck t-value t_j = Tr(n n^q - 4 Nu Nv^q)/2. No line
   geometry, no discrete log (Lemma CLASS-ELEM: zeta^class(x) =
   x^(q-1)); the only non-rational operation is s = sqrt(A^2+BC)
   in GF(q). Composition proof = K3171 (P5a)/(P5b) + K3109 + K3099 +
   K3111 Lemma DISC + CLASS-ELEM (all proved); the 0540z session
   published the same composition as K3174 PN-deck during this
   session's run. What this kit adds on top: the CLASS-ELEM lemma
   (removes the discrete log from PN-deck's zeta^class form) and the
   q = 41 equality-level coverage (the 0540z kit verified q <= 37).

1b. **DECK-FACTOR (K3175, proved directly)** — the deck
   identity behind the closed form is a universal polynomial identity:
   in the chart GF(q^2) = GF(q)[w]/(w^2 - d), with
   E(x) := P N(x) - Re(m2 conj(x)^2) (P = t_j, m2 = n^2 - 4 Nu Nv),

       E(W - 2 s Nu) = -8 d C^2 (s^2 - A^2 - BC)      (MASTER)

   holds as an identity of integer polynomials (scripts/
   prove_deck_identity.py: exact multivariate arithmetic, checks
   (I)-(VIb) all expand to the zero polynomial). Hence for EVERY
   deck triple (Nu, n, Nv) in GF(q^2)^3 over any field of
   characteristic != 2 and every s in GF(q) with s^2 = A^2 + BC
   (and W - 2s Nu != 0):

       Tr(n n^q - 4 Nu Nv^q) = Tr(m2 (W - 2 s Nu)^(q-1)),

   with NO line origin — unlike PN-deck (K3174), which covers
   line-origin decks via the pencil–trace chain. Sign-independence
   (E depends on s only through s^2) and the C = 0 case (C^2 factor;
   also a 3-line direct proof via m2 = Nu (lam^2 Nu - 4 Nv)) are
   corollaries. The identity FAILS for s in GF(q^2) \ GF(q)
   (probe_deck_identity2.py P2), which pins the asym-only scope of
   the closed form algebraically. No geometry, no classes,
   no discrete logs.

2. **Twin-side bridge checks (cross-confirmation, not a separate K
   item)** — the twin-line extension of the K3173 bridge was derived
   independently in this session (notes §3: composition proof + pencil
   dichotomy + DEGT), but a parallel 0630z execution published the
   same extension as an in-place K3173 scope update (commit 6fe8d61b,
   kit oddq-pencil-trace-bridge-all-0630z-20261224, q <= 37 over all
   2q non-spread orbits). This kit therefore files no separate item
   for it; verify_tdec_twin.py's twin-side checks
   (BRIDGET/XLAMT/DISCT/CHIT/TWINSEC/DEGT) extend that coverage to
   q = 41 (40 twin orbits, ALL PASS) and serve as an independent
   cross-confirmation.

3. **q = 41 asym coverage (K3173 supplement)** — the 0600z kit stopped
   at q = 37 (geometry build vs the 300 s tool window);
   verify_asym_bridge.py re-runs the per-class XLAM/DISC/BRIDGE/CHI/TAN
   checks for all asym rep lines at q = 41.

4. **GF4Lite low-memory field** — array('i') tables (~8x smaller than
   the original lists) with frobenius tables by log-index arithmetic,
   enabling the q = 47 (and 53) E_q extraction that the 0400z kit
   could not run (memcg OOM at ~1.03 GB). check_gf4lite.py verifies
   element-wise table equality, arithmetic equality, and
   full-pipeline extraction equality with the original GF4.
   extract_lowmem.py runs the UNCHANGED 0400z pipeline
   (cprime_data.extract + cprime_core.analyze) with an RSS monitor.

## Results

- verify_tdec_twin.py: ALL PASS for q in {5,7,11,13,17,19,23,29,31,
  37,41}; 0 fails; degenerate-tangent counts per q reproduce the 0600z
  run (1,1,1,3,2,1,2,2,2,2 for q=5..37). (outputs/verify_tdec_twin.json)
- verify_asym_bridge.py: ALL PASS at q = 41.
  (outputs/verify_asym_bridge.json)
- prove_deck_identity.py: (I)-(VIb) all zero polynomials
  (DECK-FACTOR master factorization proved symbolically).
- probe_deck_identity.py / probe_deck_identity2.py: random-deck
  probes; P1/P3 pass (0 fails), P2 (GF(q^2)-valued s) fails as
  predicted; master identity confirmed 3000/3000 at q=11 with s
  unrelated to A^2+BC.
- check_gf4lite.py: ALL PASS (C1/C2 at q in {5,7,11,13}, C3 pipeline
  equality at q in {5,7,11}). (outputs/check_gf4lite.log)
- **extract_lowmem.py q = 47 DONE (414 s, peak RSS 536 MB; the 0400z
  OOM barrier cleared)**: det E_47 = 2^23 * 2719201 != 0 (U1
  certificate extended to q <= 47); det C_47 = 2719201 = 1649^2 =
  17^2 * 97^2 (square odd part continues; 97 reappears from
  det C_29 = 97^2); dim ker B = 0 = v2(det C) (CR3 equality
  extended); q = 47 is NOT a shadow exception despite 3 | h
  (h = 24) — 4th insufficiency example of 3|h (after 23, 29);
  shadow exceptions remain {11, 17, 41} for q <= 47.
  (outputs/cprime_core_q47.json, outputs/cprime_data_q47.json)
- extract_lowmem.py q = 53 (h = 27, 3 | h, q = 1 mod 4) DONE
  (734 s, peak RSS 817 MB): det E_53 = -2^26 * 3403108807 != 0 (U1
  certificate extended to q <= 53); det C_53 = 3403108807 =
  7 * 17^2 * 1297^2 = 7 * 22049^2 (odd part NOT a perfect square —
  same shape as q=29/41; 17 reappears from det C_47); dim ker B = 0 =
  v2(det C) (CR3 extended); q = 53 is NOT a shadow exception despite
  3 | h — 5th insufficiency example (23, 29, 47, 53); det F_53 =
  5866165579982498 != 0 (U2 certificate extended to q <= 53;
  scripts/detF_from_data.py from the saved extract data).
  (outputs/cprime_core_q53.json, outputs/cprime_data_q53.json,
  outputs/detF_q53.json)

## Files

- scripts/verify_tdec_twin.py — TDEC/P5(a)(b) equality-level verifier
  (K3174 PN-deck cross-confirmation, q up to 41) + twin-bridge checks.
- scripts/verify_asym_bridge.py — q=41 asym per-class bridge checks.
- scripts/prove_deck_identity.py — DECK-FACTOR symbolic proof
  (exact multivariate polynomial arithmetic, checks (I)-(VIb)).
- scripts/probe_deck_identity.py — random-deck probe (P1).
- scripts/probe_deck_identity2.py — extended probe (P1/P2/P3).
- scripts/gf4_lite.py — GF4Lite field class + install_lite().
- scripts/check_gf4lite.py — GF4Lite equivalence checks (C1/C2/C3).
- scripts/extract_lowmem.py — q>=47 extraction driver (RSS monitor).
- scripts/detF_from_data.py — det(F) for q = 1 mod 4 from a saved
  cprime_data JSON (no re-extraction; needs cprime_full.py).
- notes/notes-0630z.md — universal derivations (CLASS-ELEM, TDEC,
  DECK-FACTOR, TWIN-BRIDGE disposition, GF4Lite + q=47/53 results,
  next leads).
- outputs/ — JSON results and logs.
- MANIFEST-sha256 — sha256 of every file in this kit.
- MANIFEST-dependencies.txt — sha256 of the cprime_* dependencies.

Model dependencies (NOT duplicated here, 0500z/0600z kit
convention; copy byte-exact from the named kits, sha256):

    from research/experiments/oddq-tangent-closure-2350z-20261223/scripts/:
    64eddc8fc5349d0095c08b99f6929964e987aa6200c229b59f81750c5d8daf6e  oddq_norm_model.py
    e9e760d770f615df221e88d9716b9485766f5154825a9181fcb259834d363a65  oddq_norm_model_fast.py
    d66a81456d1e54675c239972a9255cdc946d55e0f6c0f66fe90e9c0c263b6e61  oddq_census_q19.py

    from research/experiments/oddq-cprime-core-0400z-20261224/scripts/
    (needed only by extract_lowmem.py and detF_from_data.py):
    cprime_data.py, cprime_core.py, cprime_gram.py,
    cprime_shadow_kernel.py, cprime_full.py
    (sha256 in MANIFEST-dependencies.txt)

## Reproduction

    cp <2350z kit>/scripts/oddq_norm_model*.py <2350z kit>/scripts/oddq_census_q19.py scripts/
    cp <0400z kit>/scripts/cprime_{data,core,gram,shadow_kernel}.py scripts/
    cd research/experiments/oddq-deck-tclosed-0630z-20261224
    python3 scripts/verify_tdec_twin.py 5 7 11 13 17 19 23   # ~30 s
    python3 scripts/verify_tdec_twin.py 29 31                # ~2.5 min
    python3 scripts/verify_tdec_twin.py 37                    # ~2.5 min
    python3 scripts/verify_tdec_twin.py 41                    # ~4 min
    python3 scripts/verify_asym_bridge.py 41                  # ~4 min
    python3 scripts/check_gf4lite.py 5 7 11 13                # ~1 min
    python3 scripts/prove_deck_identity.py                    # ~1 min, no deps
    python3 scripts/probe_deck_identity.py 11 2000           # ~5 s, no deps
    python3 scripts/probe_deck_identity2.py 11 1500           # ~5 s, no deps
    python3 scripts/extract_lowmem.py 47                      # ~7 min, <550 MB RSS
    python3 scripts/extract_lowmem.py 53                      # ~12 min, <850 MB RSS
    python3 scripts/detF_from_data.py outputs/cprime_data_q53.json   # ~1 s

# oddq-span-1717z-20261223: t-parametrization and the universal proof of (Span)

Fast lane session 1717z, 2026-12-23. Proves the open problem (Span) of
K3067 for every odd prime q by introducing the line invariant
t(L) in GF(q) and computing profiles and their Gram exactly via
quadratic characters. Extends K3051/K3052/K3067; machine-verified at
q in {3,5,7,11,13,17,19,23}.

## Contents

- notes/span-proof.md: the complete proof (Lemmas 1.1-1.2, 2.1-2.2,
  Theorem 2.3, Lemmas 3.1-3.4, Theorem 4.1, Lemma 5.1, Theorems
  5.2-5.3) plus the verification plan (section 6) and status
  summary (section 7).
- scripts/oddq_norm_model.py: the model (verbatim from the 1400z kit
  oddq-norm-model-1400z-20261223 with the GF4._pow log-table patch of
  oddq_census_q19.py applied at runtime).
- scripts/oddq_census_q19.py: trimmed helper module (apply_patch,
  structure, census_counts) from the 1537z kit
  oddq19-pointside-1537z-20261223.
- scripts/t_span.py: the V1-V6 verification of this note.
- scripts/oddq_norm_model_fast.py: fast geometry builder (orbit walk
  instead of full point/line enumeration); output verified identical
  to the slow builder at q = 5,7,11,19 (q = 19: 135 s -> 12 s).
- scripts/census_q23.py: the q = 23 point-side census via the class
  collapse (K3067 Thm A), unconditional (y-MITM count check + proved
  Thm B(i) inclusion + exact sign counting per mixed-pair set).
- outputs/t_span.json, outputs/t_span_run.log: V1-V6 results,
  q = 3,5,7,11,13,17,19,23, ALL PASS.
- outputs/census_q23.json, outputs/census_q23_run.log: the q = 23
  point-side census (new cell), C' verification at q = 23, z-rank,
  valid-y = t-family count check.
- outputs/MANIFEST-sha256.

## How to reproduce

    cd <kit> && python3 scripts/t_span.py 3 5 7 11 13 17 19 23
    python3 scripts/census_q23.py

(t_span.py and census_q23.py expect the working directory to be the
kit root, i.e. the directory containing `scripts/` and `outputs/`.
With the fast builder the full 8-prime V1-V6 run takes ~25 s and
census_q23.py ~37 s; the slow builder in oddq_norm_model.py, used for
the cross-check at q = 5,7,11,19, needs minutes at q >= 19.)

## Status

- (Span): proved for all odd primes q (Theorems 4.1 + 5.2 + 5.3).
- K3067 Cor 16.2 (valid y = t-family, 3^h, all S-symmetric): now
  unconditional.
- Exact Gram G = 4(qI - eps eps^T), det G = 4^h q^{h-1}(q-1)/2: new
  closed form.
- Point-side census closed form C((q+1)/2, m/2): now conditional on
  Conjecture C' (z-kill) alone; C' verified at q = 23 (all 4095
  mixed-pair sets killed) and the q = 23 point-side census matches
  C(12, m/2) (new cell, unconditional computation).

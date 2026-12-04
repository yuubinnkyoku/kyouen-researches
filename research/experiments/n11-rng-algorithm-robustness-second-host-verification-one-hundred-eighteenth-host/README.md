# n11 118th host (audit-only), kit 6: second-host verification of the 117th kit 6 (RNG-algorithm robustness second-host verification)

Experiment date: 2026-12-04. Long-term lane, 118th host execution,
sixth kit of the session. Profile identical to hosts 104-117:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 117th host's kit 6 gave the 116th RNG-algorithm robustness
publication its second-host treatment. This kit gives the 117th
publication the same treatment, with a deliberately different
scope split:

1. re-verifies the 43 input git blob sha1s the 117th verified
   (40 unique) plus the 117th kit-6 script/output/audit-log blobs
   (46 checks, 43 unique), the 117th md5/line-count self-claims,
   and the 117th's own [0]-line md5 cross-claims (116th, 115th,
   114th, 113th, 111th chain, 112th output) by recomputation;
2. re-executes the 117th kit-6 script UNCHANGED twice - both
   runs byte-identical to the published output (the recursive
   cascade thereby re-runs the 116th, 115th, 114th, 113rd and
   112th scripts 4/8/16/32/64 more times, all byte-identical).
   Every RNG-stream line of the 117th's output is thereby
   transitively re-verified byte-for-byte; this kit does NOT
   reimplement the 116th's 82 KB RNG sweep (design judgment,
   disclosed in the output, audit log and script docstring);
3. rebuilds every DETERMINISTIC published number with a
   SIXTEENTH structural variant (exact-rational LDL^T-Cholesky
   normal-equation solve, csv-module ledger parsing,
   sorted-index exact medians, Decimal.ln() ingress at prec 60)
   and verifies them string-equal against the 117th's published
   text: 36-pair OLS, LOO envelope (0.0191147529 at 10
   decimals), the 606-cell ledger anchor and 101-row
   third-column identity, Theil-Sen, the 630-refit leave-two-out
   envelope (0.0197344434), the five decision rows, the 13758
   battery and 16513 total, pool-LOO/fit-LOO sensitivity, and
   the full legal-conditioned model (OLS, 36 refits, lc80
   index/interp, both Theil-Sen intercept conventions
   10.3868/10.4341, the 16-row addendum lc anchor, dual
   max-lc-shift 0.129/0.082); the 117th's own new layers (36-row
   hat/PRESS identities, ANOVA R^2 0.7073, boundary audit
   4.82e-07/3.95e-04) are re-derived under the Cholesky core
   and regex-verified against its published text;
4. re-fires eleven published-text negative controls A-K plus two
   arithmetic sensitivity controls (a +200000-node gate replay
   tamper and a +4096-node dataset gate tamper; the +4096 choice
   is the smallest power-of-two node tamper that moves the
   5-decimal slope print, pre-measured on the 117th host and
   reproduced here);
5. adds three NEW layers: exact lc-fit identities (hat trace
   == 2 EXACT, PRESS identity EXACT, SST == SSE + SSR EXACT for
   the 37-row legal-conditioned fit, R^2 = 0.2577), an
   exact-series audit of the chain's only transcendental
   ingress (max |Decimal.ln() - exact atanh-series ln| over the
   41 distinct thirds 4.93e-59; prec-90 agreement 9.48e-82),
   and the exact-rational boundary-distance audit re-derived
   under the Cholesky core and extended to the new lc-fit anchor
   (R^2 4-decimal distance 3.25e-05).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic; ~156 s per run on this host, dominated by the two
unchanged 117th re-executions). The 117th kit 6 is now two-host
verified; the 116th kit 6 is three-host verified through the
cascade.

## Provenance note

This host's execution environment suffered two full workspace
resets during the session; an earlier draft of this kit was lost
with them. The published script is the reconstructed final
version; it is self-verifying ([0] recomputes every md5 it relies
on) and its two published runs are byte-identical.

## Verdict-neutral statement

This kit verifies published arithmetic and adds exact-identity
layers only; the RNG-algorithm results verified here qualify the
published planning predictions (battery q95, total CI) and are
not evidence about any verdict. No measurement was made. The
11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `616bac181a109309a41e18e67ed4170e`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.

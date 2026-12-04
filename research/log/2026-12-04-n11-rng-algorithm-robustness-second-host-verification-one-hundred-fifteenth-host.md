# 2026-12-04 n11 115th host kit 6: RNG-algorithm robustness second-host verification (audit-only)

115th long-term-lane execution, sixth kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 114th kit 6 (dir:
`research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/`):

- Kit identity: 114th script/output md5 self-claims
  (e1370215.../509e9590...) and the 57-line claim exact; the
  114th's own [0] chain line re-verified. Input tree 40/40 git
  blob sha1 entries exact at current HEAD (37 unique).
- Unchanged re-execution of the 114th kit-6 script x2: both runs
  exit 0, byte-identical to the published output (md5
  509e95902f5a476f60cf222a6bdea3ec); the 113th kit-6 script
  thereby re-executed 4 more times and the 112th kit-1 8 more
  times, all byte-identical.
- THIRTEENTH structural variant (csv.reader parsing,
  Householder-QR OLS, quickselect median Theil-Sen,
  exact-Fraction weighted quantiles, math.fsum) re-derives every
  published line: k18 closure, 36 clean-pair rebuild (ledger 606
  cells exact, third column == primary dataset on 101
  MEASURED_THIRD rows), Theil-Sen, leave-two-out, seed-110
  bootstrap, seed/method sweep [5b], RNG-algorithm lines [5c],
  114th layers [6]/[6b], decision stability [7] (r608/r611/r617
  STABLE, r616/r644 borderline RETAINED, 16513 total 323.1M
  inside pre-registered [264M, 414M]), pool-LOO [8] (worst
  single-row move 6.68M, 2.068%), legal-conditioned model [9].
- NEW layers: (a) xoshiro256++ fifth non-MT generator (battery
  q95 12.892M, TS-in-CI True); (b) exact-rational LOO
  0.0191147529 / leave-two-out 0.0197344434 (36 + 630 Fraction
  refits); (c) ten-stream cross-generator battery-q95 dispersion:
  range [12.888M, 12.893M], spread 0.0047M, every stream >=
  2.107M below the 15M cap (447x below the decision margin);
  (d) boundary-distance audit (17 anchors min 4.82e-07, 606
  ledger cells min 3.95e-04).
- Negative controls A/B/C/D re-fired; E/F/G re-verified in the
  114th's published text; NEW published-text controls H
  ([11](d) dispersion endpoint) and I (clean-pair count) both
  detected.

FAILURES: 0; two consecutive runs byte-identical (determinism);
kit runtime ~19.8 s. Script md5 2e52eed4b32124c3504c0b9b2bf8e247,
output md5 85f52e9830a392806cbb39b3e49e65f5 (62 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The robustness results qualify the published planning
predictions only; they are not evidence about any verdict; no
measurement was made.

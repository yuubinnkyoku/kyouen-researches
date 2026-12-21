# n11 113th host (audit-only), kit 2: second-host verification of the 112th kit 3 (12643 completion pre-registration)

Experiment date: 2026-12-04. Long-term lane, 113th host execution,
second kit of the session. Profile identical to hosts 104-112:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 112th host's kit 3 pre-registered the falsifiable scoring
apparatus for run-order candidate 1 (the 12643 completion rows
529-544): the r529 determinism checkpoint (fresh pair must be A=B
and equal 10,897,398 exactly), the heuristic-constant provenance
closure (4,915,606 == r522's measured third), the
exchangeability band for the 16-row model-expected total
([76.9M, 127.9M], falsification outside [67.5M, 143.3M]), and
the cap-count band ([0,5] capped rows among 530-544). This kit
gives that pre-registration the second-host treatment:

1. re-verifies the 11 input git blob sha1s at current HEAD;
2. re-executes the 112th kit-3 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   9c5fb506bd4e35dfe73c1c30585201b5, exit 0);
3. rebuilds the analysis with a SIXTH structural variant (manual
   comma parsing; centered-sum OLS; statistics.median; a
   differently-expressed quantile; an exact-Fraction binomial
   tail) and regex-parses the PUBLISHED output text (no
   hardcoding): model line, class-history stats (min/q10/median/
   q90/max/mean), r529 rank 30/37, provenance (pred 4,264,780 ==
   fit(4,915,606), constant rank 16/37), 16-row anchoring, all
   three bootstrap lines, the pre-registered band and
   falsification threshold, the heuristic contrast (16 x
   4,264,780 = 68.2M) and the cap-count prediction;
4. re-fires the negative controls A/B/C/D under variant code.

## New robustness layers (not in the 112th chain)

- **Fourth RNG algorithm (xorshift64)**: exchangeability band
  P5 76.7M / P95 126.5M / P0.5 65.5M / P99.5 140.5M - inside the
  published falsification threshold's neighbourhood; the band is
  not an artifact of the three published generators.
- **MT trial-count sensitivity (5000 vs 2000 trials)**: P5/P95
  endpoints move 0.76M, tail endpoints 1.11M; the 5000-trial
  band stays inside the published falsification interval. Honest
  note: the 2000-trial P95 endpoint itself carries ~0.8M
  Monte-Carlo noise, which the falsification interval's width
  absorbs by design.
- **Exact-Fraction binomial tail**: P(X>=6) =
  3402213178482845078125/333446267951815307088493 ~=
  0.010203, reproducing the published float 0.0102 exactly to
  print precision.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 112th kit 3's pre-registration is now
two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it is not evidence about any verdict and no measurement was
made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `101a53a1f4e5d6f37424a954ae93a94a`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.

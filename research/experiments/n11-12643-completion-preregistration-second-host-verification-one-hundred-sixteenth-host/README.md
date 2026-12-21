# n11 116th host (audit-only), kit 2: second-host verification of the 115th kit 2 (12643-completion pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
second kit of the session. Profile identical to hosts 104-115:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 115th host's kit 2 verified the 114th 12643-completion
pre-registration publication (model line, history-LOO, half-split,
exact-tail fractions, xoshiro256++ band). This kit gives that
publication the same second-host treatment:

1. re-verifies the 19 input git blob sha1s at current HEAD and the
   115th kit-2 script/output/audit-log md5 and line-count claims;
2. re-executes the 115th kit-2 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the analysis with a FOURTEENTH structural variant:
   decimal.Decimal at prec 60 for the model (regex CSV splitting,
   centered-moment OLS, bisect-insort medians, Decimal.ln()
   ingress) and the Pascal-recurrence exact route for the
   binomial tails, then regex-parses the 115th's published text
   under print-convention string equality and the chain tolerance
   convention;
4. adds three NEW layers and re-fires the negative controls plus
   three new published-text controls.

## New robustness layers (not in the 112th-115th chain)

- **PCG32 as an eighth generator** (canonical 64-bit LCG + XSH-RR
  32-bit output, mod 37), 10000-trial band: P5 76.8M P50 100.5M
  P95 126.7M P0.5 65.3M P99.5 142.1M vs the MT 10000-trial band -
  core dev 0.360M (< 1.0M), tail dev 1.174M (< 2.0M).
- **Three-route exact identity**: P(X>=5/6/7) of Binomial(15, 5/37)
  agree across the Pascal-recurrence direct route, the math.comb
  direct route and the complement route (the 115th verified two
  routes).
- **Rounding-boundary distance audit under the decimal core**:
  min print-boundary distance 1.05e-06 over the 3 deterministic
  anchors (threshold 1e-7), matching the 115th's published value.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 115th kit 2 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the pre-registration verified here is a falsifiable
planning prediction and is not evidence about any verdict. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `efa21abaf089e18ed8cafa5f94025fb1`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.

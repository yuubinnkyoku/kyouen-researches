# 2027-01-02 0545z long-term lane: n11-12243 cross-lane xcheck batch 6 (397469+391755+405745, skip-ahead)

Second same-session batch of the 0545z long-term lane, continuing the
cross-lane remeasure series of the measurement-complete n11-12243
battery (63 keys, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/) after batch 4
(414394+414374+409461, commit 393cc667).

## Key selection: deliberate skip-ahead

The batch 4 README listed 411887/357110/353052 as the next three
lightest un-xchecked keys. This batch skips ahead past them and takes
397469 (6909711), 391755 (6954224), 405745 (6979681) instead:
the successor lane (0600z nominal) was presumed in flight on exactly
those three keys when batch 4 published (one batch per lane cadence),
and a same-keys race would duplicate a full batch of compute. If
411887/357110/353052 are still un-xchecked when a later lane reads
this, they remain the lightest and should go next.

## What was done

- Kit built fresh-cold from the pinned engines (jsreplay.js 845856...,
  third_impl.js 08ea958..., sha256-verified at driver start). 21
  processes: 3 keys x (1 legal probe + 4 gate passes @15M + 2 third
  runs @15M). Drive spanned 3 bash invocations (sandbox tool wall
  caps); skip-grep resume completed every process, zero data loss.
- Published rows fetched from main, git-blob-SHA verified 12/12
  byte-exact (local git blob sha1 vs GitHub API listing values).
- All three gate CSVs constructed from the published gate rows
  (none of these keys has a CSV in the battery kit input dir).

## Result: 21/21 node-exact vs published, ALL PASS first run

- 397469: legal 108==; gate g1-g4 @15M 4/4 node-exact 6909711
  result=2 LOSS == published pp1-pp4; third X/Y pair-identical
  result=2 expansion=8241475 ttHits=4208996 ttOv=4047329 clean.
- 391755: legal 115==; gate 4/4 node-exact 6954224 result=2; third
  pair-identical 8248630/4163626 ttOv=4054408 clean.
- 405745: legal 112==; gate 4/4 node-exact 6979681 result=2; third
  pair-identical 8455269/4360557 ttOv=4261079 clean.
- Verify G1..G5 ALL PASS first run (fail-closed stdlib verifier,
  published-vs-xcheck field-exact, tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 gate nodes, T2 third result->WIN,
  T3 legal derived, T4 published pp1 nodes); restore sha256-checked
  byte-identical (only self-referential tamper.log differs,
  disclosed); clean rerun ALL PASS exit 0.

12243 xcheck coverage: 15/63 by this lane's two batches plus the
prior four; the three skipped keys remain the lightest un-xchecked
if no other lane took them.

## Scope and epistemic state

Battery kit untouched, no runner launched, no verdicts consumed, no
adjudication. 11x11 empty board UNKNOWN. This xcheck is an
independent-verification statement about published measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

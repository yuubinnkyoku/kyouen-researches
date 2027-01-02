# 2027-01-02 0545z long-term lane: n11-12243 cross-lane xcheck batch 8 (402015+413065+385060, skip-ahead)

Fifth same-session batch of the 0545z long-term lane, continuing the
cross-lane remeasure series of the measurement-complete n11-12243
battery (63 keys, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/) after batch 4
(414394+414374+409461, commit 393cc667), skip-ahead batch 6
(397469+391755+405745, commit f17bea63), skip-ahead batch 7
(413974+230064+34102, commit 44094a32) and the reserved batch 5
(411887+357110+353052, commit 44edcd9a).

## Key selection: deliberate skip-ahead

The batch 5 README named 413619/349939/395741 as the lightest
un-xchecked keys. This batch skips ahead past them and takes 402015
(7337992), 413065 (7354177), 385060 (7355029) instead: the successor
lane (0700z nominal) was presumed in flight on exactly those three
keys when batch 5 published (one batch per lane cadence), and a
same-keys race would duplicate a full batch of compute. If
413619/349939/395741 are still un-xchecked when a later lane reads
this, they remain the lightest and should go next.

## What was done

- Kit built fresh-cold from the pinned engines (jsreplay.js 845856...,
  third_impl.js 08ea958..., sha256-verified at driver start). 21
  processes: 3 keys x (1 legal probe + 4 gate passes @15M + 2 third
  runs @15M). Drive spanned 5 bash invocations (sandbox tool wall
  caps); skip-grep resume completed every process, zero data loss,
  no partial-line artifacts.
- Published rows fetched from main, git-blob-SHA verified 12/12
  byte-exact (local git blob sha1 vs GitHub API listing values).
- gate-402015.csv and gate-385060.csv are byte-identical to the
  battery kit input CSVs with the same names (blob SHAs b7bc81a3 /
  788a3e9c verified); gate-413065.csv constructed from the published
  gate rows (no kit CSV exists for it).

## Result: 21/21 node-exact vs published, ALL PASS first run

- 402015: legal 110==; gate g1-g4 @15M 4/4 node-exact 7337992
  result=2 LOSS == published pp1-pp4; third X/Y pair-identical
  result=2 expansion=8651403 ttHits=4410757 ttOv=4457139 clean.
- 413065: legal 114==; gate 4/4 node-exact 7354177 result=2; third
  pair-identical 8762386/4244902 ttOv=4568103 clean.
- 385060: legal 115==; gate 4/4 node-exact 7355029 result=2; third
  pair-identical 8835119/4398547 ttOv=4640839 clean.
- Verify G1..G5 ALL PASS first run (fail-closed stdlib verifier,
  published-vs-xcheck field-exact, tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 gate nodes, T2 third result->WIN,
  T3 legal derived, T4 published pp1 nodes); restore sha256-checked
  byte-identical 4/4 OK; clean rerun ALL PASS exit 0.

12243 xcheck coverage: 24/63 by this lane's five batches plus the
prior four; 27/63 if the successor lane's presumed batch
(413619/349939/395741) also landed. The three skipped keys remain
the lightest un-xchecked if no other lane took them.

## Scope and epistemic state

Battery kit untouched, no runner launched, no verdicts consumed, no
adjudication. 11x11 empty board UNKNOWN. This xcheck is an
independent-verification statement about published measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

# 2027-01-02 0545z long-term lane: n11-12243 cross-lane xcheck batch 7 (413974+230064+34102, skip-ahead)

Third same-session batch of the 0545z long-term lane, continuing the
cross-lane remeasure series of the measurement-complete n11-12243
battery (63 keys, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/) after batch 4
(414394+414374+409461, commit 393cc667) and skip-ahead batch 6
(397469+391755+405745, commit f17bea63).

## Key selection: deliberate skip-ahead

The batch 4 README listed 411887/357110/353052 as the next three
lightest un-xchecked keys, and batch 6 already skipped past them once
on the successor-lane-in-flight presumption. This batch skips past
them again and takes 413974 (6985070), 230064 (7014309), 34102
(7028073) instead: the successor lane (0600z nominal) was presumed in
flight on exactly those three keys when batch 6 published (one batch
per lane cadence), and a same-keys race would duplicate a full batch
of compute. If 411887/357110/353052 are still un-xchecked when a later
lane reads this, they remain the lightest and should go next.

## What was done

- Kit built fresh-cold from the pinned engines (jsreplay.js 845856...,
  third_impl.js 08ea958..., sha256-verified at driver start). 21
  processes: 3 keys x (1 legal probe + 4 gate passes @15M + 2 third
  runs @15M). Drive spanned 3 bash invocations (sandbox tool wall
  caps; two gate processes interrupted mid-run at the wall cap and
  rerun by the skip-grep resume design); every output file
  line-complete, no partial-line artifacts.
- Published rows fetched from main, git-blob-SHA verified 12/12
  byte-exact (local git blob sha1 vs GitHub API listing values).
- All three gate CSVs constructed from the published gate rows in the
  11-field format (413974 also has a CSV in the battery kit input dir
  in the same format; 230064 and 34102 do not).

## Result: 21/21 node-exact vs published, ALL PASS first run

- 413974: legal 110==; gate g1-g4 @15M 4/4 node-exact 6985070
  result=2 LOSS == published pp1-pp4; third X/Y pair-identical
  result=2 expansion=8320511 ttHits=4339900 ttOv=4126294 clean.
- 230064: legal 106==; gate 4/4 node-exact 7014309 result=2; third
  pair-identical 8321804/4358963 ttOv=4127574 clean.
- 34102: legal 111==; gate 4/4 node-exact 7028073 result=2; third
  pair-identical 8445375/4323431 ttOv=4251156 clean.
- Verify G1..G5 ALL PASS first run (fail-closed stdlib verifier,
  published-vs-xcheck field-exact, tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 gate nodes, T2 third result->WIN,
  T3 legal derived, T4 published pp1 nodes); restore sha256-checked
  byte-identical 4/4 OK; clean rerun ALL PASS exit 0.

12243 xcheck coverage: 18/63 by this lane's three batches plus the
prior four; 21/63 if batch 5 (411887/357110/353052) also landed on a
parallel lane. The three skipped keys remain the lightest
un-xchecked if no other lane took them.

## Scope and epistemic state

Battery kit untouched, no runner launched, no verdicts consumed, no
adjudication. 11x11 empty board UNKNOWN. This xcheck is an
independent-verification statement about published measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

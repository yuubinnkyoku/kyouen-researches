# 2027-01-02 0545z long-term lane: n11-12243 cross-lane xcheck batch 4 (414394+414374+409461)

Fourth cross-lane remeasure batch of the measurement-complete n11-12243
battery (63 keys, experiment dir research/experiments/n11-12243-battery-1913z-20261229/),
continuing the 0500z/0515z/0530z batch series with the same kit pattern
and the same engine pins. Keys selected as the next three lightest
un-xchecked by gate nodes: 414394 (6525738), 414374 (6607699),
409461 (6608928).

## What was done

- Kit built fresh-cold from the pinned engines (jsreplay.js
  845856..., third_impl.js 08ea958..., both sha256-verified at driver
  start). 21 processes: 3 keys x (1 legal probe + 4 gate passes @15M +
  2 third runs @15M). The drive spanned 3 bash invocations (sandbox
  tool wall caps); the skip-grep resume design completed every process
  with zero data loss and no partial-line artifacts.
- Published rows fetched from main and git-blob-SHA verified 12/12
  byte-exact (local git blob sha1 vs GitHub API listing values).
- Gate CSVs: 409461 byte-identical to the battery kit input;
  414394/414374 constructed from the published gate rows
  (key,res,5,key_lo,key_hi,legal,0,0,0,0,0) - these two keys have no
  gate CSV in the battery kit input dir.

## Result: 21/21 node-exact vs published, ALL PASS first run

- 414394: legal 96==; gate g1-g4 @15M 4/4 node-exact 6525738 result=2
  LOSS == published pp1-pp4; third X/Y pair-identical result=2
  expansion=7839720 ttHits=4096894 ttOverwrites=3645943 clean == published.
- 414374: legal 105==; gate 4/4 node-exact 6607699 result=2; third
  pair-identical 8027961/4099239 ttOv=3833828 clean.
- 409461: legal 110==; gate 4/4 node-exact 6608928 result=2; third
  pair-identical 7859532/4074656 ttOv=3665526 clean.
- Verify G1..G5 ALL PASS first run (fail-closed stdlib verifier,
  published-vs-xcheck field-exact with tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 gate nodes, T2 third result->WIN,
  T3 legal derived, T4 published pp1 nodes); restore sha256-checked
  byte-identical (only self-referential tamper.log differs, disclosed);
  clean rerun ALL PASS exit 0.

12243 xcheck coverage after this batch: 12/63. Next three lightest
un-xchecked by gate nodes: 411887 (6804912), 357110 (6836449),
353052 (6847857).

## Scope and epistemic state

Battery kit untouched, no runner launched, no verdicts consumed, no
adjudication. 11x11 empty board UNKNOWN. This xcheck is an
independent-verification statement about published measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

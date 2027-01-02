# 2027-01-02 0545z long-term lane: n11-12243 cross-lane xcheck batch 5 (411887+357110+353052, the reserved batch)

Fourth same-session batch of the 0545z long-term lane, continuing the
cross-lane remeasure series of the measurement-complete n11-12243
battery (63 keys, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/) after batch 4
(414394+414374+409461, commit 393cc667), skip-ahead batch 6
(397469+391755+405745, commit f17bea63) and skip-ahead batch 7
(413974+230064+34102, commit 44094a32).

## Key selection: the reserved batch 5, race-checked before start

Batches 6 and 7 skipped past 411887/357110/353052 on the
successor-lane-in-flight presumption. Before starting this batch the
latest main was re-fetched: no other lane had published an xcheck of
these keys (the only commits mentioning them were this lane's own
skip-ahead notes), so this lane took its own reserved batch 5.
411887 (6804912), 357110 (6836449), 353052 (6847857) are the three
lightest un-xchecked keys. After this kit the lightest un-xchecked
are 413619 (7110373), 349939 (7110618), 395741 (7200668).

## What was done

- A sandbox environment reset mid-session removed the earlier local
  batch workspaces (b4/b6/b7); the pinned engines and the
  driver/verifier templates were recovered from the published batch 7
  kit on main and sha256-pin re-verified before use. Kit built
  fresh-cold from the pinned engines (jsreplay.js 845856...,
  third_impl.js 08ea958...). 21 processes: 3 keys x (1 legal probe +
  4 gate passes @15M + 2 third runs @15M). Drive spanned 4 bash
  invocations (sandbox tool wall caps); skip-grep resume completed
  every process, zero data loss, no partial-line artifacts.
- Published rows fetched from main, git-blob-SHA verified 12/12
  byte-exact (local git blob sha1 vs GitHub API listing values).
- gate-411887.csv is byte-identical to the battery kit input CSV with
  the same name (blob SHA 4ac5fe07 verified); gate-357110.csv and
  gate-353052.csv constructed from the published gate rows (no kit
  CSVs exist for them).

## Result: 21/21 node-exact vs published, ALL PASS first run

- 411887: legal 115==; gate g1-g4 @15M 4/4 node-exact 6804912
  result=2 LOSS == published pp1-pp4; third X/Y pair-identical
  result=2 expansion=8159337 ttHits=4131326 ttOv=3965188 clean.
- 357110: legal 110==; gate 4/4 node-exact 6836449 result=2; third
  pair-identical 8289632/4167677 ttOv=4095397 clean.
- 353052: legal 111==; gate 4/4 node-exact 6847857 result=2; third
  pair-identical 8128881/4186087 ttOv=3934783 clean.
- Verify G1..G5 ALL PASS first run (fail-closed stdlib verifier,
  published-vs-xcheck field-exact, tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 gate nodes, T2 third result->WIN,
  T3 legal derived, T4 published pp1 nodes); restore sha256-checked
  byte-identical 4/4 OK; clean rerun ALL PASS exit 0.

12243 xcheck coverage: 21/63. Lightest un-xchecked next: 413619
(7110373), 349939 (7110618), 395741 (7200668).

## Scope and epistemic state

Battery kit untouched, no runner launched, no verdicts consumed, no
adjudication. 11x11 empty board UNKNOWN. This xcheck is an
independent-verification statement about published measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

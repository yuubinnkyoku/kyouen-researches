# n11-12016 remeasure xcheck (0455z, 2027-01-01) - third-party independent re-measurement

Third-party REMEASURE-type xcheck of two keys from the COMPLETED
n11-12016 battery (63/63 LOSS(2) closure, 33b8da16 + 41176839,
0115z long-term lane), anticipated by the 0115z closure note
("third-party xcheckは別レーンが実施する可能性あり, 9399/12124/
14672/6526/34848の前例に従い"). Distinct from the closure
publish-path xcheck (n11-12016-closure-xcheck-0250z-20270101,
60947cee, parse-only): this session RE-MEASURES two keys fresh-cold
in a new process tree and compares node-exact against the published
canonical rows.

## Keys (published priority order, positions 62 and 63 of the keyset)

- 368312 (key 1162069441349943296:33, legal 107): ck40 d16f362c,
  gate 4/4 node-exact 8,395,482 result=2 @15M, third A/B
  pair-identical 9,812,047/5,198,102 ttOv 5,617,744 clean.
- 54905 (key 10376434278949978112:33, legal 102): ck40 d16f362c,
  gate 4/4 node-exact 3,355,466 result=2 @15M, third A/B
  pair-identical 3,860,724/2,142,821 ttOv 249,882 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from the in-sandbox 31764 kit and
  sha-verified against the published 12016 MANIFEST pins (identical).
- Per key: legal probe (third cap=1) -> derived legal compared to
  the published legal; gate x1-x4 @15M fresh-cold (4 independent
  node processes); third X/Y @15M (2 independent node processes).
- X/Y tags distinguish this lane's rows from the battery's A/B.
- Comparison: node-exact on all replay fields (result, nodes, legal,
  budget, key_lo, key_hi) and all third fields except tag and
  wall_s, vs the published canonical rows fetched from main this
  session (post-closure state).

## Disclosure: initial gate csv format incident

The first gate attempt (04:55:09-04:55:10Z) produced
"replay_done rows=0" blocks: this session's xcheck_one.sh initially
wrote the gate csv with 10 fields instead of the measure_one format's
11 (a trailing 0 was missing), so jsreplay parsed no replay rows.
The invalid rows=0 blocks were discarded from output/xcheck-gate.txt
(kept in output/run-368312.log / run-54905.log as the honest record),
the printf was fixed to the published 11-field format
('kid,res,5,lo,hi,legal,0,0,0,0,0'), and the gate x1-x4 passes were
re-run from scratch at 04:59:11Z. The legal probes and third X/Y
passes were unaffected (they take --lo/--hi/--legal directly) and
were NOT re-run: their first-run rows stand.

## Result

ALL GATES PASS (scripts/xcheck_verify_12016.py, G1..G6, exit 0):

- 368312: legal 107 derived=expected; gate x1-x4 @15M 4/4
  node-exact 8,395,482 result=2 == published; third X/Y
  pair-identical 9,812,047/5,198,102 result=2, ttOverwrites
  5,617,744, clean == published. 6/6 node-exact IDENTICAL.
- 54905: legal 102 derived=expected; gate x1-x4 @15M 4/4
  node-exact 3,355,466 result=2 == published; third X/Y
  pair-identical 3,860,724/2,142,821 result=2, ttOverwrites
  249,882, clean == published. 6/6 node-exact IDENTICAL.

Twelve fresh-cold independent node processes (4 gate + 2 third per
key) reproduce the published 12016 closure rows node-for-node.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck consumes no verdicts and
changes no adjudication: all rows remain adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right. A
node-exact match here is an independent-verification statement about
the published 12016 measurement evidence, not a verdict.

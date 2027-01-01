# n11-31764 923940 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, THIRD in-band cross-battery xcheck (31542 prior)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 923940 (verdict row in costchild-verdict-31764.csv,
done 00:40:27Z, published at ck2 4d97d706 by the battery's first runner
r1): the battery's STANDARD @15M archetype (gate pp1-pp4 @15M deciding
tier result=2; third A/B @15M pair-identical result=2 clean, no
escalation). 923940 is dual-service {31542,31764}: the same
deciding-tier rows were also measured by battery 31542 and published in
its kit (n11-31542-battery-0830z-20261219, done 08:25:46Z on 2026-12-19;
the ck2 publish already declared the same-engine prior cross-kit
node-exact). This xcheck checks the fresh 31764-line remeasure against
BOTH the published 31764 rows (G4) and the 31542 prior rows (G6) -
the THIRD in-band cross-battery xcheck, extending the in-band G6
coverage of 905001 (30688 prior) and 926832 (31762 prior). Companion
to the published 328952 / 926834 / 926824 / 925556 (0720z), 418735
(0605z), 918433 (0610z), 495348 (0830z), 774395 (0900z), 926803
(0930z), 887283 (1000z), 916578 (1030z), 547568 / 5880 / 901584
(1045z), 872738 / 229273 (1045z cont), 818474 / 743088 / 600093 /
872738 / 905001 / 926832 / 712150 / 896422 / 924200 (1120z) xchecks.
This lane's measurement order was 818474 -> 743088 -> 600093 ->
872738 -> 905001 -> 926832 -> 712150 -> 896422 -> 924200 -> 923940.

## Key

- 923940 (key 1152921504606848000:201359360, legal 96, quads
  95,670; atypical key_hi 201359360, checked in every row),
  standard @15M archetype: gate pp1-pp4 @15M 4/4 node-exact
  3,489,877 result=2 (deciding tier @15M, res15=2); third A/B @15M
  pair-identical result=2 expansion 4,020,205 / ttHits 2,221,293 /
  ttOverwrites 289,706 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (923940,res,5,1152921504606848000,201359360,96,0,0,0,0,0; the
  battery ships this exact csv in its input/).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1452 / third 296 / legal
  115 / done 50 bytes) AND vs the 31542 prior rows extracted from
  the 31542 kit's merged raw-gate-passes.txt / raw-third.txt
  (prior/xkit-31542-prior-*; 16 gate lines / 2 third lines).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_923940.py, G1..G6, exit 0)

- G1 legal: derived 96 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 3,489,877 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=4,020,205
  ttHits=2,221,293 ttOverwrites=289,706 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.
- G6 cross-battery prior comparison: xcheck rows field-exact vs the
  31542 prior rows (gate pp1-pp4 / third A,B) excluding tag and
  wall_s -- the fresh 31764-line remeasure, the published 31764
  rows and the 31542 prior rows all agree field-for-field.

7/7 measurement processes node-exact IDENTICAL vs BOTH the
published 31764 rows and the 31542 prior rows. Wall times: gate
39-40s per pass, third 27.1-27.3s (published 37-41s / 27.6-28.3s;
31542 prior 16-17s / 11.8s; host speed differs); wall_s excluded
from all node-exact comparisons.

Tamper tests 5/5 fail-closed (gate g1 nodes +1, third X result
2->1, legal 96->95, published pp1 nodes +1, prior-31542 pp1 nodes
+1); outputs restored byte-identical and the clean verify re-run
ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from this lane's published 905001
  template (the in-band G6 archetype) by a controlled constant
  substitution with a COMPLETE post-port diff review (every
  KID/LO/HI/legal/gate-nodes/third-triple/ttOv/done-prefix/prior-
  battery constant verified; the 5880 sed lesson addressed by
  explicit diff + docstring rewrite); the script passed ALL GATES
  on its first run against the fresh measurements.
- Coverage after this session's 10 kits (818474, 743088, 600093,
  872738, 905001, 926832, 712150, 896422, 924200, 923940): 25
  xcheck kits / 24 distinct keys of 55 keys done in the battery as
  of ck35 (11:04:51Z; no battery publish since). All three in-band
  same-engine priors with published rows (30688 via 905001, 31762
  via 926832, 31542 via this kit) now have third-party G6 coverage.
  Remaining dual-service key without xcheck: 926836 (fresh-cold
  dual).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 923940 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes and
matches the 31542 prior rows field-for-field. It is NOT a verdict.
WIN/LOSS adjudication is the chain owner's exclusive right.

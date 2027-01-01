# n11-31764 926832 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, SECOND in-band cross-battery xcheck (dual-service 31762 prior)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 926832 (verdict row in costchild-verdict-31764.csv,
done 01:03:53Z): the battery's STANDARD @15M archetype (gate pp1-pp4
@15M deciding tier result=2; third A/B @15M pair-identical result=2
clean, no escalation). This key is DUAL-SERVICE {31762,31764}: the
same deciding-tier rows were also measured by battery 31762 and
published in its kit (prior/xkit-31762-prior-*; 31762 ck1 7eda7947,
2026-12-31 23:0xZ). SECOND in-band cross-battery xcheck of this
session (after 905001/30688): with this kit BOTH in-band same-engine
priors of the battery (30688 via 905001, 31762 via 926832) have
third-party G6 coverage, alongside the out-of-band precedent
(901584/30409, 1045z lane). The fresh 31764-line remeasure is
compared field-exact against BOTH the published 31764 rows (G4) and
the 31762 prior rows (G6), tag and wall_s excluded. Companion to the
published 328952 / 926834 / 926824 / 925556 (0720z lane), 418735
(0605z), 918433 (0610z), 495348 (0830z), 774395 (0900z), 926803
(0930z), 887283 (1000z), 916578 (1030z), 547568 / 5880 / 901584 /
872738 / 229273 (1045z), 818474 / 743088 / 600093 / 872738-second-
lane / 905001 (1120z) xchecks.

## Key

- 926832 (key 1152921505680589824:134250496, legal 108, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 7,917,738 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 9,404,656 /
  ttHits 4,796,917 / ttOverwrites 5,210,360 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (926832,res,5,1152921505680589824,134250496,108,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  batteries' pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1444 / third 294 / legal
  116 / done 50 bytes) AND vs the 31762 prior rows fetched from
  main this session (prior/gate 1444 / third 294 bytes); all six
  local copies blob-sha-verified identical to the fetched files.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_926832.py, G1..G6, exit 0)

- G1 legal: derived 108 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 7,917,738 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=9,404,656
  ttHits=4,796,917 ttOverwrites=5,210,360 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.
- G6 cross-battery prior comparison: all 4 gate rows and both third
  rows field-exact vs the 31762 prior rows (tag, wall_s excluded);
  prior A/B pair-identical (2,9404656,4796917). The fresh
  31764-line remeasure, the published 31764 rows and the 31762
  prior rows agree field-for-field: two same-band batteries and a
  third-party lane all reproduce the same deciding-tier evidence.

7/7 measurement processes node-exact IDENTICAL vs both the
published 31764 rows and the 31762 prior rows. Wall times: gate
96-103s per pass, third 65.4-66.0s (31764 published 98-106s /
64.9-66.3s; 31762 prior 105-151s / 95.6-101.9s; host speed
differs); wall_s excluded from all node-exact comparisons.

Tamper tests 5/5 fail-closed (gate g1 nodes +1, third X result
2->1, legal 108->107, published pp1 nodes +1, prior-31762 pp1
nodes +1 -- the last covering the G6 gate); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch either battery's kit directory, does
  NOT launch any battery runner, does NOT consume verdicts, and
  does NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from this lane's 905001 script
  (G6 template) by a controlled constant substitution with a
  COMPLETE post-port diff review plus a docstring provenance fix
  (31762 ck1 7eda7947, not the 30688 ck citation); the script
  passed ALL GATES on its first run against the fresh measurements.
- Coverage after this session's 6 kits: 21 xcheck kits / 20
  distinct keys of 55 keys done in the battery as of ck35
  (11:04:51Z). Dual-service xchecks: 901584 (out-of-band 30409),
  905001 (in-band 30688), 926832 (in-band 31762). Remaining
  dual-service keys without xcheck: 923940 (31542 prior),
  926836 (fresh-cold dual).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 926832 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes,
and agrees field-for-field with a second same-band battery's (31762)
published rows for the same key. It is NOT a verdict. WIN/LOSS
adjudication is the chain owner's exclusive right.

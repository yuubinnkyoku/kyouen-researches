# n11-31764 905001 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, FIRST IN-BAND cross-battery xcheck (dual-service 30688 prior)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 905001 (verdict row in costchild-verdict-31764.csv,
done 01:34:12Z): the battery's STANDARD @15M archetype (gate pp1-pp4
@15M deciding tier result=2; third A/B @15M pair-identical result=2
clean, no escalation). This key is DUAL-SERVICE {30688,31764}: the
same deciding-tier rows were also measured by battery 30688 and
published in its kit (prior/xkit-30688-prior-*; 30688 ck5 a0b480d3,
21:51Z 2026-12-31). This is the FIRST IN-BAND cross-battery xcheck:
the 901584 precedent (1045z lane) verified an OUT-of-band prior
(30409); this kit extends the G6 cross-battery gate to a prior
measured by another battery of the SAME u63 band, so the fresh
31764-line remeasure is compared field-exact against BOTH the
published 31764 rows AND the 30688 prior rows. The atypical key_hi
70368744177664 is checked in every row. Companion to the published
328952 / 926834 / 926824 / 925556 (0720z lane), 418735 (0605z),
918433 (0610z), 495348 (0830z), 774395 (0900z), 926803 (0930z),
887283 (1000z), 916578 (1030z), 547568 / 5880 / 901584 / 872738 /
229273 (1045z), 818474 / 743088 / 600093 / 872738-second-lane (1120z)
xchecks.

## Key

- 905001 (key 1152923704166974464:70368744177664, legal 106, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 10,026,449 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 11,901,876 /
  ttHits 6,012,781 / ttOverwrites 7,707,572 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (905001,res,5,1152923704166974464,70368744177664,106,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  batteries' pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 294 / legal
  116 / done 50 bytes) AND vs the 30688 prior rows fetched from
  main this session (prior/gate 1456 / third 294 bytes); all six
  local copies blob-sha-verified identical to the fetched files.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_905001.py, G1..G6, exit 0)

- G1 legal: derived 106 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 10,026,449 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=11,901,876
  ttHits=6,012,781 ttOverwrites=7,707,572 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.
- G6 cross-battery prior comparison: all 4 gate rows and both third
  rows field-exact vs the 30688 prior rows (tag, wall_s excluded);
  prior A/B pair-identical (2,11901876,6012781). The fresh
  31764-line remeasure, the published 31764 rows and the 30688
  prior rows agree field-for-field: two same-band batteries and a
  third-party lane all reproduce the same deciding-tier evidence.

7/7 measurement processes node-exact IDENTICAL vs both the
published 31764 rows and the 30688 prior rows. Wall times: gate
129-131s per pass, third 82.9-83.1s (31764 published 129-142s /
83.4-88.4s; 30688 prior 127-135s / 79.4-80.3s; host speed differs);
wall_s excluded from all node-exact comparisons.

Tamper tests 5/5 fail-closed (gate g1 nodes +1, third X result
2->1, legal 106->105, published pp1 nodes +1, prior-30688 pp1
nodes +1 -- the last covering the G6 gate); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch either battery's kit directory, does
  NOT launch any battery runner, does NOT consume verdicts, and
  does NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script is a full-rewrite extension of this lane's
  818474 script with the G6 prior block (901584 template lineage);
  constants reviewed against both batteries' published raws; the
  script passed ALL GATES on its first run against the fresh
  measurements.
- Coverage after this session's 5 kits: 20 xcheck kits / 19
  distinct keys of 55 keys done in the battery as of ck35
  (11:04:51Z). Dual-service keys xchecked: 901584 (30409 prior,
  out-of-band), 905001 (30688 prior, in-band). Remaining
  dual-service keys without xcheck: 923940 (31542), 926832 (31762),
  926836 (fresh-cold dual), 916578 (31157, already xchecked
  without G6), 547568/887283/495348 (fresh-cold duals).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 905001 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes,
and agrees field-for-field with a second same-band battery's (30688)
published rows for the same key. It is NOT a verdict. WIN/LOSS
adjudication is the chain owner's exclusive right.

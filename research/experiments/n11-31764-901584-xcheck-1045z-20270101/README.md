# n11-31764 901584 third-party xcheck (1045z, 2027-01-01) - standard @15M archetype, first cross-battery xcheck

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 901584 (verdict row in costchild-verdict-31764.csv,
done 00:41:27Z): the OTHER r1 first-wave key (launched 00:32:57Z,
measured second) and its STANDARD @15M archetype (gate pp1-pp4 @15M
deciding tier result=2; third A/B @15M pair-identical result=2 clean,
no escalation). Second xcheck of an r1-produced key, completing the
r1 first-wave pair (547568 + 901584).

FIRST CROSS-BATTERY xcheck: this key is dual-service -- the same
deciding-tier rows were also measured by battery 30409 and published
in its kit (prior/xkit-30409-prior-*). This verify therefore checks
the fresh 31764-line remeasure against BOTH the published 31764 rows
(G4) and the 30409 prior rows (G6), field-exact excluding tag and
wall_s. Companion to the published 328952 / 926834 / 926824 / 925556
(0720z lane), 418735 (0605z), 918433 (0610z), 495348 (0830z),
774395 (0900z), 926803 (0930z), 887283 (1000z), 916578 (1030z),
547568 and 5880 (1045z) xchecks. This is the 14th xcheck kit / 14th
distinct key.

## Key

- 901584 (key 1152921504606848000:134316032, legal 98, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 7,574,845 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 9,031,268 /
  ttHits 4,663,983 / ttOverwrites 4,836,976 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (901584,res,5,1152921504606848000,134316032,98,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @15M (full deciding tier); third X/Y @15M
  (deciding tier, pair). 7 measurement processes. g*/X/Y tags
  distinguish this lane's rows from the battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1440 / third 290 / legal
  115 / done 50 bytes) AND vs the 30409 prior rows fetched from
  main this session (prior/gate 1440 / third 290 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_901584.py, G1..G6, exit 0)

- G1 legal: derived 98 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 7,574,845 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=9,031,268
  ttHits=4,663,983 ttOverwrites=4,836,976 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.
- G6 cross-battery prior comparison: all 4 gate rows and both third
  rows field-exact vs the 30409 prior rows (tag, wall_s excluded);
  prior A/B pair-identical (2,9031268,4663983). The fresh
  31764-line remeasure, the published 31764 rows and the 30409
  prior rows agree field-for-field: two independent batteries and
  a third-party lane all reproduce the same deciding-tier evidence.

7/7 measurement processes node-exact IDENTICAL vs both the
published 31764 rows and the 30409 prior rows. Wall times: gate
41-42s per pass, third 26.5-27.4s (published 93-99s / 60.9-62.3s;
30409 prior 38-40s / 25.0-25.5s; host speed differs); wall_s
excluded from all node-exact comparisons.

Tamper tests 5/5 fail-closed (gate g1 nodes +1, third X result
2->1, legal 98->97, published pp1 nodes +1, prior-30409 pp1 nodes
+1 -- the last covering the new G6 gate); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from the 547568 template by full
  rewrite with a complete constant diff review (the 5880 lesson:
  every KID/LO/HI/legal/nodes/third/ttOv/done-prefix constant
  verified changed; quads=95670 check added to G3); no
  measurement-affecting corrections were needed and the script
  passed ALL GATES on its first run.
- Coverage after this kit: 14 xcheck kits / 14 distinct keys
  (328952, 418735, 495348, 547568, 5880, 774395, 887283, 916578,
  918433, 901584, 925556, 926803, 926824, 926834) of 55 keys done
  in the battery as of ck35 (11:04:51Z). Both r1 first-wave keys
  are now xchecked. Per-archetype and per-provenance coverage
  (standard, third-escalation, gate-escalation, 30M-battery,
  deep-trap WIN, post-reset chain, mixed-provenance resume,
  owner-produced bridge, r1/r4/r6/r8/r9-produced, cross-battery
  dual-service) remains the primary independent-verification
  asset.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 901584 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes,
and agrees field-for-field with a second battery's (30409) published
rows for the same key. It is NOT a verdict. WIN/LOSS adjudication is
the chain owner's exclusive right.

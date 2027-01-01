# n11-31764 872738 third-party xcheck (1045z, 2027-01-01) - standard @15M archetype, first r10-produced key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 872738 (verdict row in costchild-verdict-31764.csv,
done 11:01:12Z, published at ck35 6be4542e by the battery's CURRENT
runner r10): the battery's STANDARD @15M archetype (gate pp1-pp4
@15M deciding tier result=2; third A/B @15M pair-identical result=2
clean, no escalation). FIRST xcheck of an r10-produced key,
extending per-provenance coverage to every runner era of the
battery (r1, r4, r6/r7, r8, r9, r10). Companion to the published
328952 / 926834 / 926824 / 925556 (0720z-0750z lane), 418735 (0605z),
918433 (0610z), 495348 (0830z), 774395 (0900z), 926803 (0930z),
887283 (1000z), 916578 (1030z), 547568 / 5880 / 901584 (1045z)
xchecks. This is the 15th xcheck kit / 15th distinct key.

## Key

- 872738 (key 1152939096792892416:134250496, legal 110, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 10,457,729 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 12,402,604 /
  ttHits 6,204,970 / ttOverwrites 8,208,300 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the battery MANIFEST
  pins (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (872738,res,5,1152939096792892416,134250496,110,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 296 / legal
  116 / done 50 bytes; local copies blob-sha-verified identical to
  the fetched files).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_872738.py, G1..G5, exit 0)

- G1 legal: derived 110 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 10,457,729 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=12,402,604
  ttHits=6,204,970 ttOverwrites=8,208,300 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 57-59s per pass, third 36.7-37.1s
(published 140-148s / 85.2-85.9s; this host class is faster);
wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 110->109, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- Process disclosure: the first legal-probe attempt was
  mistakenly invoked WITH --legal=110, which makes the engine
  echo the given legal instead of deriving it (row differs from
  the published derived-legal format). Redone without the flag
  per protocol; the derived row is byte-identical to the
  published legal row. Both attempts are in the run log; no
  gate/third measurement was affected.
- The verify script was rewritten from the 901584 template with a
  complete constant diff review (every KID/LO/HI/legal/nodes/
  third/ttOv/done-prefix constant verified changed; the G6
  cross-battery prior block removed -- 872738 has no 30409
  prior, the 30409 battery covered 901584/901587/901588 only);
  passed ALL GATES on its first run.
- Coverage after this kit: 15 xcheck kits / 15 distinct keys
  (328952, 418735, 495348, 547568, 5880, 774395, 872738, 887283,
  916578, 918433, 901584, 925556, 926803, 926824, 926834) of 55
  keys done in the battery as of ck35 (11:04:51Z). Every runner
  era now has at least one third-party xcheck: r1 (547568,
  901584), r4 (418735, 926803, 926824, 926834, 918433), r6/r7
  (328952, 925556), r8 (495348, 774395, 887283, 916578), r9
  posthumous (5880), r10 (872738).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 872738 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

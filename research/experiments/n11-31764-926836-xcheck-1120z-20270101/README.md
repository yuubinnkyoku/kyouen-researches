# n11-31764 926836 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, {31764,31765} fresh-cold no-kit dual; dual-service coverage complete

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 926836 (verdict row in costchild-verdict-31764.csv,
done 00:54:52Z, published at ck4 cc4f7a77 by the battery's first runner
r1): the battery's STANDARD @15M archetype (gate pp1-pp4 @15M deciding
tier result=2; third A/B @15M pair-identical result=2 clean, no
escalation). 926836 is the battery's {31764,31765} fresh-cold no-kit
dual: the 31765 side has no published kit rows, so this is a standard
G1..G5 xcheck of the 31764 published rows. With this kit EVERY
dual-service key of the battery has third-party xcheck coverage
(905001: 30688 prior in-band; 926832: 31762 prior in-band; 923940:
31542 prior in-band; 926836: no-kit dual, 31764 side covered here).
Companion to the published 328952 / 926834 / 926824 / 925556 (0720z),
418735 (0605z), 918433 (0610z), 495348 (0830z), 774395 (0900z),
926803 (0930z), 887283 (1000z), 916578 (1030z), 547568 / 5880 /
901584 (1045z), 872738 / 229273 (1045z cont), 818474 / 743088 /
600093 / 872738 / 905001 / 926832 / 712150 / 896422 / 924200 / 923940
(1120z) xchecks. This lane's measurement order was 818474 -> 743088
-> 600093 -> 872738 -> 905001 -> 926832 -> 712150 -> 896422 -> 924200
-> 923940 -> 926836.

## Key

- 926836 (key 1152921504607896576:134250496, legal 106, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 11,248,800 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 13,495,205 /
  ttHits 6,590,293 / ttOverwrites 9,300,901 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (926836,res,5,1152921504607896576,134250496,106,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 297 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_926836.py, G1..G5, exit 0)

- G1 legal: derived 106 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 11,248,800 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=13,495,205
  ttHits=6,590,293 ttOverwrites=9,300,901 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 146-147s per pass, third 91.2-91.6s
(published 139-167s / 95.8-106.9s; comparable host class); wall_s
excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 106->105, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from this lane's published 818474
  template by a controlled constant substitution with a COMPLETE
  post-port diff review (every KID/LO/legal/gate-nodes/third-
  triple/ttOv/done-prefix constant verified; the 5880 sed lesson
  addressed by explicit diff + docstring rewrite); the script
  passed ALL GATES on its first run against the fresh measurements.
- Coverage after this session's 11 kits (818474, 743088, 600093,
  872738, 905001, 926832, 712150, 896422, 924200, 923940, 926836):
  26 xcheck kits / 25 distinct keys of 55 keys done in the battery
  as of ck35 (11:04:51Z; no battery publish since). Dual-service
  coverage is now COMPLETE: all four dual-service keys of the
  battery have third-party xcheck coverage (905001, 926832, 923940
  with in-band G6; 926836 standard, no-kit dual).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 926836 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

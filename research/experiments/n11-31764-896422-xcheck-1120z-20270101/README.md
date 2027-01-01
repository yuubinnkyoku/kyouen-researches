# n11-31764 896422 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, ck32 post-reset remeasure provenance key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 896422 (verdict row in costchild-verdict-31764.csv,
done 10:31:43Z, published at ck32 17ba434f by the 1030z long-term lane):
the battery's STANDARD @15M archetype (gate pp1-pp4 @15M deciding tier
result=2; third A/B @15M pair-identical result=2 clean, no escalation).
896422 was originally measured by runner r9 but its raws were lost when
an environment reset killed the r9 in-flight raws; the ck32 post-reset
remeasure (r10) re-measured it fresh-cold and published the rows. This
xcheck is the independent third-party confirmation of those published
rows. Companion to the published 328952 / 926834 / 926824 / 925556
(0720z), 418735 (0605z), 918433 (0610z), 495348 (0830z), 774395
(0900z), 926803 (0930z), 887283 (1000z), 916578 (1030z), 547568 /
5880 / 901584 (1045z), 872738 / 229273 (1045z cont), 818474 / 743088 /
600093 / 872738 / 905001 / 926832 / 712150 (1120z) xchecks. This lane's
measurement order was 818474 -> 743088 -> 600093 -> 872738 -> 905001 ->
926832 -> 712150 -> 896422.

## Key

- 896422 (key 1152921573326324736:134250496, legal 102, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 8,847,962 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 10,288,932 /
  ttHits 5,448,167 / ttOverwrites 6,094,628 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (896422,res,5,1152921573326324736,134250496,102,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1452 / third 296 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_896422.py, G1..G5, exit 0)

- G1 legal: derived 102 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 8,847,962 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=10,288,932
  ttHits=5,448,167 ttOverwrites=6,094,628 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 110-113s per pass, third 73.3-73.6s
(published 110-114s / 71.3-71.4s; comparable host class); wall_s
excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 102->101, published pp1 nodes +1); outputs restored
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
- Coverage after this session's 8 kits (818474, 743088, 600093,
  872738, 905001, 926832, 712150, 896422): 23 xcheck kits / 22
  distinct keys of 55 keys done in the battery as of ck35
  (11:04:51Z; no battery publish since). The ck32 post-reset
  remeasure provenance key is now covered by third-party
  remeasurement. Remaining dual-service keys without xcheck: 923940
  (31542 prior), 926836 (fresh-cold dual).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 896422 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

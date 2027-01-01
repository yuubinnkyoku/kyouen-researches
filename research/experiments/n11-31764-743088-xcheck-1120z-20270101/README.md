# n11-31764 743088 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, r10 ck35 batch

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 743088 (verdict row in costchild-verdict-31764.csv,
done 11:03:17Z, published at ck35 6be4542e by the battery's CURRENT
runner r10): the battery's STANDARD @15M archetype (gate pp1-pp4 @15M
deciding tier result=2; third A/B @15M pair-identical result=2 clean,
no escalation). 743088 was published in the same ck35 batch as the two
keys whose in-flight partial rows were found in the merged
raw-gate-passes.txt by the 1045z main-state audit (872738, 818474);
its own rows were complete at snapshot time. Second r10-produced key
xcheck of this session (after 818474; measurement order 818474 ->
743088 -> 872738 -> 600093). Companion to the published 328952 /
926834 / 926824 / 925556 (0720z lane), 418735 (0605z), 918433
(0610z), 495348 (0830z), 774395 (0900z), 926803 (0930z), 887283
(1000z), 916578 (1030z), 547568 / 5880 / 901584 / 872738 / 229273
(1045z) xchecks.

## Key

- 743088 (key 1152991873351025664:134250496, legal 106, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 5,441,091 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 6,399,062 /
  ttHits 3,386,720 / ttOverwrites 2,213,668 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (743088,res,5,1152991873351025664,134250496,106,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1444 / third 294 / legal
  116 / done 50 bytes; local copies blob-sha-verified identical to
  the fetched files, 16/16 across this session's 4 kits).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_743088.py, G1..G5, exit 0)

- G1 legal: derived 106 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 5,441,091 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=6,399,062
  ttHits=3,386,720 ttOverwrites=2,213,668 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 66-67s per pass, third 43.1-43.6s (published
64-68s / 47.5-47.8s; host speed differs); wall_s excluded from all
node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 106->105, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from this lane's 818474 script
  (itself the 1045z 901584 template with a complete constant-diff
  review) by a controlled constant substitution with a COMPLETE
  post-port diff review; the script passed ALL GATES on its first
  run against the fresh measurements.
- Coverage after this session's 4 kits (818474, 743088, 872738,
  600093): 19 xcheck kits / 18 distinct keys (the 1045z lane's
  872738 kit 954799dc and this lane's 872738 kit are two
  independent kits for the same key) of 55 keys done in the
  battery as of ck35 (11:04:51Z).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 743088 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

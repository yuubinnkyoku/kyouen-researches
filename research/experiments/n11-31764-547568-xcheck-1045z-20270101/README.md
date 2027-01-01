# n11-31764 547568 third-party xcheck (1045z, 2027-01-01) - standard @15M archetype, first r1-produced key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 547568 (verdict row in costchild-verdict-31764.csv,
done 00:36:47Z): the battery's FIRST measured key (runner r1 first
wave, launched 00:32:57Z) and its STANDARD @15M archetype (gate
pp1-pp4 @15M deciding tier result=2; third A/B @15M pair-identical
result=2 clean, no escalation). First xcheck of an r1-produced key:
its rows have the battery's longest provenance chain (published at
ck1, carried unchanged through five env-deaths and every kit
reconstruction). Companion to the published 328952 / 926834 / 926824 /
925556 (0720z lane), 418735 (0605z), 918433 (0610z), 495348 (0830z),
774395 (0900z), 926803 (0930z), 887283 (1000z) and 916578 (1030z)
xchecks.

## Key

- 547568 (key 1152921504606848000:134250560, legal 104, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 3,577,517 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 4,097,261 /
  ttHits 2,319,594 / ttOverwrites 327,791 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (547568,res,5,1152921504606848000,134250560,104,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @15M (full deciding tier); third X/Y @15M
  (deciding tier, pair). 7 measurement processes. g*/X/Y tags
  distinguish this lane's rows from the battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1444 / third 292 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_547568.py, G1..G5, exit 0)

- G1 legal: derived 104 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 3,577,517 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=4,097,261
  ttHits=2,319,594 ttOverwrites=327,791 clean == published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 18s per pass, third 13.3-13.7s (published
40-44s / 29.5-29.9s; this host class is faster); wall_s excluded
from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 104->103, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script passed ALL GATES on its first run
  (strip(strip(r,2),10) wall_s exclusion and done-row prefix match
  adopted from the start per the 926803 lesson); no
  measurement-affecting corrections were needed.
- Coverage accounting correction (record, not measurement): the
  published 1030z 916578 xcheck README/log state that after the
  916578 kit "every unxchecked published key of the battery has
  been xchecked EXCEPT 918433 (deferred, host-infeasible)". Both
  halves are inaccurate: the 918433 xcheck kit
  (n11-31764-918433-xcheck-0610z-20270101, commit 6cd88b70,
  06:27Z, 7/7 node-exact) was published on main four hours
  BEFORE the 1030z session started, and the cumulative kit count
  after 916578 was 12 kits / 11 distinct keys of 42 then-published
  keys (52 done as of ck34, 10:55Z), not all-but-one. This kit adds a 12th
  distinct key (547568). Remaining un-xchecked published keys are
  the r1-r9 standard-tier keys plus the newer r8-r10 keys; the
  per-archetype and per-provenance coverage achieved so far
  (standard, third-escalation, gate-escalation, 30M-battery,
  deep-trap WIN, post-reset chain, mixed-provenance resume,
  owner-produced bridge, r1/r4/r6/r8-produced) remains the
  primary independent-verification asset.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 547568 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

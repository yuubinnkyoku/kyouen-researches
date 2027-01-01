# n11-31764 5880 third-party xcheck (1045z, 2027-01-01) - standard @15M archetype, first r9-produced posthumously-published key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 5880 (verdict row in costchild-verdict-31764.csv,
done 09:36:31Z): the battery's CHEAPEST key (gate 4,420,563 nodes)
and its STANDARD @15M archetype (gate pp1-pp4 @15M deciding tier
result=2; third A/B @15M pair-identical result=2 clean, no
escalation). First xcheck of an r9-produced / POSTHUMOUSLY
PUBLISHED key: runner r9 died in the ~10:15Z env reset before
publication, and these rows were published at ck30 (7649ff66) by the
0935z recovery lane from the recovered local state - a provenance
path not previously covered by any xcheck (r1/r4/r6/r8-produced,
post-reset chain, mixed-provenance resume and owner-produced bridge
are covered by the earlier kits). Companion to the published 328952 /
926834 / 926824 / 925556 (0720z lane), 418735 (0605z), 918433
(0610z), 495348 (0830z), 774395 (0900z), 926803 (0930z), 887283
(1000z), 916578 (1030z) and 547568 (1045z, first r1-produced key)
xchecks; 13th distinct xchecked key of the battery.

## Key

- 5880 (key 1152921504741065728:134250496, legal 108, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 4,420,563 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 5,115,324 /
  ttHits 2,818,630 / ttOverwrites 1,021,428 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the battery MANIFEST
  pins (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
  / 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (5880,res,5,1152921504741065728,134250496,108,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @15M (full deciding tier); third X/Y @15M
  (deciding tier, pair). 7 measurement processes. g*/X/Y tags
  distinguish this lane's rows from the battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1412 / third 286 / legal
  114 / done 48 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_5880.py, G1..G5, exit 0)

- G1 legal: derived 108 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 4,420,563 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=5,115,324
  ttHits=2,818,630 ttOverwrites=1,021,428 clean == published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 22-24s per pass, third 16.4-16.5s (published
49-52s / 35.8-38.0s; this host class is faster); wall_s excluded
from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 108->107, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- Verify-script incident (disclosed, no measurement impact): the
  first verify run FALSE-FAILED at G2 (gate legal ['108']) because
  the script was ported from the 1045z 547568 kit by sed and the
  G2 legal constant was left at 104. The measurement rows were
  never wrong - the G4 cross-comparison vs the published rows
  passed even on the first run. The constant was fixed to 108 and
  the verify re-run ALL PASS; no measurement was re-run. Recorded
  in output/run-5880-1045z.log.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 5880 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

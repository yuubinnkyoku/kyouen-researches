# n11-31764 229273 third-party xcheck (1045z, 2027-01-01) - standard @15M archetype, second r10-produced key, cheapest un-xchecked key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 229273 (verdict row in costchild-verdict-31764.csv,
done 10:42:36Z, r10-produced): the battery's STANDARD @15M archetype
(gate pp1-pp4 @15M deciding tier result=2; third A/B @15M
pair-identical result=2 clean, no escalation). Second xcheck of an
r10-produced key (after 872738, same session) and the cheapest
un-xchecked published key (lowest kid of the post-ck34 set, 5.9M
gate nodes). Companion to the published 328952 / 926834 / 926824 /
925556 (0720z-0750z lane), 418735 (0605z), 918433 (0610z), 495348
(0830z), 774395 (0900z), 926803 (0930z), 887283 (1000z), 916578
(1030z), 547568 / 5880 / 901584 / 872738 (1045z) xchecks. This is
the 16th xcheck kit / 16th distinct key.

## Key

- 229273 (key 1152921779484754944:134250496, legal 110, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 5,942,807 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 6,961,447 /
  ttHits 3,687,670 / ttOverwrites 2,769,357 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the battery MANIFEST
  pins (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (229273,res,5,1152921779484754944,134250496,110,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1444 / third 294 / legal
  116 / done 50 bytes; local copies blob-sha-verified identical to
  the fetched files BEFORE any measurement).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_229273.py, G1..G5, exit 0)

- G1 legal: derived 110 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 5,942,807 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=6,961,447
  ttHits=3,687,670 ttOverwrites=2,769,357 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 31-32s per pass, third 21.2-21.3s
(published 72-85s / 52.9-56.9s; this host class is faster);
wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 110->109, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- Transcription incident (disclosed, caught by protocol): the
  first local copy of published/gate-229273.txt dropped the
  "3=s5-count-desc 4=" fragment from the pp3 header comment line
  (16 bytes). The pre-measurement blob-sha check against the
  fetched file (64a8204d...) caught it; the file was corrected and
  re-verified byte-identical BEFORE any measurement ran. No
  measurement or comparison was affected (comment lines are not
  compared by the verify script; the replay rows were never
  wrong).
- The verify script was sed-ported from the 872738 template; the
  mandatory post-port constant grep found three stale constants in
  docstring/print prose (expansion/ttHits text, done timestamp,
  "FIRST xcheck" description) - comparison logic was correct from
  the start. Fixed before the first verify run, which then passed
  ALL GATES. Lesson repeated: sed ports always need the constants
  grep; prose strings are the recurring blind spot.
- Coverage after this kit: 16 xcheck kits / 16 distinct keys
  (229273, 328952, 418735, 495348, 547568, 5880, 774395, 872738,
  887283, 916578, 918433, 901584, 925556, 926803, 926824, 926834)
  of 55 keys done in the battery as of ck35 (11:04:51Z).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 229273 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

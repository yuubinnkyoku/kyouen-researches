# n11-31764 642262 third-party xcheck (1330z, 2027-01-01) - standard @15M archetype, single-service {31764}; FIRST takeover2 (r11) produced key xcheck (sibling of 120886)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 642262 (verdict row in costchild-verdict-31764.csv,
done 13:16:13Z, published at ck36 b3efde89 by the battery's takeover2
r11 drive, with the ck36b raw truncation repair 5c215d4e): the
battery's STANDARD @15M archetype (gate pp1-pp4 @15M deciding tier
result=2; third A/B @15M pair-identical result=2 clean, no
escalation). This xcheck re-measures, fresh-cold from an independent
lane: the legal probe, the FULL gate deciding tier (g1-g4 @15M) and
the third deciding tier (X/Y @15M). With its sibling 120886 kit these
are the FIRST third-party xchecks of takeover2 (r11) produced keys,
published within ~15 min of the battery's ck36 publish (early
de-risk of the new drive lane). Companion to the published 926836
(1120z) and the 1120z-lane series (818474, 743088, 600093, 872738,
905001, 926832, 712150, 896422, 924200, 923940 and earlier kits;
27 kits / 26 distinct keys as of the count-basis fix 3094b11a).
With this kit and its sibling 120886 kit: 29 xcheck kits / 28
distinct keys.

## Key

- 642262 (key 1153062242095203328:134250496, legal 110, quads
  95,670), single-service {31764} (serves_count=1, no dual), standard
  @15M archetype: gate pp1-pp4 @15M 4/4 node-exact 11,507,352
  result=2 (deciding tier @15M, res15=2); third A/B @15M
  pair-identical result=2 expansion 13,474,148 / ttHits 6,805,951 /
  ttOverwrites 9,279,844 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (642262,res,5,1153062242095203328,134250496,110,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1454 / third 296 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_642262.py, G1..G5, exit 0)

- G1 legal: derived 110 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 11,507,352 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=13,474,148
  ttHits=6,805,951 ttOverwrites=9,279,844 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 65-146s per pass, third 88.18/40.12s
(published 94-183s / 46.0-46.3s; comparable host class); wall_s
excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal derived 110->109, published pp1 nodes +1); outputs
restored byte-identical and the clean verify re-run ALL PASS after
restore. The legal tamper (T3) was re-tested cleanly as T3b
(derived 110->109 via a targeted field edit) after an initial
sed-based attempt collided with the tamper tooling itself; both
attempts failed closed at G1 and the restored state re-verified
ALL PASS.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from this lane's published 926836
  kit template by a controlled constant substitution with a
  COMPLETE post-port review (every KID/LO/legal/gate-nodes/third-
  triple/ttOv/done-prefix constant verified; stale-constant grep
  CLEAN); the script passed ALL GATES on its first run against the
  fresh measurements.
- 642262 is a single-service {31764} key: there is no dual-service
  side to cover. It is one of the first two takeover2 (r11)
  produced keys to receive a third-party xcheck (with 120886);
  its node-exact reproduction independently confirms the r11 drive
  lane's measurement path on a fresh-cold third-party host.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 642262 deciding-tier measurement
evidence: the LOSS(2) two-impll agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

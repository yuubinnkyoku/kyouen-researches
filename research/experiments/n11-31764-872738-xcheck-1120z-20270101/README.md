# n11-31764 872738 third-party xcheck (1120z, 2027-01-01) - INDEPENDENT SECOND-LANE confirmation of the 1045z 872738 xcheck

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 872738 (verdict row in costchild-verdict-31764.csv,
done 11:01:12Z, published at ck35 6be4542e by the battery's CURRENT
runner r10): the battery's STANDARD @15M archetype (gate pp1-pp4 @15M
deciding tier result=2; third A/B @15M pair-identical result=2 clean,
no escalation). 872738 (with 818474) was one of the two keys whose
IN-FLIGHT PARTIAL ROWS were found in the merged raw-gate-passes.txt by
the 1045z main-state audit (FINDING, d02ca50b).

DUPLICATION DISCLOSURE: the 1045z lane published its own 872738
xcheck (n11-31764-872738-xcheck-1045z-20270101, 954799dc, 11:27:51Z)
BEFORE this lane's measurement started (11:31:19Z). This kit is
therefore NOT a racing duplicate but a POST-PUBLICATION INDEPENDENT
SECOND-LANE confirmation: the first key in the battery's history for
which TWO independent third-party lanes have each re-measured the
full deciding tier fresh-cold. Both lanes' fresh rows and the
battery's published rows agree node-for-node (gate 4/4 10,457,729
result=2; third pair-identical 12,402,604 / 6,204,970 / 8,208,300
clean). The FINDING loop is closed twice over.

## Key

- 872738 (key 1152939096792892416:134250496, legal 110, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 10,457,729 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 12,402,604 /
  ttHits 6,204,970 / ttOverwrites 8,208,300 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (872738,res,5,1152939096792892416,134250496,110,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B and the 1045z lane's g*/X,Y.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 296 / legal
  116 / done 50 bytes; local copies blob-sha-verified identical to
  the fetched files, 16/16 across this session's 4 kits).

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
rows (and field-exact vs the 1045z lane's independently published
xcheck rows for the same key). Wall times: gate 128-138s per pass,
third 83.0-83.2s (published 140-148s / 85.2-85.9s; 1045z kit rows
in the same band); wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 110->109, published pp1 nodes +1); outputs restored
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
- Coverage after this session's 4 kits: 19 xcheck kits / 18
  distinct keys (872738 double-covered by the 1045z and 1120z
  lanes) of 55 keys done in the battery as of ck35 (11:04:51Z).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 872738 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a second independent lane's fresh-cold
processes, on top of the 1045z lane's identical result. It is NOT a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

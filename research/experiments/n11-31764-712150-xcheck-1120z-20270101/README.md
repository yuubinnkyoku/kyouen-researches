# n11-31764 712150 third-party xcheck (1120z, 2027-01-01) - standard @15M archetype, ck29 raw-repair provenance key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 712150 (verdict row in costchild-verdict-31764.csv,
done 09:29:16Z): the battery's STANDARD @15M archetype (gate pp1-pp4 @15M
deciding tier result=2; third A/B @15M pair-identical result=2 clean, no
escalation). 712150 was first published in the ck28 CSV (LOSS(2) @15M)
but its per-key raws and done marker were never pushed (the ck28 raw push
covered only 924573/914502; the r8 in-flight raws died with the 0820z
sandbox); the ck29 raw-repair (0935z lane, 59a494d4) re-measured it
fresh-cold node-exact vs the ck28 CSV row and published the per-key
rows + done marker. This xcheck is the independent third-party
confirmation of those ck29-published rows. Companion to the published
328952 / 926834 / 926824 / 925556 (0720z), 418735 (0605z), 918433
(0610z), 495348 (0830z), 774395 (0900z), 926803 (0930z), 887283
(1000z), 916578 (1030z), 547568 / 5880 / 901584 (1045z), 872738 /
229273 (1045z cont), 818474 / 743088 / 600093 / 872738 / 905001 /
926832 (1120z) xchecks. This lane's measurement order was 818474 ->
743088 -> 600093 -> 872738 -> 905001 -> 926832 -> 712150.

## Key

- 712150 (key 1152921504673956864:134250496, legal 111, quads
  95,670), standard @15M archetype: gate pp1-pp4 @15M 4/4
  node-exact 3,735,302 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical result=2 expansion 4,337,310 /
  ttHits 2,322,265 / ttOverwrites 452,725 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (712150,res,5,1152921504673956864,134250496,111,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (deciding tier, pair). 7 measurement
  processes. g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1444 / third 292 / legal
  116 / done 50 bytes).
- Session incident disclosure: this lane measured 712150 TWICE.
  The first fresh-cold run (12:12:37Z-12:14:33Z) produced the same
  7/7 node-exact rows, but a sandbox environment reset destroyed
  the local workspace before kit assembly; the kit contains the
  re-run (12:17:45Z-12:19:45Z) after the engines and published
  rows were re-fetched from main and re-pinned. Both runs agree
  field-for-field except wall_s.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_712150.py, G1..G5, exit 0)

- G1 legal: derived 111 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 3,735,302 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=4,337,310
  ttHits=2,322,265 ttOverwrites=452,725 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs published (tag, wall_s excluded); published pp1-pp4
  4/4 node-exact; published A/B pair-identical; published done row
  capres=15000000 res15=2 consistent with the gate deciding tier.
- G5 two-impl LOSS agreement: gate 4/4 result=2 AND third X/Y
  result=2; no WIN(1) row anywhere in the xcheck output.

7/7 measurement processes node-exact IDENTICAL vs the published
rows (in both fresh-cold runs). Wall times: gate 43-44s per pass,
third 29.5s (published 19-21s / 13.0-13.6s; host speed differs);
wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 111->110, published pp1 nodes +1); outputs restored
byte-identical (sha256-verified vs the pre-tamper copies) and the
clean verify re-run ALL PASS after restore.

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
- Coverage after this session's 7 kits (818474, 743088, 600093,
  872738, 905001, 926832, 712150): 22 xcheck kits / 21 distinct
  keys of 55 keys done in the battery as of ck35 (11:04:51Z; no
  battery publish since). The ck29 raw-repair provenance key is
  now covered by third-party remeasurement. Remaining dual-service
  keys without xcheck: 923940 (31542 prior), 926836 (fresh-cold
  dual).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 712150 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @15M)
reproduces node-for-node in a third party's fresh-cold processes
(twice). It is NOT a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.

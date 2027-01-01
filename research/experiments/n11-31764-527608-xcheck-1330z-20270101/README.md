# n11-31764 527608 third-party xcheck (1330z-cont, 2027-01-01) - @30M escalation archetype, single-service {31764}; SECOND takeover2 (r11) produced key xcheck (after 120886/642262)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 527608 (verdict row in costchild-verdict-31764.csv,
done 13:35:03Z, published at ck37 d755d437 by the battery's takeover2
r11 drive): the battery's @30M ESCALATION archetype (15M pp1-pp4 INDET
result=0 -> 30M b1-b4 all LOSS(2) node-exact 17,177,209; third A/B
@30M LOSS(2) clean pair-identical expansion 20,400,931 / ttHits
9,937,606 / ttOv 16,206,627; done row capres=30000000 res15=0).
This xcheck re-measures, fresh-cold from an independent lane: the
legal probe, the FULL gate deciding tier (g1-g4 @30M), the third
deciding tier (X/Y @30M), and one 15M INDET-tier reproduction (g0
@15M). It is the SECOND third-party xcheck of a takeover2 (r11)
produced key (with 120886/642262) and the FIRST of a @30M escalation
key. Comparison basis: the published raw rows fetched from main this
session (published gate 2892 / third 298 / legal 116 / done 50
bytes, byte-identical to the ck37 raw files). With this kit: 30
xcheck kits / 29 distinct keys.

## Key

- 527608 (key 1153202979583558656:134250496, legal 111, quads
  95,670), single-service {31764} (serves_count=1, no dual), @30M
  escalation archetype: gate g1-g4 @30M 4/4 node-exact 17,177,209
  result=2 (deciding tier @30M; the 15M tier is INDET result=0,
  reproduced here as g0 @15M result=0 nodes=15,000,000, consistent
  with the done row's res15=0); third X/Y @30M pair-identical
  result=2 expansion 20,400,931 ttHits 9,937,606 /
  ttOverwrites 16,206,627 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), copied from this lane's sha-verified 642262 kit
  and identical to the battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format
  (527608,res,5,1153202979583558656,134250496,111,0,0,0,0,0).
- Per stage one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @30M (full deciding tier); third X/Y @30M
  (deciding tier, pair); g0 @15M (INDET-tier reproduction). 8
  measurement processes. g*/X/Y tags distinguish this lane's rows
  from the battery's pp*/b*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published raw rows fetched from
  main this session.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_527608.py, G1..G5 + G2b, exit 0)

- G1 legal: derived 111 == published (row field-exact, wall_s
  excluded: host speed differs).
- G2 gate g1-g4 @30M: 4/4 node-exact 17,177,209 result=2 ==
  published b1-b4.
- G2b g0 @15M: INDET reproduced result=0 nodes=15,000,000 ==
  published pp1-pp4 INDET tier (done row res15=0).
- G3 third X/Y @30M: pair-identical result=2 expansion=20,400,931
  ttHits=9,937,606 ttOverwrites=16,206,627 quads=95,670 clean ==
  published A/B.
- G4 published cross-comparison: all 4 gate rows and both third rows
  field-exact vs the published b1-b4 / A,B (tag, wall_s excluded);
  published b1-b4 4/4 node-exact; published A/B pair-identical;
  published done row capres=30000000 res15=0 consistent with the
  15M INDET -> 30M deciding-tier escalation.
- G5 LOSS consistency: all @30M deciding-tier rows result=2; the 15M
  tier row result=0 (INDET); no WIN(1) row anywhere in the xcheck
  output.

8/8 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 97-174s per pass, third 137.81/139.71s
(published 69.36/68.98s; this host ran the last four passes 2-way
parallel, so wall_s is not comparable and is excluded from all
node-exact comparisons).

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->18, legal derived 111->110, published b1 nodes +1); outputs
restored byte-identical and the clean verify re-run ALL PASS.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script was ported from this lane's published 642262
  kit template by a controlled constant substitution with a
  COMPLETE post-port review; the @30M escalation archetype required
  a new G2b gate (15M INDET tier) and b1-b4/A,B tag handling, both
  reviewed line-by-line. The script passed ALL GATES on its first
  run against the fresh measurements.
- 527608 is a single-service {31764} key: there is no dual-service
  side to cover.

## Epistemic status

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 527608 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @30M + third @30M)
reproduces node-for-node in a third party's fresh-cold processes,
and the 15M INDET escalation trigger reproduces as INDET.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.

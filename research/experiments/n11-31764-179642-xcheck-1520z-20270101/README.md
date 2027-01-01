# n11-31764 179642 third-party xcheck (1520z lane, 2027-01-01)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 179642 (done row in the battery output/raw,
published at ck38 b68a4917 by the battery's takeover3 r12 drive,
which completed the battery 63/63): the @30M ESCALATION archetype (15M pp1-pp4 INDET result=0 -> 30M b1-b4 all LOSS(2) node-exact 15814680; third A/B @30M pair-identical; done row capres=30000000 res15=0). This xcheck
re-measures, fresh-cold from an independent lane: the legal probe,
the FULL gate deciding tier, the third deciding tier (X/Y @30M), and one 15M INDET-tier reproduction (g0 @15M). Comparison basis: the published raw rows fetched from main this session. With this kit: 38 xcheck kits / 37 distinct keys of 63 done in the 31764 battery.

## Key

- 179642 (single-service {31764}, serves_count=1, no dual), legal
  105, quads 95,670.

## Result: 9/9 measurement processes node-exact vs published rows

- legal 105== (row field-exact vs published, wall_s excluded)
- g0 @15M INDET reproduced result=0 nodes=15,000,000 == published
  pp1-pp4 INDET tier (done row res15=0)
- gate g1-g4 @30M 4/4 node-exact 15814680 result=2 LOSS ==
  published b1-b4 (deciding tier)
- third X/Y @30M pair-identical result=2 expansion 18952758
  ttHits 9423711 ttOverwrites 14758454 quads 95,670 clean ==
  published A/B

Verify G1..G5 + G2b ALL PASS (after the disclosed xcheck-side tag
retag b1-b4 -> g1-g4; all measurement fields node-exact from the
start). Tamper 5/5 fail-closed (T1 gate nodes, T2 third result, T3
legal derived, T4 published b1 nodes, T5 g0 INDET nodes); restore
byte-identical (sha256 -c 4/4 OK); clean rerun ALL PASS exit 0.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified against the standing battery MANIFEST
  pins before every stage.
- Gate csv: the battery's own 11-field measure_one format.
- Per stage one independent fresh-cold node process (node v22.23.5,
  2-core sandbox, 2-way parallel per stage pair). g*/X/Y tags
  distinguish this lane's rows from the battery's pp*/b*/A,B.
- Comparison: node-exact on all replay and third fields vs the
  published raw rows fetched from main this session, wall_s excluded
  (host speed differs).

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does NOT
  adjudicate anything. Only rows published on main were compared.
  All rows remain adoption-pending scratch.
- The verify script was generated from the published 527608 (@30M escalation) kit
  template by controlled constant substitution with a COMPLETE
  post-port diff review (every changed line in the expected constant
  set; stale-constant grep clean).

## Epistemic status

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 179642 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement reproduces node-for-node in
a third party's fresh-cold processes. It is NOT a verdict. WIN/LOSS
adjudication is the chain owner's exclusive right. Verdicts NOT
consumed.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_179642.py` - G1..G5 + G2b fail-closed verifier
- `input/gate-179642.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third), fetched from main
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`

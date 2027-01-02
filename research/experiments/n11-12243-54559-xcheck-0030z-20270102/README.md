# n11-12243 54559 third-party xcheck (0030z lane, 2027-01-02)

First third-party (cross-lane) REMEASURE-type xcheck of the
n11-12243 battery (u63 rank 221, 63-key STOP_AT_WIN battery,
experiment dir
research/experiments/n11-12243-battery-1913z-20261229/,
measurement-complete 63/63 earlier this session): 54559
(takeover9 ck46 era, done 2027-01-02T02:10:19Z, standard @15M
archetype: gate 4/4 resolve at 15M, third at 15M, no escalation,
LOSS(2)). Lightest published key of the battery by gate nodes
(5958709).
key_lo 10376293541461624832; key_hi 34359738369; legal 102;
quads 95,670.
Precedent: the n11-30645 battery's 15-key xcheck series (2130z +
2330z lanes) and the n11-31764 per-key xcheck series (all 63
keys); same kit pattern, same engine pins.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 102== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 5958709 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=7033043
  ttHits=3591338 ttOverwrites=2840483 clean == published A/B

Verify G1..G5 ALL PASS first run (scripts/
xcheck_verify_12243_54559.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed (T1 gate nodes, T2
third result, T3 legal derived, T4 published pp1 nodes);
restore 4/4 byte-identical (sha256-checked); clean rerun ALL
PASS exit 0.
Published rows fetched from main and git-blob-SHA verified
byte-exact (gate 0264d320389d2e255750b09d0229f12aba91842f,
third 45ab31baad236b3bc49df9e59e1038e8aa348858, legal
fc43e7d047004c2a8fc3ee8ba00e383cf03d7d2b, done
a97aba8badf59df0aaf810567c498f30f97481db).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's
rows are adoption-pending scratch; only main-published rows were
compared. This xcheck is by the same lane that measured the key
(takeover9, ck46) but from a fresh process set after the battery
completion (reproducibility focus; a cross-lane xcheck by another
lane remains valuable and non-duplicative).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 12243 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_54559.py` - G1..G5 fail-closed verifier
- `input/gate-54559.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`

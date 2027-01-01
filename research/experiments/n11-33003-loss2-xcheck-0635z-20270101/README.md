# n11-33003 LOSS-key third-party xcheck part 2 (0635z, 2027-01-01) - cross-lane re-measurement of 898353 + 931026 + 939227

Third-party (cross-lane) REMEASURE-type xcheck of the three remaining
published n11-33003 battery LOSS keys not yet cross-lane verified:
898353 (key 1152927002165248000:67108864, legal 100, done 03:46:29Z),
931026 (key 1152925902653621248:67108864, legal 98, done 03:14:01Z)
and 939227 (key 1152925902654668800:67108864, legal 100, done
03:34:13Z), all from the 0245z long-term lane battery
(n11-33003-battery-0245z-20270101, ck2-ck7). Companion to this
session's earlier parts (0515z lane): 943172 WIN-candidate xcheck
(0545z), 944702+547219 LOSS xcheck (0600z) and the 944703
deciding-tiers xcheck (0615z). 901476, the eighth published key, was
already cross-kit verified in-battery (xkit-30625-prior-* compare,
1850z-20261231 prior kit vs 0245z battery, node-exact identical), so
with this kit ALL 8 published 33003 keys are cross-verified and the
33003 battery reaches full published-key cross-lane coverage.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from this session's 0600z part-3 kit,
  sha_pin-gated inside scripts/xcheck_one_33003b.sh before every
  stage.
- k18cal START bracket (06:32:47Z) and END bracket (06:46:35Z): all
  pins reproduced (gate pp1/pp2 2,794,769 result=2; third
  3,206,199/1,825,665 ttOv=66,792 clean). Engine calibration PASS.
- Per key: legal probe (cap=1); gate x1-x4 @15M fresh-cold (4
  independent node processes, run as 2 parallel pairs on the 2 vCPU
  sandbox); third X/Y @15M (2 independent node processes). All three
  keys resolve at the 15M tier (res15=2, no battery stage), as
  published.
- Comparison: node-exact vs the published canonical rows fetched from
  main this session.
- NOT an adjudication: verdicts NOT consumed; WIN/LOSS adjudication is
  the chain owner's exclusive right. 11x11 empty board UNKNOWN.

## Result - ALL GATES PASS (scripts/xcheck_verify_33003loss2.py, exit 0, byte-identical rerun)

21/21 checks PASS (G1/G2/G4/G5/G7 x 3 keys + G6 + N1-N6 negative
self-tests), zero failures:

- 898353: legal 100; gate x1-x4 @15M 4/4 node-exact 6,582,332
  result=2 == published pp1-pp4; third X/Y @15M pair-identical
  LOSS(2) 7,622,570/4,140,180 ttOv=3,428,913 clean == published A/B.
- 931026: legal 98; gate 4/4 node-exact 8,576,090 result=2; third
  pair-identical LOSS(2) 10,217,355/5,234,365 ttOv=6,023,051 clean.
- 939227: legal 100; gate 4/4 node-exact 7,119,300 result=2; third
  pair-identical LOSS(2) 8,471,158/4,462,066 ttOv=4,276,926 clean.
- 21/21 resolving rows reproduce LOSS(2); zero mismatches; zero
  INDET rows at the deciding tier.

## Files

- input/xcheck-keys.txt - key ids, lo:hi, expected legal
- input/gate-<kid>.csv - per-key exact-replay gate inputs
- input/k18.csv - k18cal calibration input
- output/raw/legal-<kid>.txt - legal probe outputs
- output/raw/run-gate-<kid>-x1..x4.log, run-third-<kid>-X/Y.log -
  per-run console logs (k18cal bracket console logs were not
  captured separately; the bracket evidence is the raw rows below)
- output/raw/xcheck-gate.txt, xcheck-third.txt - canonical xcheck
  measurement rows
- output/raw/raw-k18cal-gate.txt, raw-k18cal-third.txt - k18cal
  START+END bracket rows
- output/verify-xcheck-33003loss2.log - verifier output (exit 0)

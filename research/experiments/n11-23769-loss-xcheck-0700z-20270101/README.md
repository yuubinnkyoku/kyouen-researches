# n11-23769 LOSS-key third-party xcheck (0700z, 2027-01-01) - cross-lane re-measurement of 357883 + 528776 + 708637 + 760134

Third-party (cross-lane) REMEASURE-type xcheck of four published
n11-23769 battery LOSS keys, the FIRST cross-lane re-measurement of
any 23769 LOSS key (the battery's 43 published LOSS keys were
single-measurement until now; the ck29 WIN(1) candidate 760030 was
cross-lane xchecked earlier this session, 0515z part 1, and
same-lane remeasured by the 0045z lane). Keys were chosen to span
the battery's measurement history (done timestamps 00:58Z, 18:21Z,
22:28Z and the final ck-era key):

- 357883 (key 1152921504607961088:268435472, legal 113, done 00:58:57Z)
- 528776 (key 1154047404514738176:268435472, legal 106, done 18:21:51Z)
- 708637 (key 1152921504607897600:268435472, legal 110, done 22:28:28Z)
- 760134 (key 1152921504607896576:268435472, legal 108)

All four resolve at the 15M tier (done rows capres=15000000 res15=2).

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from this session's 0635z part-5 kit,
  sha_pin-gated inside scripts/xcheck_one_33003b.sh (generalized
  multi-key runner) before every stage.
- k18cal START bracket (06:54:16Z) and END bracket (07:04:55Z): all
  pins reproduced (gate pp1/pp2 2,794,769 result=2; third
  3,206,199/1,825,665 ttOv=66,792 clean). Engine calibration PASS.
- Per key: legal probe (cap=1); gate x1-x4 @15M fresh-cold (4
  independent node processes, run as 2 parallel pairs on the 2-vCPU
  sandbox); third X/Y @15M (2 independent node processes).
- Comparison: node-exact vs the published canonical rows fetched
  from main this session.
- NOT an adjudication: verdicts NOT consumed; WIN/LOSS adjudication
  is the chain owner's exclusive right. The 23769 battery stays
  halted at 44/63 (stop-first-win.txt present, 760030 adjudication
  pending); this xcheck does not touch the battery runner.
  11x11 empty board UNKNOWN.

## Result - ALL GATES PASS (scripts/xcheck_verify_23769loss.py, exit 0, byte-identical rerun)

28/28 checks PASS (G1/G2/G4/G5/G7 x 4 keys + G6 + N1-N6 negative
self-tests), zero failures:

- 357883: legal 113; gate x1-x4 @15M 4/4 node-exact 2,927,846
  result=2 == published pp1-pp4; third X/Y @15M pair-identical
  LOSS(2) 3,310,850/1,948,248 ttOv=84,637 clean == published A/B.
- 528776: legal 106; gate 4/4 node-exact 3,756,685 result=2; third
  pair-identical LOSS(2) 4,311,070/2,457,131 ttOv=450,486 clean.
- 708637: legal 110; gate 4/4 node-exact 4,748,932 result=2; third
  pair-identical LOSS(2) 5,500,016/2,911,906 ttOv=1,353,546 clean.
- 760134: legal 108; gate 4/4 node-exact 6,144,143 result=2; third
  pair-identical LOSS(2) 7,207,659/3,864,788 ttOv=3,014,523 clean.
- 28/28 resolving rows reproduce LOSS(2); zero mismatches; zero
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
- output/verify-xcheck-23769loss.log - verifier output (exit 0)

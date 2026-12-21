# r5849 + r5853 third-60M battery verify scripts PUBLISHED BEFORE LAUNCH (script-first)

2026-12-09 ~13:45Z third-party session. LANE14165_DONE (13:35:31Z) left two
TWO-IMPL-OPEN rows whose external 60M batteries belong to the lane owner:

- **r5849** (key 1152921504606847008:33619970, legal 99): gate 15M 4/4 INDET
  -> 30M 4/4 node-exact **LOSS(2) @ 24,957,756**; third runlimit at both
  caps (15M: nodes 15000001 visited 7660634; 30M: nodes 30000001 visited
  15082506); third.done `0 30000001 30000000 indef`.
- **r5853** (key 1152921504606847008:68719542274, legal 104, the r5964 dup
  key): gate 15M 4/4 INDET -> 30M 4/4 node-exact **LOSS(2) @ 28,217,209**;
  third runlimit at both caps (15M: visited 7536422 tt 10805688; 30M:
  visited 14942236 tt 25805688); third.done `0 30000001 30000000 indef`;
  every value byte-matches the 14170 r5964 primary (dup5 kit e05420c4).

At publication time the owner's r5849 battery staging dir
`_n11-r5849-third60m-battery-20261209` had JUST appeared (13:39Z: input/
output/scripts/third, no log yet); its engine pin (08ea958f...), input CSV
sha (592fb16e..., byte-identical to the lane copy), and script name
(third60m_r5849.sh) all match this kit's predictions. The r5853 battery dir
does not exist yet. Both scripts are therefore published strictly BEFORE
any battery measurement exists.

## Preregistered battery expectations (two-impl agreement, family precedent r5796/r5840/r5965/r5966)

- A/B pair node-identical at 60M cap (fields 1-8,10-, wall excluded)
- result **LOSS(2)** for both rows (matching each decisive gate)
- nodes < 60000000, status clean, quads=95670, keys/legal as pinned above
- **A WIN(1) at the battery would be a TWO-IMPL CONFLICT -> immediate
  report, no merge** (this is exactly what the B3_result check pins)

## Scripts

- `verify_r5849_battery_bash.sh` (30 checks, B1-B8): engine pins (battery +
  lane), A/B raws present, pair node-identity, result/nodes/clean/key/
  legal/quads/row pins, worklist pin + row facts + key uniqueness, input
  CSV facts, gate re-derivation from lane raws (30M 4/4 node-exact
  24,957,56... 24,957,756; 15M INDET), in-lane third 15M/30M runlimit pins
  with exact visited counts, third.done indef, two-impl agreement, battery
  log history (START/A done/B done/pair/ALL_COMPLETE), input byte-identity
  battery vs lane + known sha, err benign.
- `verify_r5853_battery_bash.sh` (33 checks, B1-B9): same family plus
  14170-side engine pin, cross-lane gate .done equality (r5853 vs r5964),
  third 15M/30M runlimit pins with exact visited AND ttOverwrites, worklist
  two-row key count (the dup), and B9: battery input byte-identity with the
  14170 r5964 partner input (c2e9784c...).

## Dry runs at publication (battery raws absent, as expected)

- r5849: dryrun2 (after the staging dir appeared) 17 PASS / 13 FAIL, all
  FAILs being absent-battery-raw checks; dryrun1 (one minute earlier, dir
  absent) 16 PASS / 14 FAIL. The B1 PASS flip between runs is the staging
  dir's third_impl.js appearing, disclosed above.
- r5853: 17 PASS / 16 FAIL byte-identical x2 (battery dir absent; lane-side
  and 14170-side checks all PASS).

After each battery completes, run its script twice; both must yield
OK=<full> BAD=0 byte-identical before the row can be called battery-closed.

## Epistemic status

11x11 empty board remains UNKNOWN. Row verdicts are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).

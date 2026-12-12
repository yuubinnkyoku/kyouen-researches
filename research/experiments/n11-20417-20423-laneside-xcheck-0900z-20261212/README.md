# n11 20417/20423 laneside xcheck (0900z, 2026-12-12) -- third-party

Independent third-party node-exact verification of the pinned
obligation rows of the two IN-FLIGHT lanes class 20417 (rows 6840-6897,
`_n11-182nd-class20417-lane`, claim 0840z 2a48448a) and class 20423
(rows 6898-6955, `_n11-183rd-class20423-lane`, claim 0850z b9ad17ca).
This is the 0900z third-party session (same session as the r6687
twoimpl60m fresh re-run kit, commits c54c68e0..06236b0a), NOT the lane
owner. The owner session's own mid-flight kit
`n11-20417-20423-laneside-xcheck-0920z-20261212` (commit 56cd2375)
verified r6849 and r6907; this kit is complementary and a superset at
publication time: it adds the r6851, r6869 and r6909 discharges, and it
is SELF-CONTAINED (input/ carries the primary raws, so no knowledge
mount is needed to re-verify).

## What was verified (5 obligations discharged, all pin-exact)

Read-only, from the lane primary raws (gate replay fields 4-8 across
pp1..pp4 at the resolving cap, wall_s excluded; third A/B identity on
fields 1-8,10-, wall_s excluded, clean flag required; key/legal echo
against the lane facts files and the embedded pins):

class 20417 (verifier FINAL: OK=3 BAD=0 PENDING=4):

- OB-a r6849==r842 (class 16901, 153rd-lane pin): gate 2 @6,115,460
  4/4 node-exact; third 2 @7,010,880 pair-identical clean. DISCHARGED.
- OB-b r6851==r1995 (class 16686, 0535z prereg NEW pin): gate 2
  @4,159,179 4/4 node-exact; third 2 @4,778,031 pair-identical clean.
  DISCHARGED. (Landed 20417-side 08:58:10Z.)
- OB-c r6869==r6723 (class 18683, 0700z FW4 pin f92b50bc): gate 2
  @4,719,242 4/4 node-exact; third 2 @5,449,443 pair-identical clean.
  DISCHARGED. (Landed 09:45:10Z, after the owner's 0920z kit.)

class 20423 (verifier FINAL: OK=2 BAD=0 PENDING=6 mount / 5 raw):

- OB-a r6907==r835 (class 16901): gate 2 @5,755,092 4/4 node-exact;
  third 2 @6,623,275 pair-identical clean. DISCHARGED (mutual
  confirmation with the owner's 0920z kit).
- OB-b r6909==r1994 (class 16686, 0535z prereg NEW pin): gate 2
  @5,181,462 4/4 node-exact; third 2 @5,984,537 pair-identical clean.
  DISCHARGED.

Zero WIN/LOSS or node conflicts anywhere. PENDING rows (r6876, r6884,
r6894, r6896 / r6927, r6936, r6942, r6951, r6952) are timing
artifacts of the in-flight lanes, NOT BAD; an addendum kit will record
them as they land. The mutual pair r6896==r6951 (r1717 mechanism,
same key + same pinned engines => node-identical values REQUIRED
across lanes) is implemented as a cross-lane check that activates when
both sides land.

## Claim-log obligation omissions (factual observation, main at fb8f8608)

The two launch claim logs under-register the pinned obligations; the
rows exist and are pinned in published kits, but are absent from the
claim logs' "Obligations to be checked" sections:

- 20417 claim log (0840z): lists 3 of 5 backward obligations
  (r6849/r6876/r6884). DROPPED: r6851==r1995 (NEW pin registered by
  the 0535z prereg groundwork kit) and r6869==r6723 (FW4 pin,
  0700z kit f92b50bc).
- 20423 claim log (0850z): lists 5 of 6 backward obligations
  (r6907/r6927/r6936/r6942/r6951). DROPPED: r6909==r1994 (NEW pin,
  0535z kit).
- The owner's 0920z laneside verifier table has the same two gaps
  (no r6851, no r6909); its r6869/r6927 entries do cover the 0700z
  FW pins.

All three dropped obligations are DISCHARGED pin-exact by this kit,
so the omission created no verification conflict -- but had the lanes
produced conflicting values on those rows, neither the claim logs nor
the owner's verifier would have flagged them. Recorded here as a
registration-gap fact for the chain owner.

## Driver-2 stall observation (third-party, ~09:46Z reset class)

As of 09:51:23Z both lane logs are stalled mid-row with gate raws
landed but no completion line: 20417 r6870 START 09:45:10Z (pp1-4
raws present, no gate 4/4 line, no third), 20423 r6912 START 09:41:53Z
(same shape, >9.5 min). This is consistent with a ~09:46Z container
reset of the owner's container (same "Koyeb remote command" failure
class as the ~09:09Z mortality documented in claim Addendum 1
b56f171b; this session's own container was reset at the same time).
Mortality call and relaunch 3 are the owner's duty per the >=5-minute
evidence standard; this kit only records the observation and the
exact stall shape. No rows were harmed: r6870/r6912 will re-run under
the per-pass guards.

## Reproduce

```bash
# self-contained (no knowledge mount needed):
cd kit && RAW_DIR=input python3 scripts/verify_laneside.py 20417
RAW_DIR=input python3 scripts/verify_laneside.py 20423
# live mount (adds facts/worklist cross-checks and the cross-lane
# mutual-pair check; LANE20417_DIR/LANE20423_DIR override the paths):
python3 scripts/verify_laneside.py 20417
python3 scripts/verify_laneside.py 20423
```

Deterministic: run twice, byte-identical (output/verify-*-raw.txt are
run 1; run 2 diffed empty at publication). Mount vs self-contained
differences are by design: the mode line, the mount-only facts/worklist
NOTE lines (facts file and probe-worklist.csv are mount-only,
kit-excluded per the 0730z convention), and the mount-only mutual-pair
check (20423 FINAL PENDING=6 mount vs 5 raw). output/ carries the four
verifier transcripts and the two mount-vs-raw diffs.

input/ carries byte-copies of the primary raws for the 5 discharged
rows (r{row}.15000000.pp{1-4}.out/.err, r{row}.third.A/B.15000000,
r{row}.done, r{row}.third.done) and lane-prefixed k18cal calibration
raws ({20417,20423}.k18cal.*). scripts/assemble_laneside_kit.sh
rebuilds input/ from the live mount.

## Epistemic status

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. 11x11 empty board UNKNOWN. check.py/build.py not run (no
repo checkout; n11-lane convention). This kit makes no adjudication
and no adoption claim; it only checks node-exact reproduction of
pre-registered pins against primary raws.

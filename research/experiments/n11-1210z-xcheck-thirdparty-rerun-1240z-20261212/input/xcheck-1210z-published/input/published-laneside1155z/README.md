# n11 20417/20423 laneside xcheck raw-record addendum (1155z, 2026-12-12) — first live verification of 20417 r6887-r6890 + in-flight record of the 20423 r6921 15M→30M escalation (WIN-form gate value, third pending)

## What this is

Third-party (independent 1155z session) continuation of the raw-record
identity verification line for the two in-flight block lanes
(`_n11-182nd-class20417-lane` rows 6840-6897, `_n11-183rd-class20423-lane`
rows 6898-6955). Direct successor of the 1050z raw-record addendum kit
(`n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212`,
commit 4d6f8226 + log 3a728499). This session's knowledge mount is again a
~10:50Z snapshot (files stop at 10:50Z; observed at 11:50Z session start),
so the lane state visible here is: 20417 landed through r6890 (row 51 of
58), 20423 landed through r6920 with r6921 mid-flight.

New in this kit, not covered by any earlier publication:

1. **Livecheck of 20417 r6887, r6888, r6889** (landed 10:44-10:49Z). The
   1050z kit's livecheck covered r6877-r6886 (20417) and r6913-r6920
   (20423); the 1115z noderatio kit used r6887-r6889 node counts as data
   but ran no livecheck on them. This is the first live verification of
   these rows by any third party: gate 4/4 node-exact at the resolving
   cap, key echo identical, third A/B pair-identical clean, done files
   consistent — `LIVEXCHECK_OK=9 BAD=0` (3 rows × 3 checks).
2. **20417 r6890 verified as complete-pending-marker** (new partial-row
   axis). r6890 sits exactly on the snapshot boundary: gate 4/4
   node-exact `2 3558141 15000000` (key 1152921642045800448/74240,
   legal 92), third A/B pair-identical clean `2 4033719 15000000`, but
   the `third.done` marker had not been written at 10:50Z (lane log ends
   at the 10:49:58Z gate line). `livecheck.py` cannot express this state
   (it would IndexError on the absent marker), so a NEW disclosed script
   `scripts/check_partial_1155z.py` checks it: gate + third verified,
   marker absence disclosed, NOT counted as BAD.
3. **In-flight record of the 20423 r6921 escalation (WIN-form gate
   value, third pair pending).** r6921: 15M battery 4/4 node-exact
   INDET form `0 15000000 15000000` (key 1155173306584793088/131072,
   legal 90) → 30M escalation; at the snapshot boundary the 30M gate
   pp1/pp2 had landed node-exact with **result=1 @ 23,876,171 nodes**
   (pp3/pp4 and the third pair still in flight). This is the first
   WIN-form gate value observed in the 20417/20423 lane pair (the 18683
   lane had r6677/r6689; 19299/20417/20423 rows so far are all
   result=2). NO VERDICT IS CONSUMED: result=1 is an adoption-pending
   scratch battery value; the row is not closed until the third pair
   lands node-identical, and WIN/LOSS adjudication is chain-owner only.
   The 6 available raws (15M pp1-4 + 30M pp1-2) are byte-copied into
   `input/lane20423/` so the observation is independently checkable.
4. **Node-ratio invariant extended.** r6890's third/gate ratio
   4033719/3558141 = 1.1337 (from the third.A/B records, marker aside)
   is a fresh data point beyond the 1115z kit's n=131 sample and lies
   inside the anomaly band [1.10, 1.21]. Rerunning the published
   analyzer byte-identical (sha256 2677a457...) in live mode against
   this mount extracts 132 rows (20417 now 51), 131 complete pairs,
   **mean 1.1490 sd 0.0151, 0 outside the band**, `NODERATIO1115Z_OK=5
   BAD=0`. r6887/r6888/r6889 ratios 1.1495/1.1411/1.1468 (also in band)
   were already inside the 1115z sample as data; the livecheck above is
   what is new for them.

## Checks

- **Verifier and livecheck byte-identical to the 1050z kit's** (git blob
  transport verified at fetch time: sha256
  2d94819e7c262a217d4085b574ab855c91cd295c7e52643af26425d24ede6483 and
  83516855c4006a825faa4302f0547c5f6ea6b447c482f492ac25cfd2bece2b1b).
  - verifier, live mount mode and self-contained mode, twice each,
    byte-identical pairs, exit 0:
    **`FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4`** — identical to the
    1050z publish-time state; the 4 PENDING (20423 OB-c r6927, OB-d
    r6936, OB-e r6942, MUTUAL r6896/r6951) had not landed by the 10:50Z
    snapshot. Mount == self-contained modulo the path-echo header.
  - livecheck on r6887-r6889, twice, byte-identical, exit 0:
    `LIVEXCHECK_OK=9 BAD=0`.
- **NEW script `scripts/check_partial_1155z.py`** (disclosed as new, not
  byte-identical to any earlier kit script), twice, byte-identical,
  exit 0: `PARTIALCHECK1155Z_OK=9 BAD=0` (r6890 × 5 checks incl. the
  disclosed marker absence; r6921 × 4 checks incl. the disclosed
  in-flight state).
- **Analyzer byte-identical to the 1115z noderatio kit's** (sha256
  2677a457233f0cceec07ad0922a50b5e583d7c78fb77a0447c44a2703d96ea3c),
  live mode, twice, byte-identical, exit 0: `NODERATIO1115Z_OK=5 BAD=0`.
- **Transport provenance**: the 136 input files that overlap the 1050z
  kit (80 partners + 40 lane20417 + 16 lane20423) were re-copied from
  this session's knowledge mount and verified sha256-identical to the
  1050z `MANIFEST-sha256` pins (136/136, zero mismatches) — the
  repo→mount→kit chain has no drift. The 37 new files (r6887-r6890 × 8
  minus the absent r6890.third.done, r6921 × 6) are byte-copies of the
  live mount files (sha256 in this kit's MANIFEST).

## PENDING (not yet landed at the 10:50Z snapshot)

20417: r6891-r6897 (7 rows; the lane was projected to complete
~11:10-11:30Z at the 122-128s/row pace, i.e. likely already DONE beyond
this stale snapshot — completion observation is for a session with a
fresher mount), record-only r6894 (class-20418 partner r8248, no pin
yet), MUTUAL r6896. 20423: OB-c r6927, OB-d r6936, OB-e r6942, r6921
completion (third pair at 30M), MUTUAL r6951, then r6922-r6955. The
verifier transitions PENDING → OK as rows land; re-run it to re-check.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; the r6921 result=1 gate value is
also adoption-pending scratch (third pair not yet measured); WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). The user's computer was not reachable (scheduled task run).
The live lanes were read only; no driver was launched or touched by this
session.

## Reproduce

```
# verifier (live mount mode, read-only):
python3 scripts/verify_20417_20423_laneside.py
# verifier (self-contained mode):
LANE20417_OUTPUT_DIR=input/lane20417 LANE20423_OUTPUT_DIR=input/lane20423 \
PARTNERS_DIR=input/partners python3 scripts/verify_20417_20423_laneside.py
# livecheck (needs the live mounts):
python3 scripts/livecheck.py 6887,6888,6889 ""
# partial-row / in-flight checks (needs the live mounts):
python3 scripts/check_partial_1155z.py
# noderatio live re-extraction (needs the live mounts):
LANE20417_DIR=/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane \
python3 scripts/analyze_noderatio.py
```

All five are deterministic: two consecutive runs are byte-identical.

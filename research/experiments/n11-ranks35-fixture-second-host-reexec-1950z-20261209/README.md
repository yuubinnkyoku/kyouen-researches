# n11 ranks 3-5 closeout verifier -- fixture second-host re-execution (1950z, 2026-12-09)

## Purpose

Second-host (Vibe upgraded sandbox, no mount) re-execution of the fixture
logic tests of the ranks 3-5 closeout verifier kit
(`n11-ranks35-closeout-verifier-1650z-20261209`, pinned commit
e3afc8184664). The 9001 lane is running under the mount session (deadline
23:00Z); this re-execution independently confirms, BEFORE its closeout, that
the verifier's fixture-validated logic (P/T/S blocks, the 12-row backward-dup
table, the 3 cross-pair obligations, the corruption detectors) reproduces
byte-exactly from the published blobs alone.

## Inputs (all fetched at pinned commit e3afc8184664)

- `verify_closeout_ranks35.sh` (sha256 c083eeb6..., pin-verified)
- `scripts/build_fixtures_r35.sh` (dab680e6..., pin-verified)
- `scripts/run_all_r35.sh` (f18a58e0..., pin-verified)
- `input/ranks3-5-backward-dup-pins.txt` (a61123b2..., pin-verified; also
  self-checked by the build script)
- `input/ranks35-cross-pair-addendum.md` (62a74279..., pin-verified)
- All 14 published outputs (fixture-pins.txt, 6 fixture runs, 6 real
  baselines) fetched and pin-verified against the kit MANIFEST-sha256
  (14/14 exact).

## Method (zero-transcription extraction)

All 21 files were fetched in one parallel connector call whose tool result
(>100 KB) was saved verbatim to the sandbox filesystem; each file was then
extracted from that saved JSON with `jq -j` (raw, no added newline). This
removes the hand-transcription risk entirely: every extracted file's sha256
was checked against the kit MANIFEST before anything ran (5/5 kit files and
14/14 outputs exact).

The kit was staged at `/home/user/work/r35/kit` because the published fixture
outputs embed that absolute path (the authoring session's ROOT); using the
same path is required for byte-identical output.

## Observed results

1. `bash scripts/build_fixtures_r35.sh`: fixtures rebuilt from scratch --
   fixtureE35: 721 files, fixtureG35: 744 files, fixtureH35: 710 files.
2. `bash scripts/run_all_r35.sh` (each fixture run x2):
   - fixtureE35 (class 9001 DONE-state replica): **CLOSEOUT9001V1_OK=584
     BAD=0**, run1==run2 byte-identical, exit 0 both.
   - fixtureG35 (class 11426 branch coverage incl. the r7783 30M escalation,
     TWO-IMPL-OPEN and GATE-OPEN rows): **CLOSEOUT11426V1_OK=590 BAD=0**,
     run1==run2 byte-identical, exit 0 both.
   - fixtureH35 (class 11779, 5 planted corruptions): **CLOSEOUT11779V1_OK=562
     BAD=11**, run1==run2 byte-identical, exit 1 both (all five corruptions
     detected, as published).
3. Byte-comparison of all 6 regenerated outputs vs the published blobs:
   **6/6 BYTE-IDENTICAL** (fixtureE35 e69ae574..., fixtureG35 39a31bf6...,
   fixtureH35 c3dc056f..., run1==run2 within each).
4. Fixture fleet pins observed: host_bin d802f958..., third_impl 48e8ff03...,
   k18.input fc1d8824... -- exactly the values recorded in the kit's
   output/fixture-pins.txt.

Full console log: `output/reexec-console.txt`.

## Disclosure / limitations

- The REAL pre-launch baselines (real-9001/11426/11779-run1/2.txt, OK=31
  BAD=0 each) were NOT re-executed: they ran against the staged REAL lane
  dirs on the mount (unpublished binary/data), which this session cannot
  reach. They were pin-verified as fetched blobs only (14/14 outputs exact,
  including the 6 real-baseline files).
- No verdict is consumed anywhere; WIN/LOSS adjudication is chain-owner only.
- check.py/build.py not run (no repo checkout; standing convention).
- **11x11 empty board: UNKNOWN.** Class 1016 UNKNOWN (55/55 measured, 54/55
  two-impl row-closed, r2182 two-impl-open); 9001/11426/11779 lanes
  in progress under the mount session; verdicts NOT consumed.

## Reproduction

Fetch the five kit files + MANIFEST at e3afc8184664, pin-verify, stage at
`/home/user/work/r35/kit`, then run `scripts/build_fixtures_r35.sh` and
`scripts/run_all_r35.sh`. Deterministic: outputs byte-identical to the
published blobs.

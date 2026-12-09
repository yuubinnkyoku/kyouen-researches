# r5961 indef-100M battery -- CLOSED kit (2026-12-09)

Serving class **14170** (178th lane). Row `r5961` was the lane's only
full-INDET row at 30M (gate 4/4 INDET + third `runlimit:cap` at both
15M and 30M). This battery is the row's first 100M attempt and it
resolved decisively: **two-impl LOSS(2) closure**.

## Result

- gate: **LOSS(2) @ 33,441,202 nodes @ 100M cap, 4/4 node-exact**
  (`109,0,100000000,2,33441202`)
- third: **LOSS(2) @ 39,965,718 @ 100M cap**, A/B pair node-identical
  (walls 355.53 / 358.48 s), clean, quads=95670, ttOverwrites=35771414
- third/gate node ratio **1.195** (family-consistent; the third
  implementation is a different engine, so agreement is a two-impl
  check, not a replay)
- two-impl agreement: gate LOSS(2) == third LOSS(2)

Key `1152921504606847008:68719484930`, legal 109, no dupkey partner
anywhere in the pinned worklist, so no dup-partner reproduction is
possible or required for this row.

## Prereg and disclosure

- Prereg `research/log/2026-12-09-n11-r5961-indef100m-battery-prereg.md`
  (commit `1bfc6cce`) pushed **2026-12-09T10:40:46Z**, strictly before
  both launch attempts. The prereg made no verdict prediction (family
  precedent: 4/4 decisive at 100M); this held.
- **Gen-1 kill (cosmetic, disclosed)**: the first driver (pid 860,
  10:40:49Z) was killed ~50 s in, during the k18 calibration phase, to
  fix a cosmetic banner-label bug (two echo lines read
  `BATTERY100M_R5950` after a case-sensitive sed miss). Gen-1 wrote no
  gate or third outputs; its partial k18cal outputs were skip-guarded
  and fully re-verified by gen-2's k18cal OK check (2-pass node-exact +
  third prefix). Gen-1's log was deleted before relaunch, so the
  published log is gen-2 only (one complete generation, pid 895,
  10:41:43Z start, ALL_COMPLETE 11:11:38Z).
- The battery ran in-session (same session that published the prereg),
  closed start-to-end.

## Layout

- `input/` — `k18.input.csv` (calibration target, pinned expectations
  gate `88,0,15000000,2,2794769` x2 + third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`), `r5961.input.csv` (target row)
- `output/` — battery log (one complete generation), k18cal gate/third
  calibration outputs, gate 4/4 raws at 100M, `r5961.done`, third A/B
  raws, `r5961.third.done`
- `scripts/` — `battery100m_r5961.sh` (the exact driver script),
  `third_impl.js` (fleet pin `08ea958f...`)
- `MANIFEST-sha256` — pins every primary kit file byte-exact
- `verify-r5961-100m.py` — independent full verification (V1-V7);
  run twice, outputs byte-identical (`output/verify-output.txt`,
  `output/verify-output-run2.txt`)

The gate host binary (14.5 MB) is not shipped in-kit; its fleet pin
`36542394eb3f7ab0...` is checked by the verify script against the
knowledge-mount battery copy.

## Status

- r5961: **closed LOSS(2)** at 100M, two-impl. 14170's queue had no
  other full-INDET row; remaining queue rows (r5965+) proceed in-lane.
- 11x11 empty board: **UNKNOWN**. Verdicts are NOT consumed; WIN/LOSS
  adjudication is chain-owner only. No indef-100m record is created
  (the row resolved decisively at 100M, so the escalation chain ends
  here).

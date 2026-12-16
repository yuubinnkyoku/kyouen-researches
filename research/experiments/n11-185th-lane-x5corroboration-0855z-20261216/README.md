# n11 185th class-14102 lane: X5 open-set re-derivation corroboration (0855z long-lane, 2026-12-16)

Independent corroboration of the post-harvest X5 open-set
re-derivation. The 0840z session published
`research/experiments/n11-185th-lane-x5harvest-addendum-0840z-20261216/`
(X5HARVEST_OK checks=28 BAD=0, 3x byte-identical, walk 09:17-09:19Z)
and the 0910z session published the harvest kit with its own
x5_harvest layer. This kit is a THIRD independent implementation,
written and run by the 0855z session (the session that launched
launch-5 and carried the lane to completion) without reading either
published checker, plus a marker-diff attribution layer against the
published 0505z baseline walk that neither kit carries in this form.

**X5CURRENT0920Z_OK checks=23 BAD=0, 3x byte-identical**
(output/x5current-run{1,2,3}.log, sha256 in MANIFEST).

## Agreements (independently derived, all BAD=0)

- Pinned worklist sha256 202992f5... (63,759 lines), 3,597 dup groups.
- Fresh whole-mount walk 09:17:20-09:20:49Z (evidence/walk-index-0920z.txt,
  7,277 raw lines): r-pattern markers 6,688 = std 3,436 + third 3,233
  + esc 13 + variant 6 — count-identical to the 0840z/0910z walks.
- **r634 group CLOSED**: r3338 done `2 7230832 15000000` (== 143rd-lane
  r634 gate pin exact) + third.done `2 8342021 15000000
  pair-identical` (first third measurement of the key, two-impl
  agree). Backward pin obligation discharged.
- **r2026 group CLOSED** (both members in std_done; since b41).
- **Open set == 1 group / 1 far row: the NEW r3293 group** —
  qualifying (same-cap) == 1: far r26286 (class 12301, unmeasured),
  partner r3293, cap 15,000,000 (gate result=2 @3,694,271 + third
  pair result=2 @4,296,829). Exclusions == 0. Cross-cap 8 partners +
  11 far rows all marked.
- **Post-b33 pre-existing forward-side obligations: ALL DISCHARGED.**
  The only live forward-side obligation is the r26286 reproduction
  obligation born with this lane's r3293 measurement (r1717 mechanism,
  disclosed at lane staging). The 0910z session has claimed the
  r26286 duppin-side battery (f1d02e9e, 09:27:51Z).

## Marker-diff attribution vs the 0505z baseline (this kit's own layer)

Baseline: the x1mount addendum kit's walk-index-0505z.txt (6,625
lines, dir-restricted to the 0419z walk's dir set). Diff of the fresh
unrestricted walk vs that baseline:

- gone markers: **0** (append-only holds).
- new r-pattern markers: **100**, all explained:
  - 89 in the 185th lane (all 112 lane markers minus the 23 already
    in the baseline; lane complete r3284..r3339 done+third.done);
  - 11 stage copies in the 0419z xcheck kit's stage dirs
    (b37/b40/b41 bank output replicas staged ~04:30-04:42Z, values
    byte-verified by that kit; they predate the 05:05Z baseline but
    sit outside its restricted dir set — listed explicitly in
    evidence/evidence-new-r-markers.txt).
- new non-r .done files: 552 (fastlane q5/q6 kits, dimcirc lanes,
  thin-excl3c, s11b/e/c runs — none match the derivation's
  r-patterns, excluded by construction; per-dir counts in
  evidence/evidence-new-nonr-bydir.txt).

## Implementation disclosure

scripts/x5_current_0920z.py: fresh implementation; the forward-side
open-group criterion and the partner-cap classification semantics are
copied from the published x5_closeout.py (0329z kit, 4449cb42), which
this session fetched and sha-pinned before writing the fresh script.
One deviation: partner gate caps are derived by listing the partner's
done dir (located via the walk index) instead of a whole-mount
recursive glob — semantically equivalent for cap certification (the
certified caps are those in the dir holding the done marker) and
avoids a multi-minute mount traversal; disclosed here.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only; result=1/2 are per-row df-pn gate results, not
board verdicts. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention). PC unreachable (scheduled task).

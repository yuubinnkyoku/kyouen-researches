# n11 k24 415112 15M reescalation PRE-DECLARATION SCRATCH (2026-11-29)

Fourth-host pre-declaration scratch for the would-be TWENTY-NINTH
selection candidate k24 (s5 index 415112), the worklist head
measured by the k23 adoption-premeasure pre-declaration scratch
(log 01821f24). Prepared while the k21 adoption Part is still
unpublished by its owner (single-owner sequencing holds: the k22
adoption Part belongs to this lane and remains gated on the
owner's k21 adoption Part; NOTHING here adopts a row, consumes a
verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch (this session's own
k23 premeasure scratch commit 01821f24; k21 adoption Part still
unpublished; fast-lane K-items paths non-overlapping). This
scratch targets only the NEXT worklist head after k23 as a
pre-validated candidate, in the exact pattern of the published
k23 scratch 1792f057.

## Environment (same session host as log 01821f24, sha-verified)

- gate sources trio pinned at commit 154f3b7a67b97e13acbaee8b04dc74ddca728d19
  (root 9193f5b6..., micro 5976935d..., quarantine 2e36d694...),
  zig 0.13.0 tarball d45312e6..., host binary
  745bf1406ff7bfb7c2678982f5639dd013b2adbbbe66efaeb30f9ccbabc9c0ab,
  k18 CALIBRATION raw byte-exact 04975a19... INCLUDING wall_s 5
  (see log 01821f24 for the full reconstruction record).
- k24 row identity (mechanical, not transcribed): the k23
  premeasure clone of log 01821f24 measured the post-k23 worklist
  head as s5 415112, key 1153062242095203361:0, legal 88, serving
  class 12264 with class_unknown_now 18. The scratch input csv
  `target,0,5,1153062242095203361,0,88,0,0,0,0,0` (sha256
  4662d862cab2883a328ed1225399607efb8bde4320969c4cd9f1a6dcd8cbcadd)
  was typed from that mechanically measured row and re-verified
  field-by-field against the probe-worklist head line of the k23
  premeasure output (worklist row
  `1,415112,1153062242095203361,0,88,12264,18,0,5,3`); zero
  deviation.

## k24 15M scratch result (MEASURED, fail-closed, pre-declaration)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`):
  all four = **LOSS(2), nodes 5,503,236 = 36.7% of the 15M budget**
  (5503236/15000000 = 36.69%), wall_s 10/10/10/10, raws
  BYTE-IDENTICAL sha256
  fbee9287e35fd2b0202692fe8248137d2e8fa2fbfa1fa2fa004f7d39901191c0
  for all four passes (NO wall_s straddling in this set). If
  sustained through the formal reescalation (after the k21, k22 and
  k23 Parts land and the worklist head is re-derived at the
  then-current head of record), this would be the SIXTEENTH
  consecutive worklist-head LOSS of the chain (k09..k22 are the
  first fourteen, k23 would be the fifteenth); WIN-stop did not
  fire (it is WIN-specific).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh pair:
  p1 = p2 = **LOSS(2), nodes 6,462,689, expansions 3,575,511,
  ttOverwrites 2,277,110, quads 95,670, legalDerived 88 == legalIn,
  reason clean**, wall 18.78 / 19.21 s - all node-level fields
  identical across the pair. Result-level agreement with the C++
  gate.

## VOID clause

The gate replay row is self-contained (the row's key and budget
fully determine the search), but the SELECTION context is not:
this scratch assumes the k21/k22/k23 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75...
respectively and that the worklist head at the k24 selection is s5
415112. If any adoption Part produces a different merged head, or
if the worklist head at the actual k24 selection differs, this
scratch is VOID as a reescalation pre-registration and the formal
k24 reescalation must re-derive and re-run everything fresh (the
row result itself stands as an experiment fact about one s5
position either way).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position. It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption. Nothing was adopted in this scratch
and no canonical adoption effect (census, ladder, owner union,
update8, worklist) is asserted.

## Claim status

NO verdict claimed or consumed. The standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (12264 and all co-owners): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache (the exact-replay
  row is self-contained), so the k24 gate result is independent of
  the adoption sequencing; only the worklist-head derivation needs
  the k23 SCEN (see log 01821f24).
- Working tree /home/user/lane64/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log, log 01821f24 and scratch 1792f057.
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items and this lane's
  k22 adoption Part is gated on the owner's k21 adoption Part).

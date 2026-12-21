# n11 k32 415120 15M adoption-premeasure PRE-DECLARATION SCRATCH ninth host (2026-11-30)

Ninth-host pre-declaration scratch for the k32 415120 15M
adoption premeasure (the worklist-head LOSS pinned by the same-push
k32 reescalation scratch), prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds;
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome).

## Situation at HEAD

Same ninth-host session as the same-push k30/k31 premeasure
scratches and the k32 reescalation scratch (the k21 415109 15M
adoption Part still NOT published at the pre-push re-fetch).  This
scratch pre-measures the successor worklist head k32 selected by
the k31 premeasure published in the same push.

## Environment reconstruction (all from published bytes, sha-verified)

Identical ninth-host environment as the same-push k30 premeasure
scratch (pinned inputs, gate sources trio 154f3b7a, zig 0.13.0
d45312e6..., ninth-host binary 0021b777..., k18 calibration raw
byte-exact 04975a19... including wall_s 5).

## k32 SCEN candidate (machine-typed)

The k32 SCEN candidate = the k31 SCEN candidate 6c68bb53... (6,939
rows WIN 234 / LOSS 6,705, built and pinned in the same-push k31
premeasure scratch) sort-inserted with the single k32 LOSS row
`s5verdict,1152921504606848033,32768,5,2,4692289` (the GATE-PASS
92,15000000,2,4692289 row pinned by the same-push k32 reescalation
scratch): (lo,hi)-ordered insert at row-pos 0-based 111, giving
6,940 rows WIN 234 / LOSS 6,706, sha256
27064e3a88441beaa08b5878a61486264a018236f55ab8ce121c8870c9be96b2.
The hand-merge chain (k16 head + k17..k32 rows) was re-verified live
in this session with every published pin byte-exact (see the
same-push k30 premeasure scratch).

## k32 premeasure clone (three-region byte-clone)

refresh-premeasure-k32-415120.py sha256
3e5d1601e72557e71fdecf9dc3fde41f649e5bb42438546faa53763057017944:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions
against the published original; the clone docstring is NEWLY
WRITTEN for this host (disclosed).  Run 3x from cold: all outputs
BYTE-IDENTICAL across the three runs (refresh-summary c677640a...,
closure-classes adc198fa..., per-root-coverage 2b1a0971...,
probe-worklist 66062458... 3,712,291 B).

## k31 baseline (same host)

The BASE side of the delta is the same-session k31 premeasure
output (the same-push k31 scratch; 3-run byte-identical, clone
cda83315... against the SCEN 6c68bb53...), i.e. a same-host
byte-verified baseline.

## MEASURED pre-registered deltas (k31 premeasure baseline -> k32 SCEN)

- census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
  39 / excluded 390 identical on both sides).
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264 rank
  1 unknown_now 10 -> 9 via its OWN row.
- **MEASURED owner union of s5 415120 = [12264, 12314, 12341,
  31060]** - all four owners drop exactly one cost child via the
  adopted row; the co-owners 12314, 12341 and 31060 are ALL
  OFF-LADDER.  Method: graph s4_cost membership of the adopted s5
  index with the dual-frame measurer, calibrated in the same
  session against the published k20/k27/k28/k29 unions with all
  their published dual frames (FOUR calibration entries ALL PASS;
  see the same-push k30 premeasure scratch).
- dual frame: cost frames 12264 10 -> 9, 12314 111 -> 110, 12341
  112 -> 111, 31060 112 -> 111; direct frames 12264 10 -> 9,
  **12314 63 -> 63 NO DROP (the SIXTH observed direct-frame
  non-drop of the chain and the SIXTH consecutive, following the
  k27/k28/k29/k30/k31 non-drops; disclosed)**, 12341 82 -> 81,
  31060 89 -> 88.
- update8 resolved 325 -> 326 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
  the identical group list).
- joint greedy 38,640 -> 38,639 (-1); unique_groups 2,115
  unchanged.  root 0 greedy_union 3,081 -> 3,080 AND the customary
  root-5 single reroute 2,842 -> 2,841; free_thirds_now and
  uncovered_thirds_now churn ZERO on all 20 roots.
- group_best_options_nonfree 2,076 unchanged.
- worklist 64,213 -> 64,212 (-1, the adopted row 415120 is listed
  ONCE in the baseline probe-worklist, probe_order 1 serving
  12264, single-serving): new head **k33 = s5 415121, key
  1152921504606848033:65536, legal 77, serving class 12264,
  class_unknown_now 9**; second s5 415122 key
  1152921504606848033:131072 legal 90; third s5 415123 key
  1152921504606848033:34359738368 legal 88.
- inputs 6,939 -> 6,940; cache_rows_in_universe 1,095 -> 1,096;
  known_universe_indices 1,118 -> 1,119.

## VOID clause

This scratch assumes the k21..k29 adoption merged heads will be
byte-identical to the published SCEN pins, the k30/k31/k32 adoption
merged heads byte-identical to the k30/k31/k32 SCEN candidates
2b6031d6... / 6c68bb53... / 27064e3a..., and the worklist head at
the k32 selection equal to s5 415120.  If any adoption Part
produces a different merged head, or if the worklist head at the
actual k32 selection differs, this scratch is VOID as a
pre-registration and the formal k32 premeasure must re-derive
everything fresh (the SCEN candidate, clone and outputs remain
reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT
a verdict for the serving class 12264, NOT a win-hit, NOT a
coverage event, and NOT an adoption.  Nothing was adopted in this
scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners): UNKNOWN.  Nodes and wall_s
are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The next chain item is the k33 reescalation scratch (s5 415121,
  key 1152921504606848033:65536, legal 77, machine-derivable from
  this scratch's probe-worklist head row).
- Working tree /home/user/lane69/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log and the same-push k30 premeasure scratch.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).

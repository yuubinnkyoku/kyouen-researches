# n11 k31 415119 15M adoption-premeasure PRE-DECLARATION SCRATCH ninth host (2026-11-30)

Ninth-host pre-declaration scratch for the k31 415119 15M
adoption premeasure (the worklist-head LOSS pinned by the published
k31 reescalation scratch 15ffa970), prepared while the k21 adoption
Part is still unpublished by its owner (single-owner sequencing
holds; NOTHING here adopts a row, consumes a verdict, or claims a
board outcome).

## Situation at HEAD

Same ninth-host session as the same-push k30 premeasure scratch
(HEAD 08949265 at the pre-push re-fetch; the k21 415109 15M
adoption Part still NOT published).  This scratch pre-measures the
successor worklist head k31 selected by the k30 premeasure
published in the same push.

## Environment reconstruction (all from published bytes, sha-verified)

Identical ninth-host environment as the same-push k30 premeasure
scratch: pinned inputs sha-verified (graph 54f9c364..., Board
954d3a10..., policy 78655e94..., quarantine 81d23160..., update8
b658290a...); gate sources trio pinned at commit 154f3b7a
sha-verified (root 9193f5b6..., micro 5976935d..., quarantine
2e36d694...); zig 0.13.0 tarball d45312e6... verified; ninth-host
gate binary 0021b777...; the k18 CALIBRATION replayed byte-exactly
in the same session (raw sha256 04975a19... including wall_s 5,
both passes; k18 input csv 40a6aa78...).

## k31 SCEN candidate (machine-typed)

The k31 SCEN candidate = the k30 SCEN candidate 2b6031d6... (6,938
rows WIN 234 / LOSS 6,704, built and pinned in the same-push k30
premeasure scratch) sort-inserted with the single k31 LOSS row
`s5verdict,1152921504606848033,16384,5,2,3824571` (the GATE-PASS
92,15000000,2,3824571 row pinned by the published k31 reescalation
scratch): (lo,hi)-ordered insert at row-pos 0-based 110, giving
6,939 rows WIN 234 / LOSS 6,705, sha256
6c68bb535840019d3867f9554e399c59cb4ee0b54614b51d437834104a1f1361.
The hand-merge chain (k16 head + k17..k30 rows, fourteen steps) was
re-verified live in this session with every published pin
byte-exact (see the same-push k30 premeasure scratch).

## k31 premeasure clone (three-region byte-clone)

refresh-premeasure-k31-415119.py sha256
cda8331505885c10985ab3c3490a8e1e7f14a4dd90656ef42ab66b39bd388de8:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions
against the published original; the clone docstring is NEWLY
WRITTEN for this host (disclosed).  Run 3x from cold: all outputs
BYTE-IDENTICAL across the three runs (refresh-summary 8b62eb85...,
closure-classes f4356e2e..., per-root-coverage e48dfd7a...,
probe-worklist 00ef0645... 3,712,357 B).

## k30 baseline (same host)

The BASE side of the delta is the same-session k30 premeasure
output (the same-push k30 scratch; 3-run byte-identical, clone
3a97bf63... against the SCEN 2b6031d6...), i.e. a same-host
byte-verified baseline; no separate baseline re-run was needed.

## MEASURED pre-registered deltas (k30 premeasure baseline -> k31 SCEN)

- census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
  39 / excluded 390 identical on both sides).
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264 rank
  1 unknown_now 11 -> 10 via its OWN row.
- **MEASURED owner union of s5 415119 = [12264, 12310, 12339,
  32516]** - all four owners drop exactly one cost child via the
  adopted row; the co-owners 12310, 12339 and 32516 are ALL
  OFF-LADDER.  Method: graph s4_cost membership of the adopted s5
  index with the dual-frame measurer, calibrated in the same
  session against the published k20/k27/k28/k29 unions with all
  their published dual frames (FOUR calibration entries ALL PASS;
  see the same-push k30 premeasure scratch).
- dual frame: cost frames 12264 11 -> 10, 12310 111 -> 110, 12339
  112 -> 111, 32516 112 -> 111; direct frames 12264 11 -> 10,
  **12310 62 -> 62 NO DROP (the FIFTH observed direct-frame
  non-drop of the chain and the FIFTH consecutive, following the
  k27/k28/k29/k30 non-drops; disclosed)**, 12339 87 -> 86, 32516
  90 -> 89.
- update8 resolved 324 -> 325 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
  the identical group list).
- joint greedy 38,641 -> 38,640 (-1) - after the k30 -4,575
  cascade the joint greedy returns to single-step arithmetic;
  unique_groups 2,115 unchanged.  root 0 greedy_union 3,082 ->
  3,081 AND the customary root-5 single reroute 2,843 -> 2,842;
  free_thirds_now and uncovered_thirds_now churn ZERO on all 20
  roots.
- group_best_options_nonfree 2,076 unchanged.
- worklist 64,214 -> 64,213 (-1, the adopted row 415119 is listed
  ONCE in the baseline probe-worklist, probe_order 1 serving
  12264, single-serving): new head **k32 = s5 415120, key
  1152921504606848033:32768, legal 92, serving class 12264,
  class_unknown_now 10**; second s5 415121 key
  1152921504606848033:65536 legal 77; third s5 415122 key
  1152921504606848033:131072 legal 90.
- inputs 6,938 -> 6,939; cache_rows_in_universe 1,094 -> 1,095;
  known_universe_indices 1,117 -> 1,118.

## VOID clause

This scratch assumes the k21..k29 adoption merged heads will be
byte-identical to the published SCEN pins, the k30 adoption merged
head byte-identical to the k30 SCEN candidate 2b6031d6..., and the
worklist head at the k31 selection equal to s5 415119 (the k31
reescalation scratch discloses the same ordering caveat).  If any
adoption Part produces a different merged head, or if the worklist
head at the actual k31 selection differs, this scratch is VOID as a
pre-registration and the formal k31 premeasure must re-derive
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

- The same-push k32 reescalation scratch pre-measures the new
  worklist head k32 selected here (s5 415120) at the 15M budget.
- Working tree /home/user/lane69/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log and the same-push k30 premeasure scratch.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).

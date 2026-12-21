# n11 k33 415121 15M adoption-premeasure PRE-DECLARATION SCRATCH tenth host (2026-11-30)

Tenth-host pre-declaration scratch for the k33 415121 15M
adoption premeasure (the worklist-head WIN pinned by the
same-push k33 reescalation scratch), prepared while the k21
adoption Part is still unpublished by its owner (single-owner
sequencing holds; NOTHING here adopts a row, consumes a verdict,
or claims a board outcome).

## Situation at HEAD

Same tenth-host session as the same-push k33 reescalation scratch
(HEAD ee608cad at the pre-push re-fetch; the k21 415109 15M
adoption Part still NOT published).  This scratch pre-measures
the successor worklist head k33 selected by the k32 premeasure
(published ninth-host pin, reproduced byte-exactly on this host
in the same session).  Unlike every k09..k32 premeasure of this
chain, the candidate row is a WIN row, so this premeasure
MEASURES the first census-flip event of the chain era.

## Environment reconstruction (all from published bytes, sha-verified)

Identical tenth-host environment as the same-push k33
reescalation scratch (pinned inputs sha-verified; gate sources
trio 154f3b7a; zig 0.13.0 d45312e6...; tenth-host binary
50d612e2...; the k18 CALIBRATION raw byte-exact 04975a19...
including wall_s 5, both passes; the sixteen-step hand-merge
chain byte-exact through the k32 SCEN 27064e3a... - see the
same-push k33 reescalation scratch).

## k33 SCEN candidate (machine-typed)

The k33 SCEN candidate = the k32 SCEN candidate 27064e3a...
(6,940 rows WIN 234 / LOSS 6,706) sort-inserted with the single
k33 WIN row `s5verdict,1152921504606848033,65536,5,1,12306050`
(the GATE-PASS 77,15000000,1,12306050 row pinned by the same-push
k33 reescalation scratch): (lo,hi)-ordered insert at row-pos
0-based 112, giving 6,941 rows WIN 235 / LOSS 6,706, sha256
18ae9db2bcae66a648cd986f0241a205bc06aa357a115a968bcda601f000cd8f.

## k33 premeasure clone (three-region byte-clone)

refresh-premeasure-k33-415121.py sha256
612520b8bc03141357330214dfe42442d69da6221f3110708571215ca4f81b84:
a three-region byte-clone of the published k22 refresh
f306885e... (docstring, CACHE path, expected cache sha); the
computation region is machine-verified byte-identical by
reverting the three regions against the published original.  The
clone docstring is NEWLY WRITTEN for this host (disclosed).  Run
3x from cold: all outputs BYTE-IDENTICAL across the three runs
(refresh-summary 946108df..., closure-classes c03ae0bb...,
per-root-coverage 1cca65e8..., probe-worklist bac88555...
3,712,235 B).

## k32 baseline (same host)

The BASE side of the delta is the same-session k32 premeasure
output (3-run byte-identical AND byte-identical to the published
ninth-host pins, clone bc30727b... against the SCEN 27064e3a...),
i.e. a same-host byte-verified baseline.

## MEASURED pre-registered deltas (k32 premeasure baseline -> k33 SCEN)

- **census: THREE flips - the FIRST non-zero-flip census of the
  k09..k32 premeasure chain (every LOSS-row premeasure measured
  ZERO flips)**: unknown 34,334 -> 34,331, excluded_now 186 ->
  189, free_now 39 and excluded 390 unchanged.  The three flips
  are exactly the three OFF-LADDER co-owner classes 12318, 12343
  and 30110 (unknown -> excluded_now), cross-checked by an
  independent offline census reimplementation that reproduces
  the baseline census 34,334/186/39/390 and the SCEN census
  34,331/189/39/390 exactly.
- **MEASURED owner union of s5 415121 = [12264, 12318, 12343,
  30110]** (graph s4_cost membership; all four owners lose the
  row from their unknown sets).  **Retroactive bookkeeping fact
  disclosed: the serving class 12264 is ALREADY excluded_now in
  the k32 baseline** (its earlier WIN child s5 415095, key
  1188950301625810945:70368744177666, verdict 1 nodes 3,522,635,
  is inside the merged chain), so the k33 WIN row does NOT flip
  12264 (status excluded_now on both sides, unknown_now 9 -> 8)
  while the three co-owners flip unknown -> excluded_now.  Method
  calibrated by reproducing the published k20 union
  [12264, 12284, 12285, 33304] with its published cost frames
  (22/105/111/109), the published k27 union [12264, 12322,
  12336, 15587] (15/108/101/99), the published k28 union [12264,
  12309, 12330, 25357] (14/111/111/111) and the published k29
  union [12264, 12311, 12346, 34470] (13/110/112/112) exactly:
  FOUR calibration entries ALL PASS; the direct-frame measurer
  (is_direct = class-mask-contained cost child) calibrated
  against the published k29 direct frames (12264 13 -> 12,
  12311 67 -> 67, 12346 91 -> 90, 34470 95 -> 94) exactly.
- dual frame: cost frames 12264 9 -> 8, 12318 108 -> 107,
  12343 101 -> 100, 30110 99 -> 98; direct frames 12264 9 -> 8,
  **12318 61 -> 61 NO DROP (the SEVENTH observed direct-frame
  non-drop of the chain and the SEVENTH consecutive, following
  the k27/k28/k29/k30/k31/k32 non-drops; disclosed)**, 12343
  65 -> 64, 30110 76 -> 75.
- update8 resolved 326 -> 327 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged
  with the identical group list - none of the three flipped
  classes is an update8-selected group).
- joint greedy 38,639 -> 38,638 (-1); unique_groups 2,115
  unchanged.  root 0 greedy_union 3,080 -> 3,075 (-5) AND the
  customary root-5 single reroute 2,841 -> 2,840;
  free_thirds_now and uncovered_thirds_now churn ZERO on all 20
  roots (the WIN flips touch no closure-ladder class).
- group_best_options_nonfree 2,076 unchanged.
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264
  rank 1 unknown_now 9 -> 8 via its OWN row (the WIN row leaves
  the unknown set like any resolved child; the win_hit itself is
  not new for 12264, disclosed above).
- worklist 64,212 -> 64,211 (-1, the adopted row 415121 is
  listed ONCE in the baseline probe-worklist, probe_order 1
  serving 12264, single-serving): new head **k34 = s5 415122,
  key 1152921504606848033:131072, legal 90, serving class 12264,
  class_unknown_now 8**; second s5 415123 key
  1152921504606848033:34359738368 legal 88; third s5 415124 key
  1152921504606848033:68719476736 legal 79.
- inputs 6,940 -> 6,941; cache_rows_in_universe 1,096 -> 1,097;
  known_universe_indices 1,119 -> 1,120.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k29 adoption merged heads will be
byte-identical to the published SCEN pins, the k30/k31/k32
adoption merged heads byte-identical to the k30/k31/k32 SCEN
candidates 2b6031d6... / 6c68bb53... / 27064e3a..., and the
worklist head at the k33 selection equal to s5 415121.  If any
adoption Part produces a different merged head, or if the
worklist head at the actual k33 selection differs, this scratch
is VOID as a pre-registration and the formal k33 premeasure must
re-derive everything fresh (the SCEN candidate, clone and outputs
remain reusable as experiment facts).  Additionally, the k33 row
is a WIN row: the formal k33 Part treatment (including whether
the chain adopts a WIN worklist head at all under the WIN-stop
rule) belongs to the chain owner; if the formal treatment does
not adopt this row, the census-flip pre-registration above is
VOID as a pre-registration while remaining a MEASURED what-if of
the refresh mechanism.

## Semantics (no verdict consumed)

A WIN row is an experiment fact about ONE s5 position.  It is
NOT a verdict for any root, NOT an 11x11 outcome, and NOT an
adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264, 12318, 12343, 30110 and all co-owners):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k34 reescalation scratch pre-measures the new
  worklist head k34 selected here (s5 415122) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head
  + the published rows), the dependency graph, update8 json, board
  source, policy and quarantine files (all sha-pinned inside the
  clone).
- Working tree /home/user/lane70/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log and the same-push k33 reescalation scratch.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).

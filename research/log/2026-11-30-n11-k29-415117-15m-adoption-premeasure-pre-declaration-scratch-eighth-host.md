# n11 k29 415117 15M adoption-premeasure PRE-DECLARATION SCRATCH eighth host (2026-11-30)

Eighth-host pre-declaration scratch for the k29 415117 15M
adoption premeasure (the worklist-head LOSS pinned by the published
k29 reescalation scratch 7ff06deb...-series), prepared while the
k21 adoption Part is still unpublished by its owner (single-owner
sequencing holds; the k22 adoption Part belongs to this lane and
stays gated; NOTHING here adopts a row, consumes a verdict, or
claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the
push (HEAD 2dac74df = the high-speed lane K1442 completion commit;
no lane commits in between; the k21 415109 15M adoption Part is
still NOT published - confirmed by a direct probe of both the
declaration and the completion log paths, both MISSING).  This
scratch extends the pre-declaration chain (k24..k28 premeasures of
the fifth/sixth/seventh-host series; the k29 reescalation scratch
published in the same push as the k28 premeasure).

## Environment reconstruction (all from published bytes, sha-verified)

Eighth-host environment rebuilt from published bytes: pinned inputs
sha-verified (graph 54f9c364..., Board 954d3a10..., policy
78655e94..., quarantine 81d23160..., update8 b658290a...); k16..k20
head caches sha-verified (a0aeb868... / 5d4106a5... / 0efa02ca... /
eb147098... / a6dfdd15...) plus the k17..k20 increment caches
(182f805b... / 73135c8c... / 4a09696a... / 322ca729...); gate
sources trio pinned at commit 154f3b7a sha-verified (root
9193f5b6..., micro 5976935d..., quarantine 2e36d694...); zig 0.13.0
tarball d45312e6... verified; gate built with `zig c++ -std=c++20
-O2` (eighth-host binary 82d3ca38...); the k18 CALIBRATION replayed
byte-exactly in this session (raw sha256 04975a19... including
wall_s 5; the k18 input csv regenerated sha-verified 40a6aa78...).

## Hand-merge calibration (thirteen steps, all byte-exact)

The hand-merge chain was rebuilt from the published k16 head
a0aeb868... plus the published k17..k20 increment rows, then the
published k21..k28 LOSS rows typed from the published scratch logs:
k17 5d4106a5 (pos 106), k18 0efa02ca (pos 109), k19 eb147098
(pos 105), k20 a6dfdd15 (pos 646), k21 30db3ff3 (pos 767), k22
f8691176 (pos 795), k23 18c12d75 (pos 1134), k24 f2db44e2
(pos 1250), k25 887ba409 (pos 1282), k26 b5ed6863 (pos 1159), k27
7a457795 (pos 106), k28 cc2e24be (pos 106, full sha cc2e24be9f92efe05ae2cead9267582a2ff9d585125e71519f935224b600f118
reproduced byte-exactly) - THIRTEEN steps, every published pin
reproduced byte-exactly on this host (the k17..k20 steps against
the published head files, the k21..k28 steps against the published
SCEN pins of the scratch logs).

## k29 SCEN candidate (machine-typed)

The k29 SCEN candidate = the k28 SCEN candidate cc2e24be... (6,936
rows WIN 234 / LOSS 6,702) sort-inserted with the single k29 LOSS
row `s5verdict,1152921504606848033,33554432,5,2,4032770` (the
GATE-PASS 91,15000000,2,4032770 row pinned by the published k29
reescalation scratch): (lo,hi)-ordered insert at row-pos 0-based
111, giving 6,937 rows WIN 234 / LOSS 6,703, sha256
ddb098677f82e7c5d5d7134deffa78699e077e2a42785faab336132d7667cf22.

## k29 premeasure clone (three-region byte-clone)

refresh-premeasure-k29-415117.py sha256
d2b46cddd77257e1b22e1a48ca070f7060ee04240143753665f973fe08bf75d8:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions
against the published original.  The clone docstring is NEWLY
WRITTEN for this host (the sixth/seventh-host precedent,
disclosed).  Run 3x from cold: all outputs BYTE-IDENTICAL across
the three runs (refresh-summary e5e06628..., closure-classes
ab8331cb..., per-root-coverage 7f2f3135..., probe-worklist
4ef19cd5... 3,712,474 B).

## k28 baseline reproduction (same host)

Before measuring the k29 candidate, the k28 baseline was re-run
from a baseline clone (eighth-host sha e854b21b..., same
three-region family, expected cache sha cc2e24be...) in this same
eighth-host session: closure-classes 935ecbdd...,
per-root-coverage bdbeaef3... and probe-worklist 185f595e...
(3,712,534 B) reproduce the published seventh-host pins
BYTE-EXACTLY; the refresh-summary (eighth host bb8b9ca6...)
differs from the unpublished seventh-host summary pin d4cb6360...
necessarily in the pins.merged_cache.path field (every other
summary field is a function of the byte-identical cache, inputs and
outputs; the k19/k21 clone precedent; disclosed) - the measurement
delta below is taken against a same-host byte-verified baseline.

## k29 gate replay (eighth-host verification of the published scratch)

The k29 input csv regenerated mechanically (sha256 276ddc2f...
byte-identical to the published seventh-host csv): the eighth-host
gate replay pair returns LOSS(2) nodes 4,032,770 - node-exact vs
the published GATE-PASS 91,15000000,2,4032770 - with wall_s 7/7
(the seventh host measured 8/9/9/9; wall_s is the only byte
difference, the k16 straddling precedent; disclosed); pair raws
byte-identical d8d6cf16....

## MEASURED pre-registered deltas (vs the eighth-host k28 premeasure baseline)

- census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
  39 / excluded 390 identical on both sides).
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264 rank
  1 unknown_now 13 -> 12 via its OWN row (the k23/k24/k26/k27/k28
  pattern).
- **MEASURED owner union of s5 415117 = [12264, 12311, 12346,
  34470]** - all four owners drop exactly one cost child via the
  adopted row; the co-owners 12311, 12346 and 34470 are ALL
  OFF-LADDER (absent from closure-classes.csv on both sides).
  Method: graph s4_cost membership of the adopted s5 index,
  calibrated this session by reproducing the published k20 union
  [12264, 12284, 12285, 33304] with all its published dual frames
  (cost 22->21 / 105->104 / 111->110 / 109->108; direct 22->21 /
  39->38 / 73->72 / 69->68), the published k27 union [12264,
  12322, 12336, 15587] with all its published dual frames (cost
  15->14 / 108->107 / 101->100 / 99->98; direct 15->14 / 56->56 /
  65->64 / 70->69) AND the published k28 union [12264, 12309,
  12330, 25357] with all its published dual frames (cost 14->13 /
  111->110 / 111->110 / 111->110; direct 14->13 / 58->58 / 82->81
  / 84->83) exactly; THREE calibration entries ALL PASS (the
  measurer replicates the published k20 measurer e4a38925...
  definitions: is_direct = mask-contained, cbits+1 stones).
- dual frame: cost frames 12264 13 -> 12, 12311 110 -> 109, 12346
  112 -> 111, 34470 112 -> 111; direct frames 12264 13 -> 12,
  **12311 67 -> 67 NO DROP (the THIRD observed direct-frame
  non-drop of the chain, following the k27 12322 56 -> 56 and the
  k28 12309 58 -> 58; third consecutive; disclosed)**, 12346
  91 -> 90, 34470 95 -> 94.
- update8 resolved 322 -> 323 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
  the identical group list).
- **joint greedy 43,216 UNCHANGED** (unique_groups 2,115 unchanged)
  - the THIRD consecutive zero-change (k27 decrease, k28 and k29
  zero-change; disclosed as a measurement, no interpretation).
- **root 0 greedy_union 2,944 -> 2,943 (-1)** - the SECOND root-0
  change of the chain and its FIRST decrease (after the k28 +155
  jump; bookkeeping only, verdict-neutral; disclosed) - AND the
  customary root-5 single reroute DID occur this step (root 5
  2,845 -> 2,844); free_thirds_now and uncovered_thirds_now churn
  ZERO on all 20 roots.
- group_best_options_nonfree 2,076 unchanged.
- worklist 64,216 -> 64,215 (-1, the adopted row 415117 is listed
  ONCE in the baseline probe-worklist, probe_order 1 serving
  12264, single-serving like k26/k27/k28): new head **k30 = s5
  415118, key 1152921504606848033:67108864, legal 79, serving
  class 12264, class_unknown_now 12**; second s5 415119 key
  1152921504606848033:16384 legal 92; third s5 415120 key
  1152921504606848033:32768 legal 92.
- inputs 6,936 -> 6,937; cache_rows_in_universe 1,092 -> 1,093;
  known_universe_indices 1,115 -> 1,116.

## VOID clause

This scratch assumes the k21..k28 adoption merged heads will be
byte-identical to the SCEN candidates 30db3ff3... / f8691176... /
18c12d75... / f2db44e2... / 887ba409... / b5ed6863... / 7a457795... /
cc2e24be... respectively, and the worklist head at the k29 selection
equal to s5 415117.  If any adoption Part produces a different
merged head, or if the worklist head at the actual k29 selection
differs, this scratch is VOID as a pre-registration and the formal
k29 premeasure must re-derive everything fresh (the SCEN candidate,
clone and outputs remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264 and all co-owners): UNKNOWN.  Nodes and wall_s are
bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the k29 SCEN candidate (regenerable from the k28 SCEN
  cc2e24be... + the k29 LOSS row), the dependency graph, update8
  json, board source, policy and quarantine files (all sha-pinned
  inside the clone).
- The same-push k30 reescalation scratch pre-measures the new
  worklist head k30 selected here (s5 415118).
- Working tree /home/user/lane68/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (hand-merge chain, clone recipe, gate sources 154f3b7a trio,
  zig d45312e6, the k22 kit gate_runner.sh 2f69483d and third_impl.js
  08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).

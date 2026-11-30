# n11 k30 415118 15M adoption-premeasure PRE-DECLARATION SCRATCH ninth host (2026-11-30)

Ninth-host pre-declaration scratch for the k30 415118 15M
adoption premeasure (the worklist-head LOSS pinned by the published
k30 reescalation scratch 45d7df4c), prepared while the
k21 adoption Part is still unpublished by its owner (single-owner
sequencing holds; the k22 adoption Part belongs to the long lane and
stays gated; NOTHING here adopts a row, consumes a verdict, or
claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the
push (HEAD 08949265 = the fast-lane K1445 independent audit commit;
no lane commits in between; the k21 415109 15M adoption Part is
still NOT published).  This scratch extends the pre-declaration
chain (k24..k29 premeasures of the fifth/sixth/seventh/eighth-host
series; the k29 premeasure and the k30/k31 reescalation scratches
ce55a365 / 45d7df4c / 15ffa970).

## Environment reconstruction (all from published bytes, sha-verified)

Ninth-host environment rebuilt from published bytes: pinned inputs
sha-verified (graph 54f9c364..., Board 954d3a10..., policy
78655e94..., quarantine 81d23160..., update8 b658290a...); the k16
head cache a0aeb868... and the k17..k20 head caches (5d4106a5... /
0efa02ca... / eb147098... / a6dfdd15...) plus the k17..k20
increment files fetched from the published adoption kits with the
adopted LOSS rows taken verbatim from the increment files; gate
sources trio pinned at commit 154f3b7a sha-verified (root
9193f5b6..., micro 5976935d..., quarantine 2e36d694...); zig 0.13.0
tarball d45312e6... verified; gate built with `zig c++ -std=c++20
-O2` (ninth-host binary 0021b777...); the k18 CALIBRATION replayed
byte-exactly in this session (raw sha256 04975a19... including
wall_s 5, both passes; the k18 input csv regenerated sha-verified
40a6aa78...).

## Hand-merge calibration (fourteen steps, all byte-exact)

The hand-merge chain was rebuilt from the published k16 head
a0aeb868... plus the published k17..k20 increment rows, then the
published k21..k29 LOSS rows typed from the published scratch logs
and the k30 LOSS row typed from the published k30 reescalation
scratch: k17 5d4106a5 (pos 106), k18 0efa02ca (pos 109), k19
eb147098 (pos 105), k20 a6dfdd15 (pos 646), k21 30db3ff380ad095f1b15272ad3eee460b6dd9defcff809e2415eecbe14c05001
(pos 767; the published logs quote only the 30db3ff3... prefix -
this step is verified TRANSITIVELY: the next merge step reproduces
the published k22 SCEN pin f8691176... byte-exactly, and every
later pin onward to ddb09867... is byte-exact), k22 f8691176
(pos 795), k23 18c12d75 (pos 1134), k24 f2db44e2 (pos 1250), k25
887ba409 (pos 1282), k26 b5ed6863 (pos 1159), k27 7a457795
(pos 106), k28 cc2e24be (pos 106), k29 ddb09867 (pos 111) -
THIRTEEN published pins reproduced byte-exactly, then the k30
candidate below.

## k30 SCEN candidate (machine-typed)

The k30 SCEN candidate = the k29 SCEN candidate ddb09867... (6,937
rows WIN 234 / LOSS 6,703) sort-inserted with the single k30 LOSS
row `s5verdict,1152921504606848033,67108864,5,2,3080860` (the
GATE-PASS 79,15000000,2,3080860 row pinned by the published k30
reescalation scratch): (lo,hi)-ordered insert at row-pos 0-based
112, giving 6,938 rows WIN 234 / LOSS 6,704, sha256
2b6031d67c780967d4a987da9512f66a0b9b2512e577b286efbc44faef1dcb8a.

## k30 premeasure clone (three-region byte-clone)

refresh-premeasure-k30-415118.py sha256
3a97bf63d17004f168803c8049faaf1a8e24d3f456813d1ce8f0bd0ce2f7705f:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions
against the published original.  The clone docstring is NEWLY
WRITTEN for this host (the sixth/seventh/eighth-host precedent,
disclosed).  Run 3x from cold: all outputs BYTE-IDENTICAL across
the three runs (refresh-summary 7a3b078e..., closure-classes
0f395f16..., per-root-coverage 2296848f..., probe-worklist
491f96ea... 3,712,414 B).

## k29 baseline reproduction (same host)

Before measuring the k30 candidate, the k29 baseline was re-run
from a baseline clone (ninth-host sha 2304a717..., same
three-region family, expected cache sha ddb09867...) in this same
ninth-host session: closure-classes ab8331cb...,
per-root-coverage 7f2f3135... and probe-worklist
4ef19cd5... (3,712,474 B) reproduce the published
eighth-host pins BYTE-EXACTLY; the refresh-summary (ninth host
72ebc22f...) differs from the unpublished eighth-host summary pin
e5e06628... necessarily in the pins.merged_cache.path field (every
other summary field is a function of the byte-identical cache,
inputs and outputs; the k19/k21 clone precedent; disclosed) - the
measurement delta below is taken against a same-host byte-verified
baseline.

## k30 gate replay (ninth-host verification of the published scratch)

The k30 input csv regenerated mechanically (sha256 7b918902...
byte-identical to the published eighth-host csv): the ninth-host
gate replay pair (published k22 kit gate_runner.sh 2f69483d...
applied LIVE in its kit layout, GATE_BIN as a file) returns
GATE-PASS `k30 79,15000000,2,3080860` with pair raws byte-identical
2b8409e2... (wall_s 5/5, the published p3/p4 variant).  The
independent second implementation third_impl.js (published
canonical 08ea958f...) fresh pair: LOSS(2), nodes 3,528,168,
ttHits 2,016,979, ttOverwrites 119,035, quads 95,670, legalDerived
79 == legalIn, reason clean (wall 10.35 / 10.18 s) - node-exact
vs the published eighth-host third_impl measurement on all
node-level fields.

## MEASURED pre-registered deltas (vs the ninth-host k29 premeasure baseline)

- census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
  39 / excluded 390 identical on both sides; recounted from graph +
  update8 + both caches and asserted equal to both refresh
  summaries).
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264 rank
  1 unknown_now 12 -> 11 via its OWN row (the k23/k24/k26/k27/k28/
  k29 pattern).
- **MEASURED owner union of s5 415118 = [12264, 12315, 12348,
  34193]** - all four owners drop exactly one cost child via the
  adopted row; the co-owners 12315, 12348 and 34193 are ALL
  OFF-LADDER (absent from closure-classes.csv on both sides).
  Method: graph s4_cost membership of the adopted s5 index,
  calibrated this session by reproducing the published k20 union
  [12264, 12284, 12285, 33304] with all its published dual frames
  (cost 22->21 / 105->104 / 111->110 / 109->108; direct 22->21 /
  39->38 / 73->72 / 69->68), the published k27 union [12264, 12322,
  12336, 15587] with all its published dual frames, the published
  k28 union [12264, 12309, 12330, 25357] with all its published
  dual frames AND the published k29 union [12264, 12311, 12346,
  34470] with all its published dual frames exactly; FOUR
  calibration entries ALL PASS (the measurer replicates the
  published k20 measurer e4a38925... definitions: is_direct =
  mask-contained, cbits+1 stones).
- dual frame: cost frames 12264 12 -> 11, 12315 108 -> 107, 12348
  103 -> 102, 34193 99 -> 98; direct frames 12264 12 -> 11,
  **12315 66 -> 66 NO DROP (the FOURTH observed direct-frame
  non-drop of the chain, following the k27 12322 56 -> 56, the k28
  12309 58 -> 58 and the k29 12311 67 -> 67; FOURTH consecutive;
  disclosed)**, 12348 65 -> 64, 34193 82 -> 81.
- update8 resolved 323 -> 324 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
  the identical group list).
- **joint greedy 43,216 -> 38,641 (-4,575)** - the LARGEST
  joint-greedy change of the whole k09..k30 chain (previous
  extremes: k27 -1, k28/k29 zero-change, k28 root0 +155), ending
  the three-step zero-change streak; unique_groups 2,115
  unchanged.  Disclosed as a MEASUREMENT of the deterministic
  greedy mechanism (single-element unknown-set changes can cascade
  through the choice/improve passes), no interpretation, verdict-
  neutral.  AND the root-level greedy moved the OTHER way: root 0
  greedy_union 2,943 -> 3,082 (+139) - the THIRD root-0 change of
  the chain (k28 +155, k29 -1, k30 +139) - AND the customary root-5
  single reroute DID occur (root 5 2,844 -> 2,843);
  free_thirds_now and uncovered_thirds_now churn ZERO on all 20
  roots.
- group_best_options_nonfree 2,076 unchanged.
- worklist 64,215 -> 64,214 (-1, the adopted row 415118 is listed
  ONCE in the baseline probe-worklist, probe_order 1 serving
  12264, single-serving like k26/k27/k28/k29): new head **k31 =
  s5 415119, key 1152921504606848033:16384, legal 92, serving
  class 12264, class_unknown_now 11**; second s5 415120 key
  1152921504606848033:32768 legal 92; third s5 415121 key
  1152921504606848033:65536 legal 77.
- inputs 6,937 -> 6,938; cache_rows_in_universe 1,093 -> 1,094;
  known_universe_indices 1,116 -> 1,117.

## VOID clause

This scratch assumes the k21..k29 adoption merged heads will be
byte-identical to the SCEN candidates 30db3ff3... / f8691176... /
18c12d75... / f2db44e2... / 887ba409... / b5ed6863... / 7a457795... /
cc2e24be... / ddb09867... respectively, and the worklist head at
the k30 selection equal to s5 415118.  If any adoption Part
produces a different merged head, or if the worklist head at the
actual k30 selection differs, this scratch is VOID as a
pre-registration and the formal k30 premeasure must re-derive
everything fresh (the SCEN candidate, clone and outputs remain
reusable as experiment facts).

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

- The same-push k31 premeasure scratch pre-measures the new
  worklist head k31 selected here (s5 415119), and the same-push
  k32 reescalation scratch pre-measures the k31 successor (s5
  415120).
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head +
  the published rows), the dependency graph, update8 json, board
  source, policy and quarantine files (all sha-pinned inside the
  clone).
- Working tree /home/user/lane69/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (hand-merge chain, clone recipe, gate sources 154f3b7a trio,
  zig d45312e6, the k22 kit gate_runner.sh 2f69483d and third_impl.js
  08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).

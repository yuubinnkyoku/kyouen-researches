# n11 k40 415128 15M adoption-premeasure PRE-DECLARATION SCRATCH fourteenth host (2026-11-30)

Fourteenth-host pre-declaration scratch for the k40 415128 15M
adoption premeasure (the LOSS worklist head pinned by the published
k40 415128 15M reescalation scratch), run while the k21 adoption
Part is still unpublished by its owner and the formal k33 WIN-row
treatment (WIN-stop rule) is still pending with the chain owner
(single-owner sequencing holds; NOTHING here adopts a row, consumes
a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
0a87ae0a... = the fast-lane K1452 publication; the long-lane chain
tip is d36f2f73... = the thirteenth-host k39 premeasure + k40
reescalation scratches).  No newer long-lane publication exists;
this scratch pre-measures the successor worklist head k40 selected
by the k39 premeasure.

## Environment reconstruction (all from published bytes, sha-verified)

- Pinned inputs sha-verified: dependency-graph 54f9c364..., Board
  independent.py 954d3a10..., policy 78655e94..., quarantine
  81d23160..., update8 b658290a... (identical five pins).
- Gate sources trio at commit 154f3b7a sha-verified (root
  9193f5b6..., residual micro 5976935d..., quarantine header
  2e36d694...); zig 0.13.0 tarball d45312e6... verified;
  fourteenth-host gate binary 0b949db3... (built `zig c++ -std=c++20
  -O2`); the k18 CALIBRATION replayed byte-exactly (raw sha256
  04975a19... including wall_s 5; k18 input csv 40a6aa78...
  byte-identical).

## Hand-merge (24 steps, every published pin byte-exact)

This host rebuilt the chain from the published k16 head a0aeb868...
(6,924 rows) + the published k17..k20 increment rows (verbatim from
the published adoption kits) + the published k21..k39 rows -
TWENTY-FOUR steps, every published pin reproduced byte-exactly:
k17 5d4106a5 pos 106, k18 0efa02ca pos 109, k19 eb147098 pos 105,
k20 a6dfdd15 pos 646, k21 30db3ff3 pos 767, k22 f8691176 pos 795,
k23 18c12d75 pos 1134, k24 f2db44e2 pos 1250, k25 887ba409 pos
1282, k26 b5ed6863 pos 1159, k27 7a457795 pos 106, k28 cc2e24be
pos 106, k29 ddb09867 pos 111, k30 2b6031d6 pos 112, k31 6c68bb53
pos 110, k32 27064e3a pos 111, k33 18ae9db2 pos 112, k34 6fab65dc
pos 113, k35 d326c729 pos 120, k36 86c87f57 pos 121, k37 f6535c2d
pos 122, k38 ee8f01a7 pos 123, k39 47b17ff0 pos 124 - and the NEW
step: k39 SCEN 47b17ff0... + the measured k40 LOSS row
`s5verdict,1152921504606848033,70368744177664,5,2,2543237`
(GATE-PASS 79,15000000,2,2543237 pinned by the published k40
reescalation scratch) gives the **k40 SCEN candidate
4abc60eef3bce7b8496a668ea152838726b0058e33fab8a31e73dfd2a1efc848
(6,948 rows WIN 235 / LOSS 6,713, insert row-pos 0-based 126)**.

## k39 baseline (same host)

The BASE side of the delta is this host's own k39 premeasure
reproduction: a three-region byte-clone of the published k22
refresh f306885e... run 3x from cold, all runs byte-identical AND
all four outputs byte-identical to the published thirteenth-host
pins: refresh-summary dc9e67e6..., closure-classes 90887658...,
per-root-coverage 35ee110c..., probe-worklist d5747294... (3,711,800
bytes; stdout 48488a78...).  A same-host byte-verified baseline.

## k40 premeasure clone (three-region byte-clone)

refresh-premeasure-k40-415128.py sha256
2d1cf913fa3701daa2702afbc70a09b9645eb5d0d7e356ae741b0ed5dc0aaa36:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions
against the published original.  The clone docstring is NEWLY
WRITTEN for this host (disclosed).  Run 3x from cold (~57 s each):
all outputs BYTE-IDENTICAL across the three runs - refresh-summary
0fc7b1f120378346efd11da20e0ee6d85fbb5411886e44b5bde1ecf720dcf95c,
closure-classes
105d0b185868903d3932e9d75dbe3cd3fd63b79c73ba175d35f55111da519252,
per-root-coverage
a8bc27d5909eee2751f1a0eba50aeb03f741640ac9f208367979aeb03be31def,
probe-worklist
48c491c5af4e82bd0b531d860fe3c46d74a64b4436b894e45da815378bed846f
(3,711,667 bytes; stdout f3549aa2...).

## MEASURED pre-registered deltas (k39 baseline -> k40 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; the k40 row is
  a LOSS row, so the Part EW/EM win-hit mechanism cannot fire).
- **MEASURED owner union of s5 415128 = [12264, 12307, 12352,
  34948]** (graph s4_cost membership; co-owner **34948 is ON-LADDER
  (baseline rank 31) - the SECOND on-ladder co-owner of the chain
  era after k36's 34906**; 12307 and 12352 are OFF-LADDER).
- dual frame: cost frames 12264 2 -> 1, 12307 103 -> 102,
  12352 99 -> 98, 34948 54 -> 53; direct frames 12264 2 -> 1,
  **12307 73 -> 73 NO DROP (the k40 row is a NON-IMMEDIATE
  descendant of 12307; disclosed)**, 12352 49 -> 48, 34948 54 -> 53
  (all 54 cost children of 34948 are direct).
- ladder: 796 rows STAY, membership churn ZERO.  **TIE-CROSSING
  (the k22/k36 type, the THIRD of the chain era): 34948 exits the
  3-class unknown-54 tie block (13758/14103/34912) rank 31 -> 28
  with unknown 54 -> 53, and the three tie-block classes shift down
  exactly one rank each (28 -> 29, 29 -> 30, 30 -> 31, unknown
  unchanged)**.  PLUS the rank-1 single-cell churn: the serving
  class 12264 unknown_now 2 -> 1 via its OWN row - the serving class
  is now ONE cost-unknown key away from ladder EXIT.
- worklist 64,204 -> 64,202 (**-2, DOUBLE-SERVING removal: the
  adopted key 415128 was listed TWICE in the baseline probe-worklist
  (probe_order 1 serving 12264 AND probe_order 1521 serving 34948);
  the SECOND double-serving removal of the chain era after k36**):
  new head **k41 = s5 415129, key 1152921504606848033:16777216,
  legal 88, serving class 12264, class_unknown_now 1**; second s5
  28037 (serving class 5343, legal 88); third s5 87306 (serving
  class 5343, legal 86); fourth s5 118693 (legal 91).
- update8 resolved 333 -> 334 (415128 added to
  resolved_among_baseline_requirement; remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win_hit_groups 40
  unchanged).
- joint greedy 41,236 -> 41,237 (**+1 - a single step again after
  the k39 +140 cascade**; unique_groups 2,115 unchanged).  Per-root
  greedy: **root 0 2,919 -> 3,106 (+187; free_thirds 7 -> 7 and
  uncovered 112 -> 112 unchanged, so the +187 is a JOINT
  re-selection bookkeeping cascade, NOT new coverage)** AND the
  customary root-5 single reroute 2,834 -> 2,833.
- group_best_options_nonfree unchanged (2,076 both sides).
- inputs 6,947 -> 6,948; cache_rows_in_universe 1,103 -> 1,104;
  known_universe_indices 1,126 -> 1,127.  board_verified_free 39
  unchanged.

## Independent offline measurer

A separate implementation (not the refresh code path) recomputes the
owner union and the cost/direct frames from the graph + SCEN caches
+ update8 receipts.  Calibration: k36 (union [12264, 12312, 12351,
34906], cost frames 6->5/106->105/101->100/97->96, direct 12312
70->70 non-drop), k37 (union [12264, 12316, 12347, 34681], full cost
+ direct frames), k38 (union [12264, 12320, 12340, 33261]) and k39
(union [12264, 12325, 12331, 27445], cost 3->2/111->110 x3, direct
3->2/77->77/81->81/97->96) ALL reproduced exactly (4/4 PASS).

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k39 LOSS rows adopted
byte-identically, the k40 LOSS row adopted into a merged head
byte-identical to the k40 SCEN candidate 4abc60ee..., and the
worklist head at the k40 selection equal to s5 415128.  If any
adoption Part produces a different merged head, or if the chain
owner's formal k33 WIN treatment does not adopt the k33 row
(WIN-stop), this scratch is VOID as a pre-registration and the
formal k40 premeasure must re-derive everything fresh (the SCEN
candidate, clone and outputs remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for any root, NOT a win-hit, NOT a coverage event, and NOT an
adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12307, 12352, 34948 and all co-owners): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k41 reescalation scratch pre-measures the new
  worklist head k41 selected here (s5 415129) at the 15M budget.
- Next premeasure: k41 SCEN = k40 SCEN 4abc60ee... (6,948 rows) +
  the k41 LOSS row (nodes pinned by the same-push k41 scratch);
  next worklist head from the k41 premeasure output.  After a
  hypothetical k41 LOSS adoption the serving class 12264 would reach
  class_unknown_now 0 - its ladder EXIT (first of the k-chain era;
  bookkeeping only).
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head +
  the published rows), and the sha-pinned planning inputs.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.  Working tree /home/user/lane73/ may be lost to env reset.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).

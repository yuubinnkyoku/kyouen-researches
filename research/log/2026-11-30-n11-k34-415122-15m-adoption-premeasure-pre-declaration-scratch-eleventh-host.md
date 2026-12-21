# n11 k34 415122 15M adoption-premeasure PRE-DECLARATION SCRATCH eleventh host (2026-11-30)

Eleventh-host pre-declaration scratch for the k34 415122 15M
adoption premeasure (the LOSS worklist head pinned by the published
k34 reescalation scratch `b9905492`), prepared while the k21
adoption Part is still unpublished by its owner and the formal k33
WIN-row treatment (WIN-stop rule) is still pending with the chain
owner (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the
push (HEAD 5078dab8... = the fast-lane K1449 completion commit; no
long-lane commits after b9905492... at session start; the k21
415109 15M adoption Part still NOT published).  This scratch
pre-measures the successor worklist head k34 selected by the k33
premeasure (whose census-flip measurements were published by the
tenth host and are byte-reproduced as the BASE side below).

## Environment reconstruction (all from published bytes, sha-verified)

Eleventh-host environment rebuilt from published bytes: pinned
inputs sha-verified (dependency-graph 54f9c364..., Board
independent.py 954d3a10..., policy 78655e94..., quarantine
81d23160..., update8 b658290a...); gate sources trio pinned at
commit 154f3b7a sha-verified (root 9193f5b6..., residual micro
5976935d..., quarantine header 2e36d694...); zig 0.13.0 tarball
d45312e6... verified; gate built with `zig c++ -std=c++20 -O2`
(eleventh-host binary da668c2c...); the k18 CALIBRATION replayed
byte-exactly in this session (raw sha256 04975a19... including
wall_s 5, byte-identical to the published k18 reescalation kit
raw; k18 input csv 40a6aa78... byte-identical).

## Hand-merge calibration (seventeen steps, all byte-exact)

The hand-merge chain was rebuilt from the published k16 head
a0aeb868... (6,924 rows) plus the published k17..k20 increment
rows (verbatim from the published adoption-kit increment files)
and the published k21..k33 rows (typed from the published logs):
k17 5d4106a5 (pos 106), k18 0efa02ca (pos 109), k19 eb147098
(pos 105), k20 a6dfdd15 (pos 646), k21 30db3ff3... (pos 767),
k22 f8691176... (pos 795), k23 18c12d75... (pos 1134), k24
f2db44e2... (pos 1250), k25 887ba409... (pos 1282), k26
b5ed6863... (pos 1159), k27 7a457795... (pos 106), k28
cc2e24be... (pos 106), k29 ddb09867... (pos 111), k30
2b6031d6... (pos 112), k31 6c68bb53... (pos 110), k32
27064e3a... (pos 111), k33 18ae9db2... (pos 112; the WIN row) -
SEVENTEEN steps, every published pin reproduced byte-exactly on
this host.

## k33 baseline (same host, published-pin byte-identity)

The BASE side of the delta is a same-host reproduction of the
tenth-host k33 premeasure: a three-region byte-clone of the
published k22 refresh f306885e... (docstring, CACHE path, expected
cache sha; computation region machine-verified byte-identical by
reverting the three regions; clone sha256 af2ba2a0...; the clone
docstring is NEWLY WRITTEN for this host, disclosed) run 3x from
cold against the reconstructed k33 SCEN 18ae9db2...: all outputs
BYTE-IDENTICAL across the three runs AND byte-identical to the
published tenth-host pins - refresh-summary 946108df...,
closure-classes c03ae0bb..., per-root-coverage 1cca65e8...,
probe-worklist bac88555... 3,712,235 B (the pins.merged_cache.path
field matches: this host uses the same kit-relative CACHE path
convention, full four-pin byte identity).

## k34 SCEN candidate (machine-typed)

The k34 SCEN candidate = the k33 SCEN candidate 18ae9db2...
(6,941 rows WIN 235 / LOSS 6,706) sort-inserted with the single
k34 LOSS row `s5verdict,1152921504606848033,131072,5,2,3983670`
(the GATE-PASS 90,15000000,2,3983670 row pinned by the published
k34 reescalation scratch): (lo,hi)-ordered insert at row-pos
0-based 113, giving 6,942 rows WIN 235 / LOSS 6,707, sha256
6fab65dc8b9fc00e6e6f5c8248ad03853c6283e70c201429397f625f3953c8c5.

## k34 premeasure clone (three-region byte-clone)

refresh-premeasure-k34-415122.py sha256
0beb2389d51739da0aca9254f0845c338e53f197bd27ebb4d5abf91d453e2eb4:
a three-region byte-clone of the published k22 refresh
f306885e... (docstring, CACHE path, expected cache sha); the
computation region is machine-verified byte-identical by
reverting the three regions against the published original.  The
clone docstring is NEWLY WRITTEN for this host (disclosed).  Run
3x from cold (~59 s each): all outputs BYTE-IDENTICAL across the
three runs - refresh-summary fa2c1e910e916df1435385b0f7c28d53176b281d3637e134ffdde64e98cc50b0,
closure-classes 1a472e36d2ef1bec1166135c3153636ec14f00ad5064563f36ea4c0373020aee,
per-root-coverage ca8ee097574d55115dec1a58ca76d81934095d024f77376ea4a4da6ec5815ddb,
probe-worklist 69008673879aa7cd2d675670d9d3be178b665c5f2a494d1b44593686770fca2f
3,712,178 B.

## MEASURED pre-registered deltas (k33 premeasure baseline -> k34 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; the k34 row
  is a LOSS row, so the Part EW/EM win-hit mechanism cannot fire;
  the three k33 WIN-flip classes 12318/12343/30110 stay
  excluded_now).  Cross-checked by an independent offline census
  reimplementation (method-copy of the k20 measurer e4a4a389)
  that reproduces both side censuses exactly.
- **MEASURED owner union of s5 415122 = [12264, 12323, 12335,
  21201]** (graph s4_cost membership; all three co-owners are
  OFF-LADDER, absent from the 796-row closure ladder).  The
  measurer method is calibrated by reproducing the published k20
  union [12264, 12284, 12285, 33304] with its published cost
  frames (22/105/111/109 -> 21/104/110/108) AND direct frames
  (22/39/73/69 -> 21/38/72/68), the published k27 union [12264,
  12322, 12336, 15587] (15/108/101/99 -> 14/107/100/98; direct
  12322 56 -> 56 non-drop), the published k28 union [12264,
  12309, 12330, 25357] (14/111/111/111 -> 13/110/110/110; direct
  12309 58 -> 58 non-drop, 12330 82 -> 81, 25357 84 -> 83), the
  published k29 union [12264, 12311, 12346, 34470] (13/110/112/
  112 -> 12/109/111/111; direct 13/67/91/95 -> 12/67/90/94) and
  the published k33 WIN union [12264, 12318, 12343, 30110]
  (cost 9/108/101/99 -> 8/107/100/98; direct 9/61/65/76 ->
  8/61/64/75) with its three census flips: SIX calibration
  entries ALL PASS.
- dual frame: cost frames 12264 8 -> 7, 12323 109 -> 108,
  12335 110 -> 109, 21201 112 -> 111; direct frames 12264 8 -> 7,
  **12323 63 -> 63 NO DROP AND 12335 74 -> 74 NO DROP - the
  FIRST observation of TWO simultaneous direct-frame non-drops in
  one adoption step of this chain (the k34 row is a NON-IMMEDIATE
  descendant of both 12323 and 12335; the k27/k28/k29/k33
  non-drops were single, disclosed)**, 21201 87 -> 86.
- update8 resolved 327 -> 328 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups unchanged).
- joint greedy 38,638 -> 38,637 (-1); unique_groups 2,115
  unchanged.  root 0 greedy_union 3,075 -> 3,074 AND the customary
  root-5 single reroute 2,840 -> 2,839; free_thirds_now and
  uncovered_thirds_now churn ZERO on all roots.
- group_best_options_nonfree 2,076 unchanged.
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264
  rank 1 unknown_now 8 -> 7 via its OWN row.
- worklist 64,211 -> 64,210 (-1, the adopted row 415122 is
  listed ONCE in the baseline probe-worklist, probe_order 1
  serving 12264, single-serving): new head **k35 = s5 415123,
  key 1152921504606848033:34359738368, legal 88, serving class
  12264, class_unknown_now 7**; second s5 415124 key
  1152921504606848033:68719476736 legal 79; third s5 415125 key
  1152921504606848033:137438953472 legal 90.
- inputs 6,941 -> 6,942; cache_rows_in_universe 1,097 -> 1,098;
  known_universe_indices 1,120 -> 1,121.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k32 adoption merged heads will be
byte-identical to the published SCEN pins, the k33 WIN row
adopted into a merged head byte-identical to the k33 SCEN
candidate 18ae9db2..., and the worklist head at the k34 selection
equal to s5 415122.  If any adoption Part produces a different
merged head, or if the chain owner's formal k33 WIN treatment
does not adopt the k33 row (WIN-stop), this scratch is VOID as a
pre-registration and the formal k34 premeasure must re-derive
everything fresh (the SCEN candidate, clone and outputs remain
reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is
NOT a verdict for any root, NOT a win-hit, NOT a coverage event,
and NOT an adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264, 12323, 12335, 21201 and all co-owners):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k35 reescalation scratch pre-measures the new
  worklist head k35 selected here (s5 415123) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head
  + the published rows), the dependency graph, update8 json,
  board source, policy and quarantine files (all sha-pinned
  inside the clone).
- Working tree /home/user/lane71/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log (gate sources 154f3b7a trio, zig d45312e6, gate_runner
  2f69483d, third_impl 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the
  chain owner).

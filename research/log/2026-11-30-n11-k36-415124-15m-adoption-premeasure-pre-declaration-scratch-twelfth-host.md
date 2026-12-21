# n11 k36 415124 15M adoption-premeasure PRE-DECLARATION SCRATCH twelfth host (2026-11-30)

Twelfth-host pre-declaration scratch for the k36 415124 15M
adoption premeasure (the LOSS worklist head pinned by the
published eleventh-host k36 reescalation scratch `eee3a093`),
prepared while the k21 adoption Part is still unpublished by its
owner and the formal k33 WIN-row treatment (WIN-stop rule) is
still pending with the chain owner (single-owner sequencing
holds; NOTHING here adopts a row, consumes a verdict, or claims
a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the
push (fast-lane K1450/K1451 commits only, path non-overlapping;
no long-lane commits after the same session family `eee3a093`;
the k21 415109 15M adoption Part still NOT published).  This
scratch pre-measures the successor worklist head k36 selected by
the published k35 premeasure, and pre-measures the NEXT head k37
at the 15M budget in the same push (see the same-push k37
reescalation scratch).

## Environment reconstruction (all from published bytes, sha-verified)

Twelfth-host environment rebuilt from published bytes: pinned
inputs sha-verified (dependency-graph 54f9c364..., Board
independent.py 954d3a10..., policy 78655e94..., quarantine
81d23160..., update8 b658290a...); gate sources trio pinned at
commit 154f3b7a sha-verified (root 9193f5b6..., residual micro
5976935d..., quarantine header 2e36d694...); zig 0.13.0 tarball
d45312e6... verified; gate built with `zig c++ -std=c++20 -O2`
(twelfth-host binary 609036c4...); the k18 CALIBRATION replayed
byte-exactly in this session (raw sha256 04975a19... including
wall_s 5, byte-identical to the published k18 reescalation kit
raw; k18 input csv 40a6aa78... byte-identical).

## Hand-merge calibration (fifteen steps, all byte-exact)

The hand-merge chain was rebuilt from the published k20 head
a6dfdd15... (6,928 rows, kit file sha-verified) plus the
published k21..k35 rows (typed from the published logs and
machine-verified by the pin at every step): k21 30db3ff3... (pos
767), k22 f8691176... (pos 795), k23 18c12d75... (pos 1134),
k24 f2db44e2... (pos 1250), k25 887ba409... (pos 1282), k26
b5ed6863... (pos 1159), k27 7a457795... (pos 106), k28
cc2e24be... (pos 106), k29 ddb09867... (pos 111), k30
2b6031d6... (pos 112), k31 6c68bb53... (pos 110), k32
27064e3a... (pos 111), k33 18ae9db2... (pos 112; the WIN row),
k34 6fab65dc... (pos 113), k35 d326c729... (pos 120) - FIFTEEN
steps, every published pin reproduced byte-exactly on this host.

## k35 baseline (same host, published-pin byte-identity)

The BASE side of the delta is a same-host reproduction of the
published eleventh-host k35 premeasure: a three-region byte-clone
of the published k22 refresh f306885e... (docstring, CACHE path,
expected cache sha; computation region machine-verified
byte-identical by reverting the three regions; BASE clone sha256
4762a8a3...; the clone docstring is NEWLY WRITTEN for this host,
disclosed) run 3x from cold against the reconstructed k35 SCEN
d326c729...: all outputs BYTE-IDENTICAL across the three runs AND
byte-identical to the published eleventh-host pins -
refresh-summary 4af3a991eecc89985851b30f3266007a15a0f94a729ffc28dce12e1696da7ca6,
closure-classes 78f3d5878ee74b2dff12bbf7259b2095a8ab6f37b0bd17a7c2377032be37ee9f,
per-root-coverage 61be62a2ac62707f3de042c33893fcdf412a074a2938fc5f561b5ad8ee5c500f,
probe-worklist 3d8dc93d24edeccc138b5132c727e3fbef9d05729ce7ad8ea89f9642f6b22bd3
3,712,116 B (the kit-relative CACHE path convention
`...adoption-premeasure-20261130/scen/...` reproduced with the
path field included, full four-pin byte identity).

## k36 SCEN candidate (machine-typed)

The k36 SCEN candidate = the k35 SCEN candidate d326c729...
(6,943 rows WIN 235 / LOSS 6,708) sort-inserted with the single
k36 LOSS row `s5verdict,1152921504606848033,68719476736,5,2,3167194`
(the GATE-PASS 79,15000000,2,3167194 row pinned by the published
k36 reescalation scratch): (lo,hi)-ordered insert at row-pos
0-based 121, giving 6,944 rows WIN 235 / LOSS 6,709, sha256
86c87f57a9a4b79a1c229a117eb00f114d00380f4fd1511023847fb5f6d6ee4c.

## k36 premeasure clone (three-region byte-clone)

refresh-premeasure-k36-415124.py sha256
4fbadd4325ee320b27c33d8e0c7589d926b35a988f5f8586db09df481dbd04fc:
a three-region byte-clone of the published k22 refresh
f306885e... (docstring, CACHE path, expected cache sha); the
computation region is machine-verified byte-identical by
reverting the three regions against the published original.  The
clone docstring is NEWLY WRITTEN for this host (disclosed).  Run
3x from cold (~59 s each): all outputs BYTE-IDENTICAL across the
three runs - refresh-summary 9b89fa6191a25ef3516d844ece28dcbf628c723fce359cf2c801db8e5cefc550,
closure-classes d7c6710fec1ca3a41c75c8a36f5d4a4f46b78cdeb73de163ff9c880a95cf1b3a,
per-root-coverage 203bf910f2e76b1d903408bc00ae85ffecfbd1a856fb6744ba5be2fc098b6cb1,
probe-worklist fd584d2487795127bcd04988a8f6f87623bb4fbeb065aa4730feab1cc2dfc6b5
3,711,989 B.

## MEASURED pre-registered deltas (k35 premeasure baseline -> k36 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; the k36 row
  is a LOSS row, so the Part EW/EM win-hit mechanism cannot fire;
  the three k33 WIN-flip classes 12318/12343/30110 stay
  excluded_now).  Cross-checked by an independent offline census
  reimplementation (statuses from graph + cache + update8 only)
  that reproduces both side censuses and the class-level
  statuses exactly, calibrated on the published k34->k35 step
  (both side counts, owner union [12264, 12306, 12349, 34935],
  cost frames 7/106/112/109 -> 6/105/111/108 and direct frames
  7/70/100/98 -> 6/70/99/97 reproduced EXACTLY with the k20
  measurer is_direct definition = mask-contained cost child,
  cbits+1 stones).
- **MEASURED owner union of s5 415124 = [12264, 12312, 12351,
  34906]** (graph s4_cost membership).  **The co-owner 34906 is
  ON-LADDER (BASE closure rank 473, unknown_now 97) - the FIRST
  on-ladder co-owner of the whole k09..k36 chain (every co-owner
  of k23..k35 was off-ladder; the serving class 12264 excepted);
  12312 and 12351 are OFF-LADDER, absent from the 796-row
  closure ladder.**
- dual frame: cost frames 12264 6 -> 5, 12312 106 -> 105,
  12351 101 -> 100, 34906 97 -> 96; direct frames 12264 6 -> 5,
  **12312 70 -> 70 NO DROP (the k36 row is a NON-IMMEDIATE
  descendant of 12312; follows the k34 double non-drop 12323/
  12335 and the single non-drops k27/k28/k29/k33/k35;
  disclosed)**, 12351 63 -> 62, 34906 86 -> 85.
- ladder: 796 rows STAY, membership churn ZERO.  **TIE-CROSSING
  rank churn: the 34906 drop 97 -> 96 takes it OUT of the
  27-class unknown-97 tie block; it re-enters at rank 447 and
  the 26 classes of the block (18876, 6286, 4195, 2261, 13708,
  1044, 5291, 19181, 21076, 2299, 15958, 15817, 1249, 22925,
  23015, 23075, 1548, 22309, 15855, 13686, 12666, 13804, 31584,
  4255, 12279, 1155) shift down one rank each (ranks 448..473)
  with unknown 97 unchanged - the k22-type tie-crossing, the
  SECOND of the chain era, disclosed.**  SINGLE-cell churn: the
  serving class 12264 rank 1 unknown_now 6 -> 5 via its OWN row.
- worklist 64,209 -> 64,207 (**-2, DOUBLE-SERVING removal**: the
  adopted row 415124 was listed TWICE in the baseline
  probe-worklist - probe_order 1 serving class 12264
  (class_unknown_now 6) AND probe_order 30877 serving class
  34906 (class_unknown_now 97, closure first 0 / third 108) -
  the first double-serving row removal since k22, a direct
  consequence of the first on-ladder co-owner): new head
  **k37 = s5 415125, key 1152921504606848033:137438953472, legal
  90, serving class 12264, class_unknown_now 5**; second s5
  415126 key 1152921504606848033:274877906944 legal 89; third
  s5 415127 key 1152921504606848033:549755813888 legal 91.
- update8 resolved 329 -> 330 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged).
- **joint greedy 38,636 -> 41,098 (+2,462) - the LARGEST
  joint-greedy INCREASE of the chain era (k30 -4,575 remains the
  largest move overall)**, a deterministic greedy cascade
  disclosed as bookkeeping, verdict-neutral; unique_groups
  2,115 unchanged.  root 0 greedy_union 3,073 -> 2,922 (-151,
  the second-largest root-0 change of the chain after k28 +155),
  root 12 2,923 -> 3,018 (+95, the first root-12 change of the
  k09..k36 era), and the customary root-5 single reroute
  2,838 -> 2,837; free_thirds_now and uncovered_thirds_now churn
  ZERO on all roots.
- group_best_options_nonfree 2,076 unchanged.
- inputs 6,943 -> 6,944; cache_rows_in_universe 1,099 -> 1,100;
  known_universe_indices 1,122 -> 1,123.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins, the k34/k35 LOSS rows
adopted into merged heads byte-identical to the k34/k35 SCEN
candidates 6fab65dc... / d326c729..., and the worklist head at
the k36 selection equal to s5 415124.  If any adoption Part
produces a different merged head, or if the chain owner's formal
k33 WIN treatment does not adopt the k33 row (WIN-stop), this
scratch is VOID as a pre-registration and the formal k36
premeasure must re-derive everything fresh (the SCEN candidate,
clone and outputs remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is
NOT a verdict for any root, NOT a win-hit, NOT a coverage event,
and NOT an adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264, 12312, 12351, 34906 and all co-owners):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k37 reescalation scratch pre-measures the new
  worklist head k37 selected here (s5 415125) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k20
  head + the published rows), and the sha-pinned planning inputs.
- Working tree /home/user/lane72/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log (gate sources 154f3b7a trio, zig d45312e6,
  gate_runner 2f69483d, third_impl 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the
  chain owner).

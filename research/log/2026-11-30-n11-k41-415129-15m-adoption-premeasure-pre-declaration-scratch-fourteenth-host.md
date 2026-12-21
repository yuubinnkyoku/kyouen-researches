# n11 k41 415129 15M adoption-premeasure PRE-DECLARATION SCRATCH fourteenth host (2026-11-30)

Fourteenth-host pre-declaration scratch for the k41 415129 15M
adoption premeasure (the LOSS worklist head pinned by the published
k41 415129 15M reescalation scratch), run while the k21 adoption
Part is still unpublished by its owner and the formal k33 WIN-row
treatment (WIN-stop rule) is still pending with the chain owner
(single-owner sequencing holds; NOTHING here adopts a row, consumes
a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
0a87ae0a... at fetch time = the fast-lane K1452 publication; the
long-lane chain tip is a0b0634c... = the k40 premeasure + k41
reescalation scratches).  No newer long-lane publication exists;
this scratch pre-measures the successor worklist head k41 selected
by the k40 premeasure.

## Environment reconstruction (all from published bytes, sha-verified)

Identical to the same-push k40 fourteenth-host premeasure: pinned
inputs 54f9c364.../954d3a10.../78655e94.../81d23160.../b658290a...,
gate sources trio at commit 154f3b7a (root 9193f5b6..., micro
5976935d..., quarantine 2e36d694...), zig 0.13.0 tarball
d45312e6..., fourteenth-host gate binary 0b949db3... (built
`zig c++ -std=c++20 -O2`), k18 calibration replayed byte-exactly
(raw 04975a19... including wall_s 5; input csv 40a6aa78...).

## Hand-merge (24 steps, every published pin byte-exact)

This host rebuilt the chain from the published k16 head a0aeb868...
plus the published k17..k40 rows - TWENTY-FOUR steps, every pin
reproduced byte-exactly (k17..k40 positions
106/109/105/646/767/795/1134/1250/1282/1159 then
106,106,111,112,110,111,112,113,120,121,122,123,124,126).  The
k40 baseline 3-run clone reproduced the published fourteenth-host
pins (summary 0fc7b1f1..., closure 105d0b18..., per-root
a8bc27d5..., worklist 48c491c5...; stdout f3549aa2...) byte-exactly
on this host.

## k41 SCEN candidate

k40 SCEN 4abc60ee... (6,948 rows) + the measured k41 LOSS row
`s5verdict,1152921504606848033,16777216,5,2,2889311` (GATE-PASS
88,15000000,2,2889311 pinned by the published k41 reescalation
scratch; third_impl pair LOSS(2) nodes 3,288,151 / expansion
1,966,871) gives the **k41 SCEN candidate
c49c0eb104a9d95885065eae0551d86b583bf64a4905adbdf08779c34807fee4
(6,949 rows WIN 235 / LOSS 6,714, insert row-pos 0-based 115)**.

## k41 premeasure clone (three-region byte-clone)

refresh-premeasure-k41-415129.py sha256
e97e584d4a2a615d37fc38ee880afa4e69ca3d65816505db639dc2b5c87160de:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha; the clone docstring is
NEWLY WRITTEN for this host, disclosed).  Run 3x from cold: all
outputs BYTE-IDENTICAL across the three runs - refresh-summary
a7e7fb1a8c14cb88b26e4afb9723773f3f4142006f2418681aad3eb438d74c2d,
closure-classes
8662cbc00f58f01a5a600113419ef68d24e94996b9d676f81718883f856ba1f3,
per-root-coverage
56594a0a0a4a95784f506c5330d3ef3db7eb90c802095083223da903b71ff1f2,
probe-worklist
a01c404af9582d8f8efb5eb584aea596bb38ab5ef6a93289edf5009f4e73f534
(3,711,608 bytes; stdout 39469a77...).

## MEASURED pre-registered deltas (k40 baseline -> k41 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL; the k41 row is a LOSS row,
  so the Part EW/EM win-hit mechanism cannot fire).
- **MEASURED owner union of s5 415129 = [12264, 12305, 12344,
  34769]** (graph s4_cost membership; ALL THREE co-owners are
  OFF-LADDER).
- dual frame: cost frames 12264 1 -> 0, 12305 108 -> 107, 12344
  112 -> 111, 34769 107 -> 106; direct frames 12264 1 -> 0, **12305
  65 -> 65 NO DROP (the k41 row is a NON-IMMEDIATE descendant of
  12305; disclosed)**, 12344 95 -> 94, 34769 92 -> 91.
- ladder: **796 -> 795 rows - the serving class 12264 EXITS the
  ladder (class_unknown_now 1 -> 0 via its OWN row; the FIRST
  ladder EXIT of the k-chain era)**.  Every remaining ladder class
  shifts down exactly one rank (whole-ladder -1 rank shift, unknown
  counts unchanged).
- **NEW rank-1 class: 5343 (unknown 46)** - the first non-12264
  rank-1 of the k-chain era.
- worklist 64,202 -> 64,201 (**-1 single-serving removal: the
  adopted key 415129 is removed from its probe_order-1 slot; no
  double-serving this time**): new head **k42 = s5 28037, key
  1315631633331650560:0, legal 88, serving class 5343,
  class_unknown_now 46** - the FIRST non-12264 worklist head of the
  k-chain era; second s5 87306 (serving class 5343, legal 86).
- update8 resolved 334 -> 335 (415129 added to
  resolved_among_baseline_requirement; remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win_hit_groups 40
  unchanged).
- joint greedy 41,237 -> 41,236 (**-1**; unique_groups 2,115
  unchanged).  Per-root greedy: **root 0 3,106 -> 3,153 (+47;
  free_thirds 7 and uncovered 112 unchanged, so the +47 is a JOINT
  re-selection bookkeeping cascade, NOT new coverage)** AND the
  customary root-5 single reroute 2,833 -> 2,832.
- **group_best_options_nonfree 2,076 -> 2,070 (-6)**.
- inputs 6,948 -> 6,949; cache_rows_in_universe 1,104 -> 1,105;
  known_universe_indices 1,127 -> 1,128.  board_verified_free 39
  unchanged.

## Independent offline measurer

The separate owner-union/frame measurer (calibrated k36/k37/k38/k39
4/4 PASS on this host, byte-matching the published deltas)
reproduces the k41 union [12264, 12305, 12344, 34769] and every
cost/direct frame above from the graph + SCEN caches + update8
receipts.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k40 LOSS rows adopted
byte-identically, the k41 LOSS row adopted into a merged head
byte-identical to the k41 SCEN candidate c49c0eb1..., and the
worklist head at the k41 selection equal to s5 415129.  If any
adoption Part produces a different merged head, or if the chain
owner's formal k33 WIN treatment changes the chain, this scratch is
VOID as a pre-registration and the formal k41 premeasure must
re-derive everything fresh (the SCEN candidate, clone and outputs
remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  The ladder
EXIT of class 12264 is scheduling bookkeeping only: class 12264 and
every other closure class remain UNKNOWN.  Nothing was adopted in
this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264, 12305, 12344, 34769 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k42 reescalation scratch pre-measures the NEW
  worklist head k42 selected here (s5 28037, serving class 5343) at
  the 15M budget.
- Next premeasure: k42 SCEN = k41 SCEN c49c0eb1... (6,949 rows) +
  the k42 row (nodes pinned by the same-push k42 scratch); next
  worklist head from the k42 premeasure output.  NOTE: if the k42
  row is a WIN row, its formal treatment (WIN-stop, like k33) is
  the chain owner's decision; a WIN row must NOT be folded into a
  SCEN candidate before that decision.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.  Working tree /home/user/lane73/ may be lost to env reset.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).

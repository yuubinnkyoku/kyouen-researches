# n11 k28 415116 15M adoption-premeasure PRE-DECLARATION SCRATCH seventh host (2026-11-30)

Seventh-host pre-declaration scratch for the k28 415116 15M
adoption premeasure (the worklist-head LOSS pinned by the k28
reescalation scratch), prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds; the
k22 adoption Part belongs to this lane and stays gated; NOTHING here
adopts a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD 51eb7b68 = the high-speed lane K1441 commit, fetch-back
verified in that session; the k21 415109 15M adoption Part is still
NOT published - confirmed by a direct probe of both the declaration
and the completion log paths, both MISSING).  This scratch extends
the pre-declaration chain (k24 premeasure 40fd6451, k25 premeasure
580e0a08, k26/k27 premeasures of the sixth-host series).

## Environment reconstruction (all from published bytes, sha-verified)

Seventh-host environment rebuilt from published bytes: pinned
inputs sha-verified (graph 54f9c364..., Board 954d3a10..., policy
78655e94..., quarantine 81d23160..., update8 b658290a...); k16..k20
head caches sha-verified (a0aeb868... / 5d4106a5... / 0efa02ca... /
eb147098... / a6dfdd15...) plus the k17..k20 increment caches; gate
sources trio pinned at commit 154f3b7a sha-verified (root
9193f5b6..., micro 5976935d..., quarantine 2e36d694...); zig 0.13.0
tarball d45312e6... verified; gate built with `zig c++ -std=c++20
-O2` (seventh-host binary 66d4ba39...); the k18 CALIBRATION replayed
byte-exactly in this session (raw sha256 04975a19... including
wall_s 5 on both passes; published k18 input csv 40a6aa78...
sha-verified).

## k28 SCEN candidate (hand-merge chain, machine-typed)

The k28 SCEN candidate = the k27 SCEN candidate 7a457795... (6,935
rows WIN 234 / LOSS 6,701) sort-inserted with the single k28 LOSS row
`s5verdict,1152921504606848033,8,5,2,4423695` (the GATE-PASS
91,15000000,2,4423695 row pinned by the published k28 reescalation
scratch): (lo,hi)-ordered insert at row-pos 0-based 106, giving
6,936 rows WIN 234 / LOSS 6,702, sha256
cc2e24be9f92efe05ae2cead9267582a2ff9d585125e71519f935224b600f118.
Thirteen-step hand-merge calibration state: the first twelve steps
(k16..k27 SCEN) reproduce published pins byte-exactly (k17..k20
against the published head files at pos 106/109/105/646; k21..k27
against the published SCEN pins 30db3ff3...(767) / f8691176...(795) /
18c12d75...(1134) / f2db44e2...(1250) / 887ba409...(1282) /
b5ed6863...(1159) / 7a457795...(106)); the thirteenth step is this
new candidate.

## k28 premeasure clone (three-region byte-clone)

refresh-premeasure-k28-415116.py sha256
83566784285d3bd58d2cd677aec941e73e4c6e7c0ef9714e2339d58c12c6c5dc:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions.
The clone docstring is NEWLY WRITTEN for this host (the sixth-host
precedent, disclosed).  Run 3x from cold: all outputs
BYTE-IDENTICAL across the three runs (refresh-summary d4cb6360...,
closure-classes 935ecbdd..., per-root-coverage bdbeaef3...,
probe-worklist 185f595e... 3,712,534 B).

## k27 baseline reproduction (same host)

Before measuring the k28 candidate, the k27 baseline was re-run from
the k27 baseline clone b3baf926... in this same seventh-host
session: all four published pins reproduced BYTE-EXACTLY
(refresh-summary 2637a400..., closure-classes 1ec38081...,
per-root-coverage a27babc5..., probe-worklist 24b17533...
3,712,587 B) - the measurement delta below is taken against a
same-host byte-verified baseline, not against published bytes of a
different host.

## MEASURED pre-registered deltas (vs the seventh-host k27 premeasure baseline)

- census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
  39 / excluded 390 identical on both sides; the measurer definition
  recount agrees with the refresh census on both sides).
- ladder: 796 rows STAY, membership churn ZERO, SINGLE-cell churn:
  the serving class 12264 rank 1 unknown_now 14 -> 13 via its OWN
  row; NO rank churn anywhere else, NO tie-crossing (the
  k23/k24/k26/k27 pattern, unlike k22/k25).
- **MEASURED owner union of s5 415116 = [12264, 12309, 12330,
  25357]** - all four are immediate direct-superset owner
  descendants of the adopted row (the k20..k27 pattern); co-owners
  12309, 12330 and 25357 are ALL OFF-LADDER (absent from
  closure-classes.csv).  Method: graph s4_cost membership of the
  adopted s5 index, calibrated this session by reproducing the
  published k20 union [12264, 12284, 12285, 33304] with all its
  published dual frames (cost 22->21 / 105->104 / 111->110 /
  109->108; direct 22->21 / 39->38 / 73->72 / 69->68) and the
  published k27 union [12264, 12322, 12336, 15587] with all its
  published dual frames (cost 15->14 / 108->107 / 101->100 /
  99->98; direct 15->14 / 56->56 / 65->64 / 70->69) exactly; both
  calibration entries PASS (the measurer replicates the published
  k20 measurer e4a38925...).
- dual frame (is_direct = mask-contained, cbits+1 stones, the
  published k20 measurer e4a38925... definition): cost frames 12264
  14 -> 13, 12309 111 -> 110, 12330 111 -> 110, 25357 111 -> 110;
  direct frames 12264 14 -> 13, **12309 58 -> 58 NO DROP (the SECOND
  observed direct-frame non-drop of the chain, following the k27
  12322 56 -> 56; disclosed)**, 12330 82 -> 81, 25357 84 -> 83.
- update8 resolved 321 -> 322 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
  the identical group list).
- **joint greedy 43,216 UNCHANGED** (unique_groups 2,115 unchanged)
  - the SECOND consecutive zero-change (k27 was the first decrease;
  k28 zero-change; disclosed as a measurement, no interpretation).
- **root 0 greedy_union 2,789 -> 2,944 (+155)** - the FIRST large
  root-0 greedy_union change of the chain (distinct from the
  customary root-5 single reroute, which did NOT occur this step);
  free_thirds_now and uncovered_thirds_now churn ZERO on all 20
  roots (bookkeeping only, verdict-neutral; disclosed).
- group_best_options_nonfree 2,076 unchanged.
- worklist 64,217 -> 64,216 (-1, the adopted row 415116 is listed
  ONCE in the baseline probe-worklist, probe_order 1 serving 12264,
  single-serving like k26/k27): new head **k29 = s5 415117, key
  1152921504606848033:33554432, legal 91, serving class 12264
  unknown_now 13**; second s5 415118 key
  1152921504606848033:67108864 legal 79; third s5 415119 key
  1152921504606848033:16384 legal 92.
- inputs 6,935 -> 6,936; cache_rows_in_universe 1,091 -> 1,092;
  known_universe_indices 1,114 -> 1,115.

## VOID clause

This scratch assumes the k21..k27 adoption merged heads will be
byte-identical to the SCEN candidates 30db3ff3... / f8691176... /
18c12d75... / f2db44e2... / 887ba409... / b5ed6863... / 7a457795...
respectively, and the worklist head at the k28 selection equal to
s5 415116.  If any adoption Part produces a different merged head,
or if the worklist head at the actual k28 selection differs, this
scratch is VOID as a pre-registration and the formal k28 premeasure
must re-derive everything fresh (the SCEN candidate, clone and
outputs remain reusable as experiment facts).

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
  f306885e..., the k28 SCEN candidate (regenerable from the k27 SCEN
  7a457795... + the k28 LOSS row), the dependency graph, update8
  json, board source, policy and quarantine files (all sha-pinned
  inside the clone).
- Working tree /home/user/lane67/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log and the same-push k29 reescalation scratch.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).

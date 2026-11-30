# n11 k44 118693 25M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k44 118693 reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the
probe_order-3 worklist entry selected by the k41 415129 15M
adoption premeasure, run while the k42/k43 worklist WIN rows'
formal treatments (WIN-stop, k33 precedent) are pending with the
chain owner, the k21 adoption Part is still unpublished by its
owner, and the formal k33 WIN-row treatment is likewise still
pending (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
9d849f56... = the same-host k41 premeasure + k42 + k43
reescalation scratches).  Target row: the k41 premeasure worklist
probe_order-3 entry **k44 = s5 118693, key
`1171516445255794689:0`, legal 91, serving class 5343
(class_unknown_now 46), membership_class_count 4**.  Non-committal
experiment fact, like k43: if the chain owner WIN-stops class 5343
on a pending row, this measurement remains a reusable fact only.

## Probe row (machine-typed from the k41 premeasure worklist)

input csv `target,0,5,1171516445255794689,0,91,0,0,0,0,0` sha256
466f713d84104d70cfd377e1b1f6dab1dd1ef5aea210c7adbcacdfa3a012c22e
(identical bytes reused at both budgets).

## Gate at the STANDARD 15M budget: BUDGET EXHAUSTED (first of the
k-chain era)

GATE_BIN 0b949db3... (fourteenth-host binary; gate sources trio at
commit 154f3b7a; zig 0.13.0 d45312e6...; k18 calibration raw
byte-exact on this host), arguments `--n=11 --memo=22 --only=5
--exact-order=count --exact-replay-budget=15000000
--exact-replay=k44.csv`.  FOUR fresh-cold passes, ALL FOUR:

- replay row `replay,0,5,91,0,15000000,0,15000000,<wall>,1171516445255794689,0`
- **result 0 (UNRESOLVED at the 15,000,000 budget), nodes
  15,000,000 = the full budget** - the FIRST budget-exhausted
  worklist head of the k-chain era (disclosed; k38..k43 all
  resolved within 15M)
- wall_s 29/28/28/28; raw shas
  568fe5c1131a986e3c08632f5238c6e1f5a7152d251ba403c8bc51602f8ba0c7 (x1, wall 29) /
  7e7d9890f6c81da93ed55b8e07ad2d27e025a80e270bb20b398e135330036a37 (x3, wall 28) -
  differ ONLY in wall_s; every other field identical on all four

NO GATE-PASS is claimable at 15M for this row (no verdict was
produced at that budget).

## Gate reescalated to 25M: WIN(1), 4/4 node-exact

Same binary and arguments with
`--exact-replay-budget=25000000`.  FOUR fresh-cold passes, ALL
FOUR:

- replay row `replay,0,5,91,0,25000000,1,15616012,29,1171516445255794689,0`
- **WIN(1), nodes 15,616,012** (62.5% of the 25,000,000 budget; the
  15M-standard budget was insufficient by ~620k nodes),
  wall_s 29 on all four passes
- ALL FOUR raws BYTE-IDENTICAL sha256
  1a209d976234ead08a1357ffbd3143f0bfcaba927e6ee873c283705ab49a811a
  (no wall straddle; disclosed)
- GATE-PASS line `91,25000000,1,15616012` (determinism 4/4,
  node-exact)

The published gate_runner.sh 2f69483d (k22 reescalation kit) was
reused live in kit layout at the 25M budget: `k44 GATE-PASS
91,25000000,1,15616012` (2-pass determinism; both kit raws
byte-identical 1a209d97...).

## third_impl pair (independent implementation, no node-budget cap)

third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
(`--lo=1171516445255794689 --hi=0 --stones=5 --legal=91
--row=r0`), TWO cold passes:

- both `third,r0,5,91,91,1,18707043,9558720,...` - **WIN(1), nodes
  18,707,043, expansion count 9,558,720**, legal 91 == 91 clean,
  quads 95,670, ttOverwrites 14,512,739, memoPower 22
- wall_s 49.31 / 49.01; raw shas
  284afe2fbcd033d431ee7d778671b681bbaf702ab6579807675fecb9ac9466e3 /
  edf720d51b240f5c111dffef8f82563b6782c7018a32e698460c8fe2d65c2752
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on WIN for this row (gate at
the 25M reescalation budget, third_impl uncapped).  This is the
THIRD CONSECUTIVE worklist WIN serving class 5343 (after k42 28037
and k43 87306, same-host chain tip).

## Chain note (bookkeeping, no claim)

If the chain owner adopts it, the hypothetical row (gate nodes at
the reescalated budget, k33 precedent) would be
`s5verdict,1171516445255794689,0,5,1,15616012`; the WIN-stop rule
would fire for the serving class 5343.  The formal treatment stays
with the chain owner; NOTHING is adopted here and class 5343 stays
UNKNOWN.  The 15M standard budget proving insufficient for this
row is itself an experiment fact: future reescalation kits may need
a budget knob (this scratch pinned 25M as sufficient).

## Hypothetical-adoption premeasure (offline, disclosed as such)

The independent offline measurer (k36..k39-calibrated 4/4 PASS) was
run on the HYPOTHETICAL cache sha256
7616a4500255aa11a73d7c93a5c54bfaaa7643794ae9ca81884ce8d5253ff614
(k41 SCEN c49c0eb1... + the k42/k43/k44 HYPOTHETICAL WIN rows
appended; NOT a SCEN candidate while the owner decisions are
pending): owner union of the k44 key = **[3425, 3426, 5343,
27532]** (matching membership_class_count 4).  Against the
k43-hypothetical base (dfba0a06...): cost frames 3425 105 -> 104
(direct 48 -> 47, direct-complete), 3426 109 -> 108 (**direct
75 -> 75 NO DROP - the k44 row is a NON-IMMEDIATE descendant of
3426; disclosed**), **5343 44 -> 43 (direct 24 -> 23 of
direct_size 32)**, 27532 111 -> 110 (direct 59 -> 58,
direct-complete).  Experiment-fact bookkeeping only; no adoption.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k41 LOSS rows adopted
byte-identically, the k41 LOSS row adopted into a merged head
byte-identical to the k41 SCEN candidate c49c0eb1..., and the
worklist at the k44 selection equal to the k41 premeasure worklist.
If any adoption Part produces a different merged head, or the
k33/k42/k43/k44 formal WIN treatments change the chain, this
scratch is VOID as a pre-registration and the formal k44
reescalation must re-derive everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3425, 3426, 27532 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  The 15M
budget-exhaustion result 0 is NOT a verdict of any kind - it is an
incomplete search at that budget.

## Reproducibility notes for the next session

- The k42/k43/k44 WIN rows' formal treatments (WIN-stop, k33
  precedent) are the chain owner's decisions; do NOT fold them into
  a SCEN candidate before those decisions.  While pending, the
  next candidate heads are the remaining class-5343 worklist
  entries (probe_order 4 = s5 124331, key
  1171516445255794690:0, legal 91; probe_order 5 = s5 129823, key
  1171516445255794692:0, legal 88; ...) - non-committal experiment
  facts.  Note: the 15M standard budget may prove insufficient
  (k44 precedent: use 25M).
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).

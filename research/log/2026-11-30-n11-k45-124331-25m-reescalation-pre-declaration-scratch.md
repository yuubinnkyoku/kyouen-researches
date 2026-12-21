# n11 k45 124331 25M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k45 124331 reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the
probe_order-4 worklist entry selected by the k41 415129 15M
adoption premeasure, run while the k42/k43/k44 worklist WIN rows'
formal treatments (WIN-stop, k33 precedent) are pending with the
chain owner, the k21 adoption Part is still unpublished by its
owner, and the formal k33 WIN-row treatment is likewise still
pending (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
7c2a2c98... = the same-host k41 premeasure + k42 + k43 + k44
reescalation scratches).  Target row: the k41 premeasure worklist
probe_order-4 entry **k45 = s5 124331, key
`1171516445255794690:0`, legal 89, serving class 5343
(class_unknown_now 46), membership_class_count 4**.  Non-committal
experiment fact, like k43/k44.  Measured DIRECTLY at the 25M
reescalation budget (k44 precedent: neighboring rows of this
worklist block can exceed the 15M standard budget).

## Probe row (machine-typed from the k41 premeasure worklist)

input csv `target,0,5,1171516445255794690,0,89,0,0,0,0,0` sha256
404e59ee2088df6b8da7c83a9b9bc903a0aa1f26dffd8ed4754fc38ad7192d05.

## Gate (fourteenth-host binary, 25M budget, 4 cold passes)

GATE_BIN 0b949db3... (fourteenth-host binary; gate sources trio at
commit 154f3b7a: root 9193f5b6..., micro 5976935d..., quarantine
2e36d694...; zig 0.13.0 d45312e6...; k18 calibration raw
byte-exact 04975a19... including wall_s 5 on this host), arguments
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay-budget=25000000 --exact-replay=k45.csv`.  FOUR
fresh-cold passes (one process per pass), ALL FOUR:

- replay row `replay,0,5,89,0,25000000,1,15957877,<wall>,1171516445255794690,0`
- **WIN(1), nodes 15,957,877** (63.8% of the 25,000,000 budget;
  ABOVE the 15M standard budget like k44 - the second consecutive
  >15M row of this worklist block), wall_s 30/29/29/30
  (2-value straddle, disclosed)
- raw shas c31a1702440d9a386036bb4a39ddac69060cb1c5ccd4cef13d4213c5e073cc95 (x2, wall 30) / e87ae926290950a0a32dd931b2ed0c01141cc307b0a7b9b9aa528612320792d8 (x2, wall 29) -
  the raws differ ONLY in the wall_s field (the k16-precedent
  straddle disclosure); every other field including nodes is
  IDENTICAL on all four
- GATE-PASS line `89,25000000,1,15957877` (determinism 4/4 on all
  node fields, node-exact)

The published gate_runner.sh 2f69483d (k22 reescalation kit) was
reused live in kit layout at the 25M budget: `k45 GATE-PASS
89,25000000,1,15957877` (2-pass determinism; node fields
compared, wall straddle tolerated by the gate fields 4/6/7/8
check).

## third_impl pair (independent implementation, no node-budget cap)

third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
(`--lo=1171516445255794690 --hi=0 --stones=5 --legal=89
--row=r0`), TWO cold passes:

- both `third,r0,5,89,89,1,19039348,9973293,...` - **WIN(1), nodes
  19,039,348, expansion count 9,973,293**, legal 89 == 89 clean,
  quads 95,670, ttOverwrites 14,845,044, memoPower 22
- wall_s 51.55 / 51.73; raw shas
  3b0b5b75acabec12422aa0675916a85c50061f462a460bcc17b0bb95723adf40 /
  df6f09961bd5bb5a9d900e0d532f2acd75c713a644d01ab490e44a7a4c1007b6
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on WIN for this row.  This
is the FOURTH CONSECUTIVE worklist WIN serving class 5343 (after
k42 28037, k43 87306, k44 118693, same-host chain tip).

## Chain note (bookkeeping, no claim)

If the chain owner adopts it, the hypothetical row (gate nodes at
the reescalated budget, k33 precedent) would be
`s5verdict,1171516445255794690,0,5,1,15957877`; the WIN-stop rule
would fire for the serving class 5343.  The formal treatment stays
with the chain owner; NOTHING is adopted here and class 5343 stays
UNKNOWN.

## Hypothetical-adoption premeasure (offline, disclosed as such)

The independent offline measurer (k36..k39-calibrated 4/4 PASS) was
run on the HYPOTHETICAL cache sha256
287d73d67674c353a22180446f46d3e71dfebc5cfc89c32497ab115ae7a38ffc
(k41 SCEN c49c0eb1... + the k42/k43/k44/k45 HYPOTHETICAL WIN rows
appended; NOT a SCEN candidate while the owner decisions are
pending): owner union of the k45 key = **[3535, 3536, 5343,
28079]** (matching membership_class_count 4).  Against the
k44-hypothetical base (7616a450...): cost frames 3535 104 -> 103
(direct 48 -> 47, direct-complete), 3536 109 -> 108 (**direct
69 -> 69 NO DROP - the k45 row is a NON-IMMEDIATE descendant of
3536; disclosed**), **5343 43 -> 42 (direct 23 -> 22 of
direct_size 32)**, 28079 116 -> 115 (direct 62 -> 61,
direct-complete).  Experiment-fact bookkeeping only; no adoption.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k41 LOSS rows adopted
byte-identically, the k41 LOSS row adopted into a merged head
byte-identical to the k41 SCEN candidate c49c0eb1..., and the
worklist at the k45 selection equal to the k41 premeasure worklist.
If any adoption Part produces a different merged head, or the
k33/k42/k43/k44/k45 formal WIN treatments change the chain, this
scratch is VOID as a pre-registration and the formal k45
reescalation must re-derive everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3535, 3536, 28079 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The k42..k45 WIN rows' formal treatments (WIN-stop, k33
  precedent) are the chain owner's decisions; do NOT fold them into
  a SCEN candidate before those decisions.  While pending, the next
  candidate heads are the remaining class-5343 worklist entries
  (probe_order 5 = s5 129823, key 1171516445255794692:0, legal 88;
  probe_order 6 = s5 135236, key 1171516445255794696:0, legal 95;
  ...) - non-committal experiment facts.  This worklist block's
  rows exceed the 15M standard budget (k44/k45 precedent: use 25M).
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).

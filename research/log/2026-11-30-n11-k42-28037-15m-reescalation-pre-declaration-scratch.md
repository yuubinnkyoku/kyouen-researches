# n11 k42 28037 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k42 28037 15M reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the NEW
worklist head selected by the k41 415129 15M adoption premeasure
(same-push log: fourteenth-host k41 premeasure), while the k21
adoption Part is still unpublished by its owner and the formal k33
WIN-row treatment (WIN-stop rule) is still pending with the chain
owner (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (long-
lane chain tip a0b0634c... at fetch time; a later fast-lane commit
2a997c27... K1453 touches no long-lane file).  Target row: the k41
premeasure worklist head **k42 = s5 28037, key
`1315631633331650560:0`, legal 88, serving class 5343
(class_unknown_now 46), probe_order 1 - the FIRST non-12264 worklist
head of the k-chain era** (after the 12264 ladder EXIT pinned by the
k41 premeasure).

## Probe row (machine-typed from the k41 premeasure worklist)

input csv `target,0,5,1315631633331650560,0,88,0,0,0,0,0` sha256
8083b62e425505e8957a5d046d7754032bf9ddfc69d6b36bb81ebdacab1401d4.

## Gate (fourteenth-host binary, 4 cold passes)

GATE_BIN 0b949db3... (fourteenth-host binary; gate sources trio at
commit 154f3b7a: root 9193f5b6..., micro 5976935d..., quarantine
2e36d694...; zig 0.13.0 d45312e6...; k18 calibration raw
byte-exact 04975a19... including wall_s 5 on this host), arguments
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay-budget=15000000`.  FOUR fresh-cold passes (one
process per pass), ALL FOUR:

- replay row `replay,0,5,88,0,15000000,1,13183855,<wall>,1315631633331650560,0`
- **WIN(1), nodes 13,183,855** (87.9% of the 15,000,000 budget),
  wall_s 25/24/26/24 (a 3-value straddle, disclosed)
- raw shas b1f15cf7f88b1420961fecc2ec0da4418bc49171e5477ecf8c7e62c3fe1ec630 / 915165d56e5f0016076f7ad92b858e313f254b6a2fab2fb228a9f318d08a6c2e (x2) / b8ff278d4e1f0f0739ebf9f1513d72d47cbf40202e9c6bf856cc83ac0407c57c -
  the FOUR raws differ ONLY in the wall_s field (the k16-precedent
  straddle disclosure); every other field including nodes is
  IDENTICAL on all four
- GATE-PASS line `88,15000000,1,13183855` (determinism 4/4 on all
  node fields, node-exact)

The published gate_runner.sh 2f69483d (k22 reescalation kit) was
reused live in kit layout (GATE_BIN pointed at the fourteenth-host
binary): `k42 GATE-PASS 88,15000000,1,13183855` (2-pass
determinism; both kit raws byte-identical b1f15cf7... on this
invocation; node fields compared, wall straddle tolerated by the
gate fields 4/6/7/8 check).

## third_impl pair (independent implementation)

third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
(`--lo=1315631633331650560 --hi=0 --stones=5 --legal=88
--row=r0`), TWO cold passes:

- both `third,r0,5,88,88,1,15677345,8277865,...` - **WIN(1), nodes
  15,677,345, expansion count 8,277,865**, legal 88 == 88 clean,
  quads 95,670, ttOverwrites 11,483,041, memoPower 22
- wall_s 42.76 / 41.76; raw shas
  3891f41bf8f833e0e4e1695356e266b96a8bdeb2828a599559cceb6bb2badc06 /
  000d5cb77fab3451baa78d9b7b321972a6a4358307c7a4a3cf1033753660f335
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on WIN for this row at the
15M budget.

## Chain note (bookkeeping, no claim)

If the chain owner adopts it, this would be the SECOND worklist-head
WIN of the k-chain era (after k33) and the WIN-stop rule would fire
for the serving class 5343.  The hypothetical adopted row (gate
nodes, k33 precedent) would be
`s5verdict,1315631633331650560,0,5,1,13183855`.  The formal
treatment (WIN-stop, k33 precedent) stays with the chain owner;
NOTHING is adopted here and class 5343 stays UNKNOWN.

## Hypothetical-adoption premeasure (offline, disclosed as such)

The independent offline measurer (k36..k39-calibrated 4/4 PASS) was
run on the HYPOTHETICAL k41-SCEN + WIN-row cache (sha256
ffdf489b44bdb73ec43ecca151fc209b9cf06038942605bb8a844bb144a2b4fa;
k41 SCEN c49c0eb1... + the hypothetical WIN row appended; NOT a SCEN
candidate while the owner decision is pending): owner union of the
k42 key = **[523, 527, 2632, 5343]**; cost frames 523 98 -> 97,
527 113 -> 112, 2632 104 -> 103, **5343 46 -> 45**; direct frames
523 45 -> 44 (direct-complete), 527 62 -> 61 (direct-complete),
2632 57 -> 56 (direct-complete), **5343 26 -> 25 of direct_size 32
(direct-NON-complete: 7 further non-immediate children would remain
- disclosed; a WIN-stop on 5343 would still leave the class UNKNOWN
pending the owner's WIN-row semantics)**.  Experiment-fact
bookkeeping only; no adoption.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k40 LOSS rows adopted
byte-identically, the k41 LOSS row adopted into a merged head
byte-identical to the k41 SCEN candidate c49c0eb1..., and the
worklist head at the k42 selection equal to s5 28037.  If any
adoption Part produces a different merged head, or the k33/k42
formal WIN treatments change the chain, this scratch is VOID as a
pre-registration and the formal k42 reescalation must re-derive
everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 523, 527, 2632 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The k42 WIN row's formal treatment (WIN-stop, k33 precedent) is
  the chain owner's decision; do NOT fold it into a SCEN candidate
  before that decision.  While pending, the next premeasure lane
  waits; if the owner instead continues the LOSS chain (no WIN
  adoption), the next premeasure is k42 SCEN = k41 SCEN c49c0eb1...
  (6,949 rows) + the k42 row `s5verdict,1315631633331650560,0,5,<result>,<nodes>`
  exactly as ruled by the owner.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).

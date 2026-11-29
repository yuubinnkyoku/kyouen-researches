# n11 k10 415098 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: commit 9fce1701 (research/log/2026-11-29-n11-k10-415098-15m-adoption-declaration.md),
HEAD pin 49950cd1.  Single-owner publish-then-execute; every pre-registered
sha matched the fresh post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k10 415098 15M LOSS row - the SECOND worklist-head LOSS-row adoption of the
k01-k10 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `f532e6ed...` merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache
  (6,917 rows WIN 234 / LOSS 6,683, published in the k09 adoption kit
  97390d06, fetched from main and sha-verified on this host).
- increment `0632675a...`: comment block + 1 row
  `s5verdict,1152921504606880801,0,5,2,3787250`.
- NEW head of record `4dced109...`
  merged-exact-s5-chain-plus-k10-415098-15m-20261129.cache: 6,918 rows
  WIN 234 / LOSS 6,684, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 49950cd1),
  enforced by the maker gate (G6 expected-merged-sha, inherited from
  the k09 adoption).

## Sources of record (all re-verified live against published bytes)

- k10 15M reescalation kit 759a839e (declaration d2dabdeb, completion
  680f59db): single kit carrying BOTH the jsreplay replica pair (fresh
  cold, node-identical LOSS(2) nodes 3,787,250 @25.2%) and the C++
  scrutiny gate raws; maker gates G2b (batch-summary cross-check) and
  G2c (scratch-disclosed pair byte-identity, sha 9ddb7f44, both
  disclosed raws byte-identical to the fresh p2 raw).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  85,15000000,2,3787250, raws byte-identical 255af8f9.
  TWO-implementation node-exact LOSS agreement (jsreplay + C++ gate);
  NO third implementation exists for k10 (k09 adoption precedent,
  2 pillars, disclosed).

## Verification

- Maker make_adoption_k10_415098.py (adapted from the published k09
  adoption maker 97390d06; single-kit layout, LOSS-row handling,
  gate-raws-in-kit paths, G6 expected-merged-sha-vs-premeasure gate)
  run fresh post-declaration: MAKER-PASS; scratch runs x3
  pre-declaration plus battery clean-control runs, kitout
  byte-identical across runs.
- G0 pin checks (merger 90711961, policy 78655e94, quarantine 81d23160,
  gate trio 9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k10 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 merger x3 byte-identical with shape
  check 6,918/234/6,684 AND expected-sha equality vs the premeasure
  SCEN cache.
- Battery battery_k10.py: 9 cases (N1/N2/N3 manifest tamper no-repin,
  T1 replica-pair, T2 scratch-disclosed G2c, T3 live-gate, T4
  quarantine, T5 freshness with coherent BASE + batch-summary repin)
  ALL fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure 49950cd1, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 32 -> 31 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415098 is [12264, 12273,
12274, 24674] (only 12264 inside the current 796-row closure ladder);
worklist 64,237 -> 64,236 (new head s5 415099, key
1152921504606856225:0, legal 91); update8 resolved 303 -> 304 inside
baseline (index 119, between 415097 and 423887); joint greedy
43,174 -> 43,173; exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.

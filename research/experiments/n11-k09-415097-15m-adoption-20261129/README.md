# n11 k09 415097 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: commit f7faf04d (research/log/2026-11-29-n11-k09-415097-15m-adoption-declaration.md),
HEAD pin a522abe5.  Single-owner publish-then-execute; every pre-registered
sha matched the fresh post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k09 415097 15M LOSS row - the FIRST worklist-head LOSS-row adoption of the
k01-k09 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `420644be...` merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache
  (6,916 rows WIN 234 / LOSS 6,682, published in the k08 adoption kit
  33d7f16d, fetched from main and sha-verified on this host).
- increment `5f34be86...`: comment block + 1 row
  `s5verdict,1152921504606864417,0,5,2,2373383`.
- NEW head of record `f532e6ed...`
  merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache: 6,917 rows
  WIN 234 / LOSS 6,683, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit a522abe5),
  enforced by a NEW maker gate (G6 expected-merged-sha) this Part.

## Sources of record (all re-verified live against published bytes)

- k09 15M reescalation kit 86d329b2 (declaration ab038dd2, completion
  48407641): single kit carrying BOTH the jsreplay replica pair (fresh
  cold, node-identical LOSS(2) nodes 2,373,383 @15.8%) and the C++
  scrutiny gate raws; maker gates G2b (batch-summary cross-check) and
  G2c (scratch-disclosed pair byte-identity, sha 6deed7ba, both
  disclosed raws byte-identical to the fresh p2 raw).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  87,15000000,2,2373383, raws byte-identical 11ce1897.
  TWO-implementation node-exact LOSS agreement (jsreplay + C++ gate);
  NO third implementation exists for k09 (k06 adoption precedent,
  2 pillars, disclosed).

## Verification

- Maker make_adoption_k09_415097.py (adapted from the published k08
  adoption maker 4e43144c; single-kit layout, LOSS-row handling,
  gate-raws-in-kit paths, G6 expected-merged-sha-vs-premeasure gate
  added) run fresh post-declaration: MAKER-PASS; scratch runs x2
  pre-declaration plus battery clean-control runs, kitout
  byte-identical across runs.
- G0 pin checks (merger 90711961, policy 78655e94, quarantine 81d23160,
  gate trio 9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k09 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 merger x3 byte-identical with shape
  check 6,917/234/6,683 AND expected-sha equality vs the premeasure
  SCEN cache.
- Battery battery_k09.py: 9 cases (N1/N2/N3 manifest tamper no-repin,
  T1 replica-pair, T2 scratch-disclosed G2c, T3 live-gate, T4
  quarantine, T5 freshness with coherent BASE + batch-summary repin)
  ALL fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure a522abe5, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 33 -> 32 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415097 is [12264, 12271,
12272, 32179] (only 12264 inside the current 796-row closure ladder);
worklist 64,238 -> 64,237 (new head s5 415098, key
1152921504606880801:0, legal 85); update8 resolved 302 -> 303 inside
baseline; joint greedy 43,175 -> 43,174; exactly 1 per-root reroute.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.

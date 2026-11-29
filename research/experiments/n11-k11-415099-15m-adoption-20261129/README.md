# n11 k11 415099 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: commit f35ac8dd (research/log/2026-11-29-n11-k11-415099-15m-adoption-declaration.md),
HEAD pin 682ab904.  Single-owner publish-then-execute; every pre-registered
sha matched the fresh post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k11 415099 15M LOSS row - the THIRD worklist-head LOSS-row adoption of the
k01-k11 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `4dced109...` merged-exact-s5-chain-plus-k10-415098-15m-20261129.cache
  (6,918 rows WIN 234 / LOSS 6,684, published in the k10 adoption kit
  57b1a7fa, fetched from main and sha-verified on this host).
- increment `1b6cb087...`: comment block + 1 row
  `s5verdict,1152921504606856225,0,5,2,3288564`.
- NEW head of record `dd36b1df...`
  merged-exact-s5-chain-plus-k11-415099-15m-20261129.cache: 6,919 rows
  WIN 234 / LOSS 6,685, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 682ab904),
  enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT vs the k10 adoption kit: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes twice on this host BEFORE the declaration:
(a) k09 head `f532e6ed` + k10 increment -> the published k10 merged
cache `4dced109` (byte-exact), and (b) k10 head `4dced109` + k11
increment -> the published premeasure SCEN scratch cache `dd36b1df`
(byte-exact, commit 682ab904).  The maker emits hand-merge audit
JSONs (schema n11-hand-merge-audit-runN-v1, output/merged/) carrying
the calibration lineage.  Superseded if a later lane republishes the
pinned merger.

## Sources of record (all re-verified live against published bytes)

- k11 15M reescalation kit 49621ffa (declaration e0b4c728, completion
  0e6f2203): fresh C++ scrutiny-gate cold pair node-identical
  LOSS(2) nodes 3,288,564 @21.9%; the kit's raws-at15m pair is
  byte-identical to the gate fresh pair (`af90905e`, single df-pn
  implementation, disclosed); batch-summary cross-check (G2b);
  scratch-disclosed pair byte-identity (G2c).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 3,811,931 / expansions
  2,131,491 / ttOverwrites 211,267 / quads 95,670, pair identical
  on all node-level fields, legalDerived 91 == legalIn (G2d).
  The jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k11
  (amendment in kit 49621ffa).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  91,15000000,2,3288564, raws byte-identical `af90905e`
  (gate sources pinned at commit 154f3b7a, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  451ab641 bookkeeping).

## Verification

- Maker make_adoption_k11_415099.py (adapted from the published k10
  adoption maker 57b1a7fa; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) run fresh
  post-declaration x2: MAKER-PASS every time, kitout byte-identical;
  scratch runs x3 pre-declaration, disclosed.
- G0 pin checks (policy 78655e94, quarantine 81d23160, gate trio
  9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k11 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 hand-merge x3 byte-identical with
  shape check 6,919/234/6,685 AND expected-sha equality vs the
  premeasure SCEN cache.
- Battery battery_k11.py: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent BASE +
  batch-summary repin, T6 third-impl corroboration G2d) ALL
  fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log, fresh
  post-declaration).

## Census-side expectations (inherited from premeasure 682ab904, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 31 -> 30 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415099 is [12264, 12273,
12274, 24674] (only 12264 inside the current 796-row closure ladder);
worklist 64,236 -> 64,235 (new head s5 415100, key
1152921504606852129:0, legal 78; second s5 415101, key
1152921504611042337:0, legal 87); update8 resolved 304 -> 305 at
index 120 (between 415098 and 423887) inside baseline; joint greedy
43,173 -> 43,172; exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.

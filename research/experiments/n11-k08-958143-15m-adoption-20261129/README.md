# n11 k08 958143 15M canonical adoption kit (2026-11-29)

Declaration: commit 1477f7f4 (research/log/2026-11-29-n11-k08-958143-15m-adoption-declaration.md),
HEAD pin 86b044a0.  Single-owner publish-then-execute; every pre-registered
sha matched the fresh post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k08 958143 15M WIN row:

- BASE `5a4234a1...` merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache
  (6,915 rows WIN 233 / LOSS 6,682, published in the k07 adoption kit
  4a56c4ea, fetched from main and sha-verified on this host).
- increment `6a96271b...`: comment block + 1 row
  `s5verdict,1152921504607899648,73014444032,5,1,2236690`.
- NEW head of record `420644be...`
  merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache: 6,916 rows
  WIN 234 / LOSS 6,682, the pre-registered merged shape.

## Sources of record (all re-verified live against published bytes)

- k08 15M reescalation kit 54f12612 (declaration ce9f0b97): fresh cold
  replica pair node-identical WIN(1) nodes 2,236,690 @14.9%; NEW maker
  gates G2b (batch-summary cross-check) and G2c (scratch-disclosed pair
  byte-identity, sha 14cd763e).
- k08 cppgate evidence kit d7923a04 (declaration 8749d5dc): G1 live gate
  re-run GATE-PASS 76,15000000,1,2236690, raws byte-identical 40cb2665.
  TWO-implementation node-exact WIN agreement (jsreplay + C++ gate);
  NO third implementation exists for k08 (k06 adoption precedent,
  2 pillars, disclosed).

## Verification

- Maker make_adoption_k08_958143.py (adapted from the published k07 maker
  d183cd70; TI kit handling removed, G2b/G2c added) run x2 fresh
  post-declaration: MAKER-PASS, kitout byte-identical across runs.
- G0 pin checks (merger 90711961, policy 78655e94, quarantine 81d23160,
  gate trio, BASE sha) fail-closed.
- G1 live gate re-run on a scratch kit copy: GATE-PASS.
- G3 freshness (k08 absent from BASE), G4 quarantine + canonical safety,
  G5 increment build, G6 merger x3 byte-identical with shape check
  6,916/234/6,682.
- Battery battery_k08.py: 8 cases (N1/N2/N3 manifest tamper no-repin,
  T1 replica-pair, T2 scratch-disclosed G2c, T3 live-gate, T4 quarantine,
  T5 freshness with coherent BASE + batch-summary repin) ALL fail-closed,
  plus clean control re-PASS with kitout byte-identical
  (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure 3a72c647, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO status flips (owner union [34269, 34912] both pre-excluded);
k08 is the LAST cost-unknown of serving class 34269: unknown_now 1 -> 0
-> the FIRST serving-class closure ladder EXIT, triggering the 25th
fresh closure-ladder-top selection; 34912 unknown_now 55 -> 54 (k06-
precedent rank-region churn watch); update8 resolved 301 -> 302.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (34269, 34912 included): UNKNOWN.  Nodes
and wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.

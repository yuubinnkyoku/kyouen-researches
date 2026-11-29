# n11 k08 958143 15M WIN-stop reescalation 2026-11-29

Kit of the k08 958143 15M WIN-stop reescalation declared
single-owner publish-then-execute (declaration commit `ce9f0b97`,
kit DECLARATION
research/experiments/n11-k08-958143-15m-reescalation-20261129/DECLARATION.md,
HEAD pin `3a72c647`), escalating the parked row k08 (s5 index
958143, key `1152921504607899648:73014444032`, legal 76, owner
union [34269, 34912]) at the 15M exact-replay budget on head
basis `5a4234a1...` (6,915/233/6,682, the k07 958080 15M head of
record).

## Result (all MEASURED, fail-closed)

- **k08 resolves WIN(1) at nodes 2,236,690 = 14.9% of the 15M
  budget; WIN-stop fired.**  Fresh post-publication jsreplay
  replica pair (runner sha `84585617`, fresh cold solver per
  pass, --only=5 --memo=22, fq 95,670): p1 = p2 = WIN(1) nodes
  2,236,690 (wall_s 11 / 10), node-identical; fresh p2
  byte-identical to the disclosed scratch pair (`14cd763e`),
  fresh p1 differs only in wall_s.
- **C++ scrutiny gate cross-check: 2-implementation node-exact
  WIN agreement.**  The pinned gate binary (same reproduced
  configuration) ran BOTH a pre-declaration scratch pair and a
  fresh post-publication pair: p1 = p2 = WIN(1) nodes 2,236,690
  (wall_s 4/4) on all 4 passes, raws byte-identical
  (`40cb2665`).
- Stage-1 2M record stands from the published twentieth
  escalation kit `44290797` (k08 UNKNOWN(0), nodes 2,000,000,
  pair node-identical); not repeated here.
- Input row byte-identical to the published k07 reescalation kit
  input (`9413c81e`).

## Adoption-side premeasure (published separately, log `3a72c647`)

Measured at head `5a4234a1`: both owners [34269, 34912]
pre-excluded -> naive ZERO status flips on WIN adoption; k08 IS
the LAST cost-unknown child of the serving class 34269; adopting
k08 moves 34269 unknown_now 1 -> 0 -> closure ladder EXIT of the
rank-1 serving class (the FIRST serving-class exit), triggering
the 25th fresh closure-ladder-top selection; 34912 unknown_now
55 -> 54 via its OWN row; update8 resolved 301 -> 302 (958143
sits INSIDE the frozen baseline requirement).  Statuses MUST be
re-measured fresh at the then-current head before any k08
adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (34269, 34912 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.

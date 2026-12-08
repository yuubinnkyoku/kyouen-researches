# 2026-12-08 n11 r3005 indef-100m battery RESULT (LOSS(2) @100M, two-impl)

Follow-up to research/log/2026-12-08-n11-r3005-indef100m-battery-staging.md
(pre-registration, commit 58cb5a62f7, pushed BEFORE launch). The pinned
100M battery for r3005 (class-34197 segment, the segment's first
gate-indef-30m row; key 10376293542535364609:67108864, legal=99)
completed at 16:13:18Z:

- Gate (primary impl): 4/4 fresh-cold passes @100M node-exact on
  replay fields 4-8: 99,0,100000000,2,41580593 -> result=2 within
  100M. The 30M gate-indef is resolved.
- Third impl: A/B pair node-identical on fields 1-8,10- (wallS
  excluded): result=2, nodes=49,313,183 @100M
  (r3005.third.done: 2 49313183 100000000 pair-identical).
- k18 calibration passed first (gate 2/2 node-exact + third prefix).
- r3005 = LOSS(2) at cap 100M by two independent implementations.

Full kit (16 evidence files, MANIFEST-sha256 pinned):
research/experiments/n11-r3005-indef100m-battery-20261208/

Verdicts NOT consumed; the row remains adoption-pending scratch for
the 34197 chain owner. Standard 11x11 empty board UNKNOWN.

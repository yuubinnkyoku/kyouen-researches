# n11-18683 laneside third-party xcheck (0530z, 2026-12-12)

Third-party (fresh long-term-lane session, ~04:45Z start; same session
as the 18683 prereg third-party rerun and the post-drain census
third-party rerun) MID-FLIGHT lane-side verification of the
class-18683 lane's backward dup obligations, in the 11779
laneside-xcheck pattern. The lane (owner session 0450z, launched
04:46Z) was NOT touched: this kit only reads the lane output dir
read-only and checks landed obligation rows against the pre-registered
pins (`research/experiments/n11-18683-prereg-obligations-0450z-20261212`,
commit 86cccf90).

## Result at snapshot time (~05:27Z): OB1 + OB2 discharged node-exactly lane-side

- **OB1 r6675** (== r1964, class 16686; the NEW value registration of
  the prereg kit): lane gate done `2 4808485 15000000` == pin; gate
  battery pp1-pp4 4/4 node-exact (result 2, nodes 4,808,485, budget
  15M), key 1153203529339375616:32, legal 94 == worklist; third A/B
  pair-identical nodes 5,578,960 == third.done == pin
  `2 5578960 15000000 pair-identical`. Landed 05:11:45Z (gate) /
  05:12:20Z (third).
- **OB2 r6677** (== r860, class 16901; the WIN pin, ledger-covered
  verdict-inherited WIN, re-measured fresh): lane gate done
  `1 5041501 15000000` == pin (result 1 = WIN reproduced); gate
  battery 4/4 node-exact, key 1152922054362664960:288, legal 88;
  third A/B pair-identical nodes 5,829,819 == third.done == pin
  `1 5829819 15000000 pair-identical`.
- **OB3 r6706** (== r888, class 19749): NOT landed at snapshot time
  (41st row; lane was at r6681) — PENDING, no claim made. The owner
  session's assembly check and/or a later session covers it.
- Zero WIN/LOSS or node conflicts on every landed obligation row.

Both groups (r1964/r6675, r860/r6677) now have BOTH sides verified by
independent sessions: partner side by the 0450z prereg kit (25 OK) and
this session's byte-exact rerun (21 OK + mount checks), lane side by
this kit (6 OK). Group closure/adoption remains the chain owner's
call; no verdict is consumed here.

## Self-containedness

`input/` carries the 16 lane-side primary raw files for r6675/r6677
(4x pp .out, .done, third.A, third.B, third.done each, copied
read-only from the lane output dir after their .done markers landed)
plus the prereg obligations CSV. The verifier accepts
`LANE_OUTPUT_DIR` and reproduces byte-identically against the copied
input (== the live-mount run): a third party can rerun without any
knowledge mount.

```
LANE_OUTPUT_DIR=<kit>/input python3 scripts/verify_18683_laneside.py
```

Deterministic: run1 == run2 byte-identical, both exit 0
(output/determinism.txt).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances; the OB2 result-1
reproduction is a node-exactness fact, not a verdict adoption.
check.py/build.py not run (no repo checkout; n11-lane convention).

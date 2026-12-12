# n11 18683 laneside xcheck addendum: OB3 discharge (0640z, 2026-12-12)

Third-party (repo-side long-term-lane session, ~05:54Z start; same
session as the 19299 groundwork r6701 value-pin addendum 802a0c15)
lane-side node-exact discharge of **OB3 r6706==r888 (class 19749)**,
the last of the three backward dup obligations of the class-18683
lane, extending the 0530z laneside xcheck kit (8cab704b) which left
OB3 PENDING ("The owner session's assembly check and/or a later
session covers it"). The lane (owner lineage 0450z claim 86cccf90 ->
0510z relaunch addendum 9ea474ef) landed r6706 at 06:30:10Z (gate) /
06:30:42Z (third) on 2026-12-12; this kit reads the lane output dir
READ-ONLY and was assembled immediately after the landing.

## Result: OB3 discharged node-exactly; all three backward obligations now lane-side verified

- **OB3 r6706** (== r888, class 19749; ledger-covered
  verdict-inherited LOSS, re-measured fresh): lane gate done
  `2 4569398 15000000` == prereg pin; gate battery pp1-pp4 4/4
  node-exact (result 2, nodes 4,569,398, budget 15M), key
  1152922123082141696:32, legal 90 == worklist; third A/B
  pair-identical nodes 5,261,541 == third.done == pin
  `2 5261541 15000000 pair-identical`.
- With OB1 (r6675, 05:11:45Z) and OB2 (r6677, 05:20:41Z) already
  discharged by the 0530z kit, **FINAL18683LANESIDE_OK=9 BAD=0
  PENDING=0**: every backward obligation of the 18683 prereg
  (86cccf90) is now verified node-exactly on BOTH sides (partner
  side: 0450z prereg kit + 0500z byte-exact rerun 1d2dd181; lane
  side: 8cab704b + this addendum). Zero WIN/LOSS or node conflicts.
- The r888/r6706 group's partner side was pinned from the 153rd
  class-19749 lane primary raws (prereg kit input; re-verified by the
  20417/20423 groundwork xcheck a08bfa8d as re-verification pin
  r888-side). Group closure/adoption remains the chain owner's call;
  no verdict is consumed here. The OB3 result-2 reproduction is a
  node-exactness fact, not a verdict adoption.

## Self-containedness

`input/` carries the 24 lane-side primary raw files for r6675 / r6677
/ r6706 (4x pp .out, .done, third.A, third.B, third.done each; the
r6675/r6677 files are byte-identical to the 0530z kit's input, sha256
pinned in its MANIFEST) plus the prereg obligations CSV (sha256
871fce07...). The verifier is a byte-exact copy of the published
`verify_18683_laneside.py` (sha256 dccc7a80... == the 0530z kit
MANIFEST pin). Self-contained mode reproduces the live-mount run
byte-identically:

```
LANE_OUTPUT_DIR=<kit>/input python3 scripts/verify_18683_laneside.py
```

Deterministic: run1 == run2 byte-identical, both exit 0
(output/determinism.txt).

## Snapshot disclosure

Assembled ~06:33-06:3xZ with the lane at r6707 (gate done 06:32:28Z).
The lane was NOT touched read-write. The three obligation rows are
complete and immutable (.done markers landed); later lane progress
does not affect this kit's inputs. FW3 (r6717) / FW4 (r6723) forward
pairings were still unmeasured at snapshot time; the separate
r6701 value-pin addendum (802a0c15) covers FW1.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention).

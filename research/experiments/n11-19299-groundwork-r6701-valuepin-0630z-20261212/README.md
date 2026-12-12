# n11 19299 groundwork r6701 value-pin addendum (0630z, 2026-12-12)

Third-party (fresh repo-side long-term-lane session, ~05:54Z start)
value-pin registration for the LAST unpinned backward obligation of
the future class-19299 prereg: **r6810==r6701 (class 18683)**. The
in-flight class-18683 lane (owner lineage 0450z claim -> 0510z
relaunch, driver alive throughout this snapshot) measured r6701 at
06:19:37Z (gate) / 06:20:08Z (third) on 2026-12-12; this kit reads the
lane output dir READ-ONLY, verifies the full battery from primary
raws, and registers the node-exact pin that r6810 must reproduce when
the staged-unstarted 19299 lane eventually runs.

Extends: the 19299 prereg groundwork kit (23e88c8f, 0530z session)
and its third-party xcheck (64196887/e8a67be3, 0545z session), which
left r6810==r6701 as the only PENDING backward row ("NOT claimed
here"). With this pin, all FOUR backward obligations of the 19299
prereg have value pins from primary raws (r6791==r1973, r6793==r862,
r6810==r6701, r6822==r894). The 19299 launching session can register
its obligations kit by citing this pin (or re-derive it; the input
raws are transported here).

## Registered pin (FW1 of the 18683 prereg kit 86cccf90)

- **r6701** (class 18683, key 1152922054379442176:32, legal 100):
  gate `2 4223674 15000000` (result 2, 4/4 node-exact battery),
  third `2 4901213 15000000 pair-identical` (A/B node-identical,
  == third.done). Lane log: START 06:19:06Z, gate 06:19:37Z, third
  06:20:08Z.
- **Obligation created**: r6810 (class 19299, same key, legal 100,
  staged lane _n11-181st-class19299-lane NOT STARTED) must reproduce
  `2 4223674 15000000` gate and `2 4901213 15000000
  pair-identical` third node-exactly. No prior measurement of this
  key exists on the 19299 side, so there is no WIN/LOSS conflict to
  check at registration time; the conflict check fires when the 19299
  lane measures r6810.
- Result 2 is an adoption-pending scratch measurement, NOT a verdict.

## What was verified

1. **Battery from primary raws** (`scripts/verify_18683_forward_battery.py`,
   independently authored, stdlib only): gate .done == battery value;
   pp1-pp4 all node-exact (result+nodes+budget), key-exact
   (1152922054379442176:32), legal == worklist legal 100; third A/B
   pair-identical, key-exact, result == gate result, legalA == legalB;
   third.done == "2 4901213 15000000 pair-identical" == third.A nodes.
   **OK=2 BAD=0 (FW1), exit 0, run1 == run2 byte-identical**
   (self-contained mode, `LANE_OUTPUT_DIR=<kit>/input`).
   FW3 (r6717) and FW4 (r6723) were still PENDING at snapshot time
   (lane was at r6702); no claim is made for them here.
2. **Groundwork analysis rerun** (`scripts/analyze_19299_dups.py`,
   byte-exact repo copy, sha256 e282fa1e... == the 0545z kit MANIFEST
   pin): rerun twice AFTER r6701 landed -- both runs exit 0,
   FINAL19299GROUNDWORK_OK=5 BAD=0, byte-identical, and the
   previously-PENDING line now reads
   `r6810==r6701 (class 18683): PIN gate [2 4223674 15000000] third
   [2 4901213 15000000 pair-identical]`. This differs from the
   published 0545z snapshot output exactly in that row (the 0545z
   kit's analyze-determinism.txt documents this timing dependency:
   its published output was pinned while r6701 was unmeasured).

## Self-containedness

`input/` carries the 8 primary raw files for r6701 (4x pp .out,
.done, third.A, third.B, third.done, copied read-only from the lane
output dir after the .done markers landed). The battery verifier
reproduces byte-identically with `LANE_OUTPUT_DIR=<kit>/input`; the
live-mount run agrees on every line. The analyze script is
mount-based by design (pinned worklist + live lane outputs).

```
LANE_OUTPUT_DIR=<kit>/input python3 scripts/verify_18683_forward_battery.py
python3 scripts/analyze_19299_dups.py
```

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; r6701's result=2 is
an adoption-pending scratch measurement; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances. The
18683 lane was NOT touched read-write; the staged 19299 lane remains
NOT STARTED (output/ 0 files). check.py/build.py not run (no repo
checkout; n11-lane convention).

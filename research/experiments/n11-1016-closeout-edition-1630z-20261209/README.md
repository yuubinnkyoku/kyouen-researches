# n11 1016-lane closeout-edition verifier scripts (script-first, BEFORE LANE1016_DONE)

This kit publishes the two closeout verifiers for the 1016 lane
(`_n11-172nd-class1016-lane`, rows r2166..r2220, 55 rows), authored from
repo data only (the authoring session is a scheduled task with NO mount
access; same authoring situation as the mid-lane edition's kit
40de04d3):

1. **`verify_closeout_1016_v2.sh`** -- the CLOSEOUT EDITION (v2) of the
   pinned second-implementation structural cross-check. Identical logic
   to the published mid-lane edition `verify_closeout_1016.sh`
   (40de04d3, git blob a91f22b1..., mid-lane run on the real raws
   CLOSEOUT1016_OK=144 BAD=3, x2 byte-identical) except for the two fixes
   pinned by the addendum 91f89cea
   (`n11-1016-dup-predictions-addendum-1605z-20261209.md`, sha256
   0f95aadb46130f24d5240cebd8c866d396fe4bd525220075ca43e8cfc920ab02),
   plus a new closeout-completeness block:
   - **FINDING 1 fix (S3)**: the forward-dup expectation is the MERGED
     13-pair map -- the base 12-pair comment map from the pinned
     predictions file (315ff084..., unmodified-operative) + the
     addendum's 13th pair `r2198=r32524(1088)`, which this script
     hardcodes (script-first: the script's own git blob is the
     preregistration). A new `S3.triple-key-r2198-partners` check pins
     that r2198's key is shared by exactly the two forward partners
     r32524(1088) and r44971(1054).
   - **FINDING 2 fix (P7)**: the fleet-identity check against the 5746
     lane's `k18cal.third.txt` compares WALL-EXCLUDED content
     (`cut -d, -f1-8,10-`; field 9 is the nondeterministic wall, 23.71 vs
     36.52 at the mid-lane run), matching the T7 pair-identity
     convention. The P7 exact pin (cut -f1-8) is unchanged.
   - **P11 (new)**: best-effort sha pin of the addendum file at
     `research/experiments/n11-1016-dup-predictions-addendum-1605z-20261209.md`
     in the repo checkout (STATE, not FAIL, if the checkout lags main;
     S3 does not depend on the checkout).
   - **S4 (new)**: closeout completeness, operative once the lane log
     shows `LANE1016_DONE` (best-effort log discovery at
     `$OUT/lane1016.log` / `$LANE/lane1016.log`; STATE mid-lane): 0
     pending rows, 0 inflight rows, gate-done == 55, third-done == 55.
     GATE-OPEN / TWO-IMPL-OPEN rows are legitimate DONE states (14170
     precedent: 8 open rows closed by external batteries) and remain
     STATE lines, not FAILs.
   - The r2175 node-range note is printed into the run log (recorded, not
     a FAIL): the actual third LOSS(2) @2,936,119 @15M pair-identical
     (ratio 1.139) missed the pin's node-range clause (~3.0-3.1M, family
     ratio 1.18-1.21); the predictions file pins verdict + pair-identity
     only (reclaim claim b22b3613 recorded the same observation).

2. **`preverify_1016.py`** -- the closeout PREVERIFY (first
   implementation), adapted from `preverify_5746.py` (5746 closeout
   preverify, 191 OK / 0 BAD, commit 575aa542; itself adapted from
   preverify_14171.py). Read-only, snapshot-bounded, writes only its own
   snapshot.txt + hashes-manifest.txt. Checks S1-S9; differences vs the
   5746 adaptation, all forced by the lane's data:
   - S2: queue.txt structural check only (rows == class-1016 rows); the
     queue sha is NOT preregistered because this authoring session could
     not read the mount -- the sha IS recorded in the run's
     hashes-manifest for the closeout kit (disclosed deviation from the
     5746 precedent, which pinned 13350b9e...).
   - S2: DONE-completeness (0 pending / 0 inflight once LANE1016_DONE).
   - S8: 13 forward pairs, key-equality + partner-class checks; NO
     verdict expectations (all partners unmeasured; verdict-only
     obligations recorded per the standing convention); pinned primaries
     r2173 (gate+third byte-exact) and r2175 (gate byte-exact, third
     verdict LOSS(2)); the r2175 node-range clause miss recorded as a
     note, not a FAIL.
   - S9 (new): k18cal gate.ok + exact pin + wall-excluded fleet identity
     vs the 5746 lane (second implementation of the FINDING 2 fix).

## Authoring-time validation (synthetic fixtures; the mount was unreachable)

`scripts/build_fixtures.sh` + `scripts/run_all.sh` build three fixtures
and run sed-re-pinned TEST COPIES of both published scripts (test copies
differ ONLY by ROOT, the four engine/input pin constants, and P9/P10
worklist sizes 99/86 -- the predictions pin, the addendum pin and all
S/T-block logic are byte-identical to the published scripts; the
mid-lane edition regression copy additionally required the same five
substitutions):

- **fixtureE** (DONE-state replica; 55/55 CLOSED, r2166..r2175 with the
  REAL node counts from the 1445Z snapshot + reclaim claim b22b3613,
  r2176..r2220 deterministic synthetic; k18cal walls 23.71 vs 36.52;
  13-pair worklist; LANE1016_DONE log):
  v2 `CLOSEOUT1016V2_OK=523 BAD=0`, preverify `PREVERIFY_OK=197 BAD=0`,
  each x2 byte-identical.
- **fixtureG** (branch coverage; r2219 TWO-IMPL-OPEN: gate decisive @30M
  with a 15M escalation + third A-side runlimit at 15M/30M; r2220
  GATE-OPEN: gate full-INDET @30M with 4/4 runlimit at 15M/30M + third
  A-side runlimit): v2 `OK=529 BAD=0`, preverify `OK=195 BAD=0`, x2
  byte-identical. All escalation/indef conventions (gate replay
  nodes==budget, third nodes==cap+1, markers) exercised.
- **fixtureH** (4 planted corruptions): (1) r32524 worklist line deleted
  -> v2 P3/P9/S3.forward-pairs/S3.triple-key/S3.map-exact + preverify
  S2-sha/S8 all FAIL; (2) k18cal field-7 nodes +1 -> v2 P7-exact +
  P7-fleet + preverify S9 both FAIL; (3) r2210 third.done verdict
  flipped 1 vs its raws/gate 2 -> v2 T8.2210 + preverify S4/S5 CONFLICT
  all FAIL; (4) r2220 artifacts deleted while the log claims DONE -> v2
  S4 (pending/gate-done/third-done) + preverify S2 DONE-completeness all
  FAIL. Totals: v2 BAD=11, preverify BAD=7, x2 byte-identical, every
  planted corruption caught by both implementations.
- **v1 regression proof**: the published mid-lane edition (transcribed
  byte-exact, git blob SHA-1 a91f22b118dc538e8008054a816c7365b5c904f1
  verified before any run) on fixtureE reproduces EXACTLY the 3 known
  mid-lane BADs -- `P7.k18cal-third-fleet-identical-5746` (whole-file
  wall diff), `S3.forward-pairs` 12!=13, `S3.map-exact-vs-pin` -- and
  nothing else (OK=513 BAD=3, x2 byte-identical). This is the A/B
  evidence that v2's two fixes address precisely the addendum's
  findings and change nothing else.
- **Determinism**: a full fixture REBUILD + rerun reproduced all 14 run
  outputs byte-identically; the preverify's snapshot.txt and
  hashes-manifest.txt are identical across runs.

## Run instructions for a mount-capable session at LANE1016_DONE

Per the reclaim claim b22b3613's launch plan (14165/5746 precedent):
transcribe both scripts from main with git blob SHA-1 verification
BEFORE any run (the standing transcription lesson), then:

1. `preverify_1016.py` x2 (byte-identical, PREVERIFY_BAD=0 required;
   artifacts snapshot.txt + hashes-manifest.txt).
2. `verify_closeout_1016_v2.sh` x2 (byte-identical,
   CLOSEOUT1016V2_BAD=0 required).
3. The lane's own assembler `assemble_lane1016.py` (BAD=0 required).
4. Publish the closeout kit + final edition; the mid-lane edition's
   3 BADs are superseded by the addendum (91f89cea) and this kit.

If the lane is NOT done (the 15:51:47Z driver generation belongs to a
sandbox that has since ended; its status is unverifiable from the
authoring session), reclaim/relaunch per the standing protocol first;
both scripts are mid-lane-safe (pending rows print STATE).

## Limitations (disclosed)

- The authoring session had NO mount access: neither script has yet run
  against the real 1016 lane raws. The synthetic fixtures are the only
  execution evidence at publication time.
- The real lane's queue.txt sha, lane log filename, and driver DONE
  marker are assumed from the 5746/14170 family conventions
  (`lane1016.log` at the output dir; `LANE1016_DONE` line); both are
  best-effort with STATE degradation if absent.
- P11 degrades to a STATE line if the execution host's repo checkout
  lags main (the 13-pair expectation does not depend on it).
- If the real worklist contains a 14th forward pair (beyond the
  addendum's 13), S3 FAILs by design (investigation signal, same
  behavior that found the 13th).

## Epistemic state

11x11 empty board remains UNKNOWN. Class 1016 UNKNOWN. Verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's; nodes are df-pn ledger bookkeeping. check.py/build.py
not executed in the authoring sandbox (no repo checkout, disclosed per
convention). User's computer unreachable (scheduled task run).

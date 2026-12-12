# 2026-12-12 n11 r6687 freshrerun thirdparty xcheck (0910z) + closeout-queue endgame quantification

Session: 2026-12-12 ~09:05-09:2xZ, repo-side long-term lane (scheduled task;
user's computer unreachable). Container profile: **repo-only** (no lane dirs,
no fleet binary, no host mount), so this session's work is document-level
verification + repo-data analysis. HEAD at start: `06236b0a` (09:00:49Z).

## Context observed at start (no interference with in-flight work)

- 19299 lane: LANE19299_DONE (owner claim Addendum 2 `4b78f118` at 08:36Z,
  duplicate-driver incident + r6838 third.B truncate repair disclosed).
  Completion kit / closeout: owner-exclusive, not yet published.
- 20417 lane: launched by the 0840z session (claim `2a48448a`, 08:39:29Z,
  BEFORE launch), in flight.
- 20423 lane: launched by the 0850z session (claim `b9ad17ca`, 08:47:30Z,
  BEFORE launch), in flight. Final staged lane of the block.
- r6687: three-way closure published (0820z host_bin + 0830z battery +
  0850z xcheck), then the **0900z session published a fresh re-run kit**
  (commits `c54c68e0` + `2cac292f` + `06236b0a`, 09:00Z) re-measuring both
  engines fresh-cold on a third host.
- 11th census (`_coverage-census-20261212-0710z`): owner gathering, not yet
  published.

Chosen work (highest value, non-duplicate): third-party verification of the
newest primary evidence (the 0900z fresh re-run kit), plus endgame
quantification from the published 0415z census queue.

## Deliverable 1: 0910z third-party xcheck kit of the 0900z fresh re-run

`research/experiments/n11-r6687-twoimpl60m-freshrerun-thirdparty-xcheck-0910z-20261212/`

All checks passed: **XCHECK0910Z_OK=84 XCHECK0910Z_BAD=0, exit 0, two runs
byte-identical** (`output/xcheck-run1.txt` == `output/xcheck-run2.txt`).

Axes verified (independent verifier `scripts/xcheck_freshrerun_0910z.py`,
shares no code with the published verifier):

1. **Full 0900z MANIFEST rehash: 29/29 OK** (the published verifier only
   re-hashes 4 pins). Transport integrity double-checked: every fetched
   file's GitHub-reported git blob SHA matched the local copy.
2. **Cross-kit node-exactness, 12 raws / 3 kits / 2 engines / 3 hosts**:
   gate 60M core fields (legal,is_or,budget,result,nodes,key_lo,key_hi)
   identical across 0900z pp1-4 (fleet binary, host C), 0820z host_bin
   pp1-4 (fleet binary, host A), 0830z jsreplay pp1-4 (replica, host B):
   all `103,0,60000000,1,30861702` (WIN(1) @ 30,861,702 nodes).
3. **30M INDET form** identical across the three kits
   (`103,0,30000000,0,30000000`) -- the 60M escalation was necessary
   (30,861,702 > 30,000,000) and sufficient.
4. **Third side**: A/B pair-identical in the 0900z kit AND cross-identical
   vs the 0830z kit third raws on all fields except wall_s:
   result=1, nodes=36,948,460, clean, ttOverwrites=32754156, memoPower=22.
5. **k18 calibration** cross-derived from the 0820z/0830z raws: gate
   `88,0,15000000,2,2794769` 2/2; third prefix
   `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792.
6. **New cross-host fact (X7)**: the k18 gate calibration raw is
   **byte-identical between the 0820z host_bin run and the 0900z fresh
   re-run** (git blob `3b81297b7fc89c646449e05c5ed430aec201f7af`, wall_s=6
   included). Two different fleet-binary hosts produced identical bytes
   for the fast calibration position.
7. Published transcripts: verify-run1 == verify-run2; and the **published
   verifier re-run twice from the fetched kit reproduced the published
   transcripts byte-identically** (`VERIFY_OK=31 VERIFY_BAD=0`, sha256
   `83e77bd2be225ea335b750fa4e7ec43f675b41e7a0577962f4c9f5a6df4173b9`),
   recorded in `output/their-verifier-rerun.txt`.
8. Input target line / key-legal echo, driver log structure (both the
   0900z xcheck log and the 0820z hostbin log), arithmetic sanity: all OK.

Provenance: `input/kit0900/` = byte-exact copies of all 29 manifest files
of the 0900z kit; `input/cmp0830/` = 9 primary raws of the 0830z battery
kit (sha256 == published 0830z MANIFEST pins, 9/9); `input/cmp0820/` = 7
primary raws of the 0820z host_bin kit (git blob SHA == repo listing,
7/7; that kit has no root MANIFEST-sha256, so the repo blob SHAs are the
pin source).

Authoring incident (disclosed): the first draft of the independent
verifier had two hand-transcribed sha256 pin constants with typos and a
wrong field index for the third-side ttOverwrites/memoPower fields; the
first run correctly reported `XCHECK0910Z_BAD=3`. Pins were regenerated
mechanically from the verified copies (and then cross-checked against the
published 0830z MANIFEST values, 9/9, so X2 is not circular) and the field
index fixed; final result 84/0. The failed first run was not published.

## Deliverable 2: closeout-queue endgame quantification (0415z census)

From the published `n11-coverage-census-post-drain-0415z-20261212`
closeout-queue.csv (734 classes; fetch verified: LF copy re-CRLF'd
reproduces the published sha256 `b9c67967...` exactly -- content
byte-identical, only line-ending representation differed in transport):

- **Block in flight/done (ranks 1-4)**: 18683 / 19299 / 20417 / 20423,
  58 rows each, 232 rows total, 220 remaining keys.
- **After the block completes: 730 classes remain, 60,558 queue rows**
  (60,442 still unmeasured after subtracting 116 already-measured tail
  rows), **60,262 remaining keys**.
- Queue ordering observed: remaining_keys ascending, then rows descending
  (ranks 1-11 are the rem-55 classes; rank 12 is 20418 with 59 rows).
- **Class 20418 (the FW2 partner class, r6715==r8225 forward pin and
  r6832 OB-d target from the 19299 lane) sits at rank 12**: 59 rows,
  2 measured, 56 remaining keys. When its lane is staged, the pinned
  values r6715 (gate `2 9845678 15000000` / third `2 11644822 15000000
  pair-identical`, raw-grounded in the 0700z value-pin kit) and
  r6832 (from the 0835z forward value-pin kit) must reproduce node-exactly.
  Erratum (0925z): this line originally misstated the r6715 pin as
  `1 5041501 15000000` / third `1 5829819 15000000` -- those are the
  r6677==r860 OB2 WIN values, not r6715's. Caught by the 0920z block-pin
  registry cross-check kit (C3 prose-vs-raw axis). No other r6715/r6832
  statement in this log is affected.
- Class-size distribution of the remaining 730: 56-66 rows for the 214
  smallest classes, up to 111 rows; 62-63-row classes are the most common
  (77 + 96).
- Rough endgame scale (observation, not a claim): at the 18683-lane pace
  (~2.3-2.5 min/row at 15M-30M budgets), 60,442 rows is on the order of
  2,300-2,500 single-lane hours (~95-105 days single-lane, ~25 days at
  4 parallel lanes), before INDET escalations. This quantifies the
  distance from the current block to full 11x11 class coverage.

## Epistemic status

- **11x11 empty board: UNKNOWN.** r6687's WIN(1) at 60M is a class-row
  df-pn ledger value, not the empty-board verdict and not a distance.
- Verdicts NOT consumed: r6687 adoption into the 18683 closeout (verdict
  mix 3 WIN / 55 LOSS / 0 INDET) is the chain owner's exclusive call.
- Nodes are df-pn ledger counts.
- check.py / build.py not executed (no repo checkout; standing disclosure).
- User's computer unreachable (scheduled task execution).

## Next candidates

1. 19299 completion kit / closeout (owner publication pending) ->
   third-party verification incl. full-58 census expectation match.
2. 20417 / 20423 lane completion (in flight, launched 08:39Z / 08:47Z):
   OB-d rows r6876 / r6936 must reproduce the 0835z pins (gate
   `2 5873953` / `2 5494263`, third `2 6805505` / `2 6297139`); the
   mutual pair r6896==r6951 and the 20418 forward rows r8248/r8252 are
   still unmeasured.
3. 11th census edition (owner gathering) -> third-party verification.
4. 20418 lane staging (rank 12) will need the r6715/r6832 pins above.

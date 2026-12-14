# Third-party xcheck of the r2558 dup-pin side kit (1330z) — XCHECK PASS, 2 DOC-NOTEs

Cross-lane third-party re-verification of
`research/experiments/n11-r2558-duppin-side-1330z-20261214`
(published 13:27:19Z, commit 7840099d, by the parallel 1330z session;
discharges the r2558==r1415 backward dup pin of the staged class-8247
lane, claim c9ca912e published 13:16:53Z before both the disclosed
first run 13:17Z and the published second run START 13:21:54Z). This
xcheck ran in the same fresh 1320z long-term-lane sandbox that produced
the r2464 dup-pin xcheck (Addendum 18, commit 0ab24377): every input was
fetched from main and re-hashed locally before any check; ARMED values
were re-read from the 167th-class5160 lane mount primary raws,
independently of the kit.

## X1 transport (independent implementation)

All 22 files listed in the target kit's `MANIFEST-sha256` were fetched
from main and verified: **22/22 OK, 0 mismatch, 0 missing** (the four
0-byte `.err` files created locally as empty, empty-file sha256 pins
match, Addendum 14 convention). Re-derived inside
`xcheck_r2558duppin.py` (X1).

## X2 published verifier re-run

`verify_r2558_duppin.py` was executed twice against the fetched kit:
**R2558DUPPIN_OK checks=75 BAD=0, exit 0, both runs byte-identical, and
byte-identical to the published `output/verify-run1.txt` /
`verify-run2.txt`** (sha256
57dc0810f60fab8a6432ef64d10559834be0a8b56c50688a625988c7fcb81d50).
Copies pinned here as `output/verify-rerun1.txt` / `verify-rerun2.txt`.

## X3 independent re-implementation (xcheck_r2558duppin.py, 209 checks)

Written from scratch; does NOT reuse `verify_r2558_duppin.py` code.
**XCHECK_R2558DUPPIN_OK checks=209 BAD=0, run twice byte-identical**
(sha256 954212f90b8696409fe5db46a0593ad97d983b671a3b691f51d21edec93ce830).
Re-derives the full discharge from the kit files plus three independent
primary sources (one pinned under `reference/`):

- X1 transport: 44 manifest checks (presence + sha256 per file).
- X2 dup key re-derived from the PINNED probe worklist (167th lane
  mount, sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa):
  lines 1416 (r1415) / 2559 (r2558) both carry s5_index 193608, key
  1153485897669279744:0, legal 86; serving classes 5160 / 8247; the
  kit's worklist excerpt is byte-identical to both pinned lines and
  header.
- X2b 92nd host duplicate-key map (main, commit 27f37f90, published
  2026-12-03): group `1153485897669279744,0,2,1415:5160;2558:8247,0,,`
  — membership agrees with the worklist re-derivation in both
  directions (`reference/dupkey-map-r445end-hit.txt`, verbatim).
- X3 input CSV: exact 11-field bytes AND byte-identical to the lane's
  own `r1415.input.csv` (dup-key witness).
- X4 gate battery: ARMED values re-read from the 167th-class5160 lane
  mount primary raws (`r1415.done`, `r1415.15000000.pp1-4.out`: 4/4
  node-exact WIN(1) @4,318,696 @15M), then the kit's 4 passes checked
  field-by-field: **kit gate == lane gate on fields 4-8 (cross-context
  node-exact), 4/4**.
- X5 third pair: lane `r1415.third.A/B` re-read as ARMED source
  (result=1, nodes=5,010,375, secondary 2,788,918, clean, quads=95670,
  ttOverwrites=938,372, memoPower=22); kit A/B each checked
  field-by-field; **A/B differ ONLY in wallS** (56.52 vs 56.51, diff
  fields == [8]); **kit r2558 third == lane r1415 third modulo row id
  (wallS excluded)**; the kit's witness file is byte-identical to the
  lane primary `r1415.third.A.15000000`.
- X6 markers: `r2558.done` and `r2558.third.done` byte-identical to
  the lane's `r1415.done` / `r1415.third.done` (the dup pin, as
  markers), gate fields file exact.
- X7 measure.log hygiene: START line shape with fleet pin prefixes,
  **published-run START 13:21:54Z strictly after the claim commit
  c9ca912e (13:16:53Z)** (the README-disclosed first run 13:17Z is
  also after the claim), ledger values on gate/third/DONE lines, no
  HARD_ERROR/FINDING/NOT_NODE_EXACT/PAIR_MISMATCH/PIN_FAIL, timestamps
  monotonic, gate span 110s >= sum of pass wall_s 107s, third span
  125s >= A/B wallS sum 113.03s.
- X8 driver disclosure: 15M budgets, third args from the pinned
  worklist row, empty-output HARD ERROR hardening (1215z lesson
  applied), INDET-never comment, BIN/TJS pins, verdicts-not-consumed,
  nice 19, ARMED source = 167th-class5160 lane mount.
- X9 bank provenance: all 10 kit output files byte-identical to the
  knowledge-mount bank dir `_n11-r2558-duppin-side-1330z-20261214-bank`.
- X10 README states the dup pin, keeps 11x11 UNKNOWN, and discloses
  the first-run stale-banner incident with the clean re-run.

## Verdict

**XCHECK PASS.** The r2558==r1415 dup group is FULLY-VERIFIED
(two-implementation, two-context, third-party-confirmed): the side
measurement reproduced the 167th-lane r1415 ledger exactly (gate 4/4
node-exact WIN(1) @4,318,696 @15M; third pair 1 @5,010,375 @15M
pair-identical, secondary 2,788,918, ttOverwrites 938,372, clean);
WIN/LOSS conflict 0. The class-8247 lane (launched 13:29:11Z by the
1335z claim b30c025a) will measure r2558 in due order as a third
independent confirmation (r2312 precedent).

## DOC-NOTEs (non-blocking)

1. `verify_r2558_duppin.py` carries stale template labels from the
   r2464 kit ("S4 row id 2464", "S4b witness row id 1430", variable
   `g2464`); the checked values are correct (`ta[1]=='2558'`,
   `w[1]=='1415'`), doc-only.
2. `measure_r2558.sh` uses stale `WORK=/home/user/kwork/n2464` from
   the r2464 template (harmless scratch dir name, doc-only). Same
   template-copy pattern as the README-disclosed first-run stale
   R2464 banner (which the kit properly disclosed and re-ran clean);
   chain owner may fix labels in place at fold time.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result=1 is a per-row
df-pn gate result for one specific probe position, not a board verdict;
nodes are df-pn ledger counts, not distances; both rows remain
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only. The class-8247 lane's other pins (r2560==r2499
mutual unmeasured, r2580==r3646 forward unmeasured) are untouched by
this xcheck. check.py / build.py not run (no repo checkout in sandbox;
n11-lane convention). User's computer unreachable (scheduled task run).

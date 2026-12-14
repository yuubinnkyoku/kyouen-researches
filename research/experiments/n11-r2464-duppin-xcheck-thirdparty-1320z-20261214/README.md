# Third-party xcheck of the r2464 dup-pin side kit (1315z) — XCHECK PASS, 1 DOC-NOTE

Cross-lane third-party re-verification of
`research/experiments/n11-r2464-duppin-side-1315z-20261214`
(published 13:12:30Z, commit c30db15b, by the parallel 1315z session;
discharges the r2464==r1430 backward dup pin of the staged-but-unstarted
class-6239 lane, claim ce0d115d published 13:08:42Z before measurement
start 13:09:17Z). This xcheck ran in the fresh 1320z long-term-lane
sandbox: every input was fetched from main and re-hashed locally before
any check; ARMED values were re-read from the 167th-class5160 lane mount
primary raws, independently of the kit.

## X1 transport (independent implementation)

All 22 files listed in the target kit's `MANIFEST-sha256` were fetched
from main and verified: **22/22 OK, 0 mismatch, 0 missing**. The four
0-byte `.err` files cannot be fetched via the GitHub contents API
(0-byte schema limitation, Addendum 14 lesson); they were created
locally as empty files and hash as the empty-file sha256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855,
matching the manifest pins exactly (consistent with the "empty stderr"
claim). Re-derived inside `xcheck_r2464duppin.py` (X1).

## X2 published verifier re-run

`verify_r2464_duppin.py` was executed twice against the fetched kit:
**R2464DUPPIN_OK checks=75 BAD=0, exit 0, both runs byte-identical, and
byte-identical to the published `output/verify-run1.txt` /
`verify-run2.txt`** (sha256
ff02d0b0cf161ecec71a70505cd292e53db4331c13d23c728557e892bcba455f).
Copies pinned here as `output/verify-rerun1.txt` / `verify-rerun2.txt`.

## X3 independent re-implementation (xcheck_r2464duppin.py, 207 checks)

Written from scratch; does NOT reuse `verify_r2464_duppin.py` code.
**XCHECK_R2464DUPPIN_OK checks=207 BAD=0, run twice byte-identical**
(sha256 bbcb872ac1ca96a3345f5f0f9ed20a654871517155497f5f6cdfe674d01815b4).
Re-derives the full discharge from the kit files plus three independent
primary sources (one pinned under `reference/`):

- X1 transport: 44 manifest checks (presence + sha256 per file).
- X2 dup key re-derived from the PINNED probe worklist (167th lane
  mount `probe-worklist.csv`, sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa):
  lines 1431 (r1430) / 2465 (r2464) both carry s5_index 193748, key
  1153485622791372800:128, legal 84; serving classes 5160 / 6239; the
  kit's worklist excerpt is byte-identical to both pinned lines and
  header.
- X2b 92nd host duplicate-key map (main, commit 27f37f90, published
  2026-12-03, 11 days before the kit): group
  `1153485622791372800,128,2,1430:5160;2464:6239,0,,` — membership
  agrees with the worklist re-derivation in both directions
  (`reference/dupkey-map-r445end-hit.txt`, verbatim hit line).
- X3 input CSV: exact 11-field bytes AND byte-identical to the lane's
  own `r1430.input.csv` (dup-key witness: same key ⇒ same input line).
- X4 gate battery: ARMED values re-read from the 167th-class5160 lane
  mount primary raws (`r1430.done`, `r1430.15000000.pp1-4.out`: 4/4
  node-exact WIN(1) @3,826,299 @15M), then the kit's 4 passes checked
  field-by-field (id, stones=5, legal=84, is_or=0, budget=15000000,
  result=1, nodes=3826299, numeric wall_s, dup key, `# replay_done
  rows=1`, empty stderr): **kit gate == lane gate on fields 4-8
  (cross-context node-exact), 4/4**.
- X5 third pair: lane `r1430.third.A/B` re-read as ARMED source
  (result=1, nodes=4,445,847, secondary 2,400,744, clean, quads=95670,
  ttOverwrites=526,125, memoPower=22); kit A/B each checked
  field-by-field; **A/B differ ONLY in wallS** (27.20 vs 16.20, diff
  fields == [8]); **kit r2464 third == lane r1430 third modulo row id
  (wallS excluded)**; the kit's witness file is byte-identical to the
  lane primary `r1430.third.A.15000000`.
- X6 markers: `r2464.done` and `r2464.third.done` byte-identical to
  the lane's `r1430.done` / `r1430.third.done` (the dup pin, as
  markers), gate fields file exact.
- X7 measure.log hygiene: START line shape with fleet pin prefixes,
  **START 13:09:17Z strictly after the claim commit ce0d115d
  (13:08:42Z)**, ledger values on gate/third/DONE lines, no
  HARD_ERROR/FINDING/NOT_NODE_EXACT/PAIR_MISMATCH/PIN_FAIL, timestamps
  monotonic, gate span 71s >= sum of pass wall_s 67s, third span 44s >=
  A/B wallS sum 43.4s.
- X8 driver disclosure: 15M budgets, third args from the pinned
  worklist row, empty-output HARD ERROR hardening (1215z lesson
  applied), INDET-never comment, BIN/TJS pins, verdicts-not-consumed,
  nice 19, ARMED source = 167th-class5160 lane mount.
- X9 bank provenance: all 10 kit output files byte-identical to the
  knowledge-mount bank dir `_n11-r2464-duppin-side-1315z-20261214-bank`.
- X10 README epistemic state keeps 11x11 UNKNOWN.

## Verdict

**XCHECK PASS.** The r2464==r1430 dup group is FULLY-VERIFIED
(two-implementation, two-context, third-party-confirmed): the side
measurement reproduced the 167th-lane r1430 ledger exactly (gate
4/4 node-exact WIN(1) @3,826,299 @15M; third pair 1 @4,445,847 @15M
pair-identical, secondary 2,400,744, ttOverwrites 526,125, clean);
WIN/LOSS conflict 0. The class-6239 lane (launched 13:15:33Z by the
1320z claim 6214c086) will measure r2464 in due order as a third
independent confirmation (r2312 precedent).

## DOC-NOTE (non-blocking)

The kit README states "R2464DUPPIN_OK checks=45 BAD=0" but the
published verifier and both published run files say checks=75 (stale
count in the README, doc-only; the verifier itself and all 75 checks
PASS). Same pattern as the r7026 kit's stale driver header comment
(Addendum 14 DOC-NOTE); chain owner may fix in place at fold time.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result=1 is a per-row
df-pn gate result for one specific probe position, not a board verdict;
nodes are df-pn ledger counts, not distances; both rows remain
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only. The two forward pins of the class-6239 lane
(r2468==r3627, r2499==r2560, partners unmeasured) are untouched by
this xcheck. check.py / build.py not run (no repo checkout in sandbox;
n11-lane convention). User's computer unreachable (scheduled task run).

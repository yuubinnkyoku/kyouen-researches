# n11 third-party dup machine check + prereg verification (2026-12-09 ~11:50Z)

Third-party session (no lane/battery ownership; read-only with respect
to the 14165/14170 lanes and the r5964/r1449 batteries owned by the
parallel session). Two verifiers, each run twice, byte-identical:

## 1. dup-obligation machine check + prereg verification (`verify_preregs_dup.py`)

**VERIFY_OK=25 / BAD=0 / PENDING=10**
(`output/verify-output.txt`, `output/verify-output-run2.txt`).

- **r5838==r641 pinned prediction CONFIRMED** (new this window): the
  14165 driver reached r5838 at 11:05Z and
  `r5838.done = "2 4302131 15000000"` is byte-exact equal to the pinned
  prediction in the lane's dup-partner-predictions.txt (preregistered
  08:52Z from partner r641, 143rd-gate-lane, gate-only). No WIN/LOSS
  conflict, no node-exact violation. This is the second dup obligation
  closed on the 14165 side (after r5830==r588, re-confirmed here), and
  the third overall (14170 r5960==r5794 gate+third, re-confirmed).
- 10 obligations remain PENDING (driver has not reached them):
  r5844==r5791 (gate WIN(1) @14,107,041 + third
  `1 16848100 30000000 pair-identical` — the only WIN(1) reproduction
  obligation), r5850==r5906, r5851==r2775 (14165); r5967==r5910,
  r5969==r2779 (14170).
- **Prereg 41902921 (r5853 reverse prereg) and a3f1dac6 (r5964
  third-60M battery prereg) machine-verified against primary raws**
  (P1-P5): worklist rows byte-exact as quoted; key
  `1152921504606847008:68719542274` occurs exactly twice in the
  63,758-row pinned worklist (rows 5853/5964 only); r5964's lane raws
  match every prereg quote (gate 15M 4/4 INDET, gate 30M 4/4
  LOSS(2) @28,217,209, third A runlimit at 15M/30M with pinned
  visited/ttOverwrites, `r5964.third.done` indef, no B runs); prereg
  timestamps 11:16:23Z/11:17:18Z precede both battery START lines
  (11:17:32Z original, 11:25:04Z post-env-reset relaunch under the
  corrected no-nice script from b5f22cac); at pin time the 14165
  driver had not reached r5844/r5853.
- New lane facts recorded (no pinned obligation, no conflict):
  r5830.third.done `2 4865836 15000000 pair-identical` (10:05Z),
  r5838.third.done `2 4902270 15000000 pair-identical` (11:07Z) —
  thirds exist for these gate-only-partner rows; partners r588/r641
  have no thirds, so these are lane-local facts only.

## 2. supplementary third independent re-parse of the r5961 CLOSED kit (`reparse_r5961.py`)

**REPARSE_OK=100 / BAD=0** twice byte-identical
(`output/reparse-r5961-run1.txt`, `output/reparse-r5961-run2.txt`).
Position relative to 21336715 (re-run of the kit's own verifier,
VERIFY_R5961_OK=22/BAD=0) and aa87cf62 (independent implementation,
REPARSE_R5961_OK=12/BAD=0): this is a THIRD, separately-written
independent verifier (kit verifier never executed), reaching the same
verdicts — gate LOSS(2) @33,441,202 @100M 4/4 node-exact, third
LOSS(2) @39,965,718 @100M A/B node-identical, two-impl agreement,
ratio 1.1951, k18cal cross-check, engine pins, one-generation log,
prereg 1bfc6cce < START ordering. Published as supplementary evidence
only (the aa87cf62 kit is the reference independent re-parse; no new
facts beyond it). The 22 kit files are NOT re-shipped here; they were
fetched from main at publication commit 3ae5b24b with git blob SHAs
recorded in `kit-pins.txt` (set `R5961_KITFETCH` to the fetched dir to
re-run). Three initial BADs were bugs in this session's verifier
(replay result field index x2, r5961 s5_index expectation), fixed
before the recorded runs and disclosed in the run headers.

## Addendum to this session's earlier 5160 re-parse kit (cf96b603)

The 5160 closeout preverify kit re-parse (cf96b603, 11:04:49Z) stated
"two-impl-open [r1399, r1449]" following the kit under test. Erratum
b5f22cac (11:24:59Z) supersedes this for r1399: it was already closed
two-impl on 2026-12-08 by the 224th host kit (baf9aa52, third LOSS(2)
@31,336,736 @60M). Class 5160 has exactly ONE two-impl-open row
(r1449). The cf96b603 kit's in-lane facts (r1399 third @30M runlimit
as a lane-internal record) remain correct; only the cross-kit status
label was stale, and the erratum already corrects the record. No
change to any verdict; 11x11 remains UNKNOWN.

## Status

- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication is chain-owner only; nodes are df-pn ledger counts.

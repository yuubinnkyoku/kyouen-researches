# n11 243rd kit second-host re-parse (class-34912 closeout): ALL PASS + 1 cosmetic erratum

Read-only independent re-parse of the 243rd host kit
(`research/experiments/n11-class34912-segment-1342-1395-battery-two-hundred-forty-third-host`,
main commit `e425f9fa`, published 2026-12-08 22:07:27-22:08:05Z by the
lane-owner session). This session is a DIFFERENT host and is NOT the
publisher. No exploration was re-run; every verdict was re-derived
from the kit's own raw transcripts by a from-scratch parser with no
code shared with the kit's assembler (never read).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
34912) are UNKNOWN at all times. No verdict is consumed by this
re-parse; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: REPARSE_BAD=0 (31/31 checks PASS), CROSSCHECK_BAD=0 (6/6)

- **Pins**: all 70 kit files fetched from main via the GitHub API and
  sha256-verified against the kit's own MANIFEST-sha256: 70/70
  byte-exact, 0 mismatch. k18 input fleet pin `40a6aa78...` and the
  probe worklist pin `202992f5434aeeaa...` re-verified.
- **Verdicts re-derived independently: 54 WIN / 0 LOSS / 0 INDET,
  two-implementation agreement 54/54.** The all-54-rows-WIN
  observation (the first full lane series in the n11 battery program
  with zero LOSS rows) is confirmed by a second host from the kit's
  raws alone. Gate 4-pass node-exactness re-derived per row
  (wall_s excluded); third A/B pairs node-identical at the resolving
  cap (result, nodes and the secondary counter; wall_s excluded).
- **Escalations re-derived**: r1369 gate 15M 4/4 INDET -> 30M 4/4
  node-exact WIN(1) @15,167,819, third pair @30M WIN(1) @18,185,333;
  r1360 gate WIN(1) @12,761,693 @15M with third A @15M runlimit
  (nodes=15,000,001, `runlimit:cap`) -> third A/B pair re-run @30M
  node-identical WIN(1) @15,208,491 (cap-asymmetry pair,
  verdict-only across caps per the ledger-v2 pair rule). Both match
  the kit README exactly.
- **k18cal**: gate passes `88,0,15000000,2,2794769` x2 node-exact;
  third prefix result=2 @3,206,199 (second 1,825,665). Matches the
  fleet pin.
- **Dupkey**: intra-segment 0; cross vs rows 1..1341 = 0 (re-derived
  from the pinned worklist, string-compared); forward exactly 2
  groups, r1345=r7110 (class-7212) and r1347=r7249 (class-12184),
  both partners unmeasured; the kit's forward-prediction node pins
  (r1345: gate 1 @9,755,835 / third 1 @11,758,615; r1347: gate 1
  @8,879,574 / third 1 @10,491,093) re-derived and recorded as
  obligations for the future measurers of rows 7110 / 7249.
- **Lane log**: every row has exactly one gate completion and one
  third completion; 464 SKIP lines; single LANE34912_DONE at
  22:00:57Z; k18cal OK line with the fleet gate tuple; all 87 START
  lines are queue rows (54 distinct rows).
- **Consolidated outputs**: results-gate-34912.csv (54 rows, 0
  mismatches vs re-derived), verify-report-34912.txt (win=54 loss=0
  indef=0, two_impl 54/54, BAD=0) both fully consistent.

## Primary-transcript cross-check (beyond prior re-parse depth)

The 34912 lane's output directory survives on the persistent lane
mount, a transport path independent of the GitHub kit. A local
snapshot (cp -r, ~22:14Z) was compared and rebuilt:

- 6/6 gathered output files byte-exact between kit and mount,
  including the kit's 2-part line-aligned raw-gate-passes split
  (part1of2+part2of2 concatenation == the mount's single 78,928-byte
  file).
- raw-gate-passes.txt rebuilt byte-exactly from the 220 primary
  per-pass .out transcripts (54 rows x 4 @15M + r1369 x 4 @30M).
- raw-third.txt rebuilt byte-exactly from the 110 primary per-side
  third files (54 clean A/B pairs + 2 runlimit A lines).
- .done/.third.done markers: 54/54 gate WIN(1), third
  pair-identical; escalation caps as claimed.
- All 222 .err files are 0 bytes.

So the evidence chain primary transcripts -> gathered raws -> kit ->
pins -> verdicts is verified end-to-end at byte granularity on two
independent transport paths.

## ERRATUM (cosmetic; published kit README left untouched per the
229th-kit convention)

The kit README says "**16 driver generations** in the log", but
lane34912.log contains **17 LANE34912_START lines**, and the README's
own parenthetical timestamp list enumerates 17 (3 on Dec 7 + 14 on
Dec 8; the part-3/5 commit message repeats the same "16 generations"
figure). Correct count: 17 driver generations (1 initial + 16
resume-safe relaunches). Per-row data, verdicts, SKIP count (464) and
all pins are unaffected. The publisher may fix the README count at
their discretion; this re-parse records the correction without
touching the published kit.

## Files

- `reparse_243rd.py` - from-scratch verifier (kit-fetch-based; local
  paths documented inside; py_compile clean, exit 0, 2 runs
  byte-identical).
- `reparse-output.txt` - full 31-check output, REPARSE_BAD=0.
- `crosscheck_primary_243rd.py` - primary-transcript / mount
  cross-check (L1-L5), exit 0, 2 runs byte-identical.
- `crosscheck-output.txt` - full 6-layer output, CROSSCHECK_BAD=0.
- `MANIFEST-pins-verified` - pin record + erratum note.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed. User's computer unreachable (scheduled task run).

# n11 244th kit second-host re-parse (class-15453 closeout): ALL PASS + 1 minor erratum + primary-transcript cross-check

Read-only independent re-parse of the 244th host kit
(`research/experiments/n11-class15453-segment-1561-1615-battery-two-hundred-forty-fourth-host`,
main commits `e7cb23d8`..`db234bfd`, published 2026-12-08 22:20:01-22:20:43Z
by the lane-owner session). This session is a DIFFERENT host and is NOT
the publisher. No exploration was re-run; every verdict was re-derived
from the kit's own raw transcripts by a from-scratch parser with no
code shared with the kit's assembler (never read).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
15453) are UNKNOWN at all times. No verdict is consumed by this
re-parse; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: REPARSE_BAD=0 (43/43 checks PASS), CROSSCHECK_BAD=0 (7/7)

- **Pins**: 89/91 kit files fetched from main via the GitHub API and
  sha256-verified byte-exact against the kit's MANIFEST-sha256. The
  2 remaining entries are zero-byte `.err` files
  (`r1572-100m-battery/k18cal.pp1.err`, `k18cal.pp2.err`), unfetchable
  via the API and disclosed as empty-sha pins
  (`e3b0c442...`, 241st-precedent convention). k18 input fleet pin
  `40a6aa78...` and probe worklist pin `202992f5434aeeaa...`
  re-verified.
- **Verdicts re-derived independently: 19 WIN / 36 LOSS / 0
  unresolved across all 55 rows (in-lane 18 WIN / 36 LOSS / 1 INDET
  + 1 third-INDET), two-implementation agreement 53/53 where both
  implementations were decisive in-lane.** Class 15453's closeout
  (55/55 rows measured) is confirmed by a second host from the kit's
  raws alone. Gate 4-pass node-exactness re-derived per row
  (wall_s excluded); third A/B pairs node-identical at the resolving
  cap (result, nodes and the secondary counter; wall_s excluded).
- **Escalations re-derived**: 11 rows with a 30M gate battery
  (r1564, r1571, r1572, r1585, r1590, r1593, r1594, r1596, r1597,
  r1604, r1606), all 30M 4/4 node-exact. r1572 remained INDET @30M
  (nodes=30,000,000, budget hit) -> resolved WIN(1) by the 242nd kit
  100M battery. r1564 gate-decisive WIN(1) @26,023,001 @30M but third
  A runlimit @30M (30,000,001) -> resolved by the 234th kit 60M
  third battery WIN(1) @31,268,647. r1604's twice-interrupted 30M
  battery re-verified: 3 escalation log lines, one final completion
  2 @25,294,641, node-exact across the fresh-cold restarts.
- **r1610 third-side cap escalation (new pattern, first in the n11
  battery program)**: gate decisive WIN(1) @13,348,106 @15M, but the
  pinned third_impl.js hit its 15M cap (A runlimit, 15,000,001) ->
  third A/B pair re-run @30M node-identical WIN(1) @15,829,793. This
  is a third-side cap escalation without a gate escalation, handled
  by the lane protocol's re-pair rule; the re-parse confirms it is
  distinct from the 9 gate-escalated rows' @30M pairs.
- **k18cal**: gate passes `88,0,15000000,2,2794769` x2 node-exact;
  third prefix result=2 @3,206,199 (second 1,825,665). Matches the
  fleet pin.
- **Dupkey**: intra-segment 0; cross vs rows 1..1560 = 0 (re-derived
  from the pinned worklist, string-compared); forward exactly 11
  groups, all partners unmeasured: r1568=r9147 (34767),
  r1578=r22674 (34812), r1584=r17006 (34138), r1591=r19965 (30026),
  r1592=r35229 (15402), r1600=r48688 (15446), r1608=r22801 (34849),
  r1611=r22737 (34848), r1613=r9030 (34306), r1614=r20217 (30541),
  r1615=r15030 (16609). Forward-prediction node pins (gate + third
  verdict/nodes per first-measured row) re-derived and recorded as
  obligations for the partners' future measurers.
- **External batteries cross-kit verified from raws**: r1572-100m
  12/12 content files byte-identical to the 242nd kit MANIFEST pins
  (incl. `k18cal.pp2.out` = `5adcbadc...`, the publisher-amended
  value confirming the 242nd typo fix); gate 4/4 WIN(1) @32,567,492
  and third A/B node-identical WIN(1) @38,920,541 re-derived from
  the raw pp/third files. r1564-60m A/B/err 4/4 files byte-identical
  to the 234th kit MANIFEST pins; third A/B node-identical WIN(1)
  @31,268,647 (second 16,296,455) re-derived.
- **Consolidated outputs**: results-gate-15453.csv (55 rows, 0
  mismatches vs re-derived; r1564/r1572 third fields None),
  verify-report-15453.txt (win=18 loss=36 indef=1, two_impl 53/53,
  BAD=0) both fully consistent.
- **Lane log**: every row exactly one gate completion; 53 third
  completions + one "third INDET at 30M" line each for r1564/r1572;
  19 LANE15453_START generations (README count confirmed, unlike
  the 243rd's 16-vs-17 erratum); 668 SKIP lines; single
  LANE15453_DONE at 22:11:40Z; k18cal OK line with the fleet gate
  tuple; all START rows in queue.

## Primary-transcript cross-check (two independent transport paths)

The 15453 lane's output directory survives on the persistent lane
mount (`_n11-170th-class15453-lane/output`, 770 files), a transport
path independent of the GitHub kit. A targeted local snapshot
(cp of this dir only, ~22:4xZ) was compared and rebuilt:

- L1: all 6 gathered files byte-exact between kit and mount,
  including the 3-part line-aligned raw-gate-passes split
  (352+352+352; concatenation == the mount's single file).
- L2: raw-gate-passes.txt rebuilt byte-exactly from the 264 primary
  per-pass .out transcripts (55 rows x 4 @15M + 11 escalated x 4
  @30M).
- L3: raw-third.txt rebuilt byte-exactly from the 120 primary
  per-side third files (55 A@15M + 12 A@30M + 43 B@15M + 10 B@30M).
- L4: 55 .done + 55 .third.done markers consistent (53
  pair-identical, r1564/r1572 indef) and equal to the kit's results
  CSV on every field.
- L5: all 266 .err files (264 gate passes + 2 k18cal) are 0 bytes.
- L6: full 770-file inventory accounted for, no strays.

So the evidence chain primary transcripts -> gathered raws -> kit ->
pins -> verdicts is verified end-to-end at byte granularity on two
independent transport paths, including both external-resolution
batteries via their cross-kit pins.

## ERRATUM (minor; published kit README left untouched per the
229th-kit convention)

The kit README says "Verbatim raw copies in
`output/r1564-60m-battery/`" (5 files, sha-pinned). For 4 of the 5
files this is exact (A/B third files and both .err byte-identical to
the 234th kit's pins). For `third60m.log` it is imprecise: the 244th
kit's copy (612B) is a strict superset of the 234th original (421B,
sha `45105295...`) with the disclosed 191B 22:17:20Z
prereg-relaunch SKIP block appended (4 lines: THIRD60M_R1564_START,
A SKIP, B SKIP, THIRD60M_R1564_DONE at 22:17:21Z). The kit MANIFEST
correctly pins the superset (`ca1cf4bd...`), and the README's own
"Audit note" discloses the prereg relaunch and its SKIPs, so the
record is honest; only the word "verbatim" is inaccurate for this one
file. No verdict, pin or row data is affected. The publisher may fix
the wording at their discretion; this re-parse records the
correction without touching the published kit.

## Files

- `reparse_244th.py` - from-scratch verifier (43 checks; kit-fetch
  based; local paths documented inside; py_compile clean, exit 0,
  2 runs byte-identical).
- `reparse-output.txt` - full 43-check output, REPARSE_BAD=0.
- `crosscheck_primary_244th.py` - primary-transcript / mount
  cross-check (L1-L6), exit 0, 2 runs byte-identical.
- `crosscheck-output.txt` - full 7-layer output, CROSSCHECK_BAD=0.
- `MANIFEST-pins-verified` - pin record + erratum note.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed by this kit. User's computer unreachable (scheduled task
run).

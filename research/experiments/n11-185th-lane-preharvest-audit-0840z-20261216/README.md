# n11 185th class-14102 lane: third mid-flight (pre-harvest) integrity audit — 0840z long-lane session, 2026-12-16

Session start ~08:40Z. Scope: read-only pre-harvest de-risking of the
in-flight 185th class-14102 lane (probe worklist rows 3284..3339, full
class, 56 rows — the lane that closes class 14102 and discharges the
r3338 = r634 backward pin, the last open item of the post-b33
pin-horizon forward-side obligation set). This kit extends the 0735z
audit2 (43 rows) to the **launch-5 rows r3327..r3334** for the first
time, re-runs the assemble dry-run and the r3338 pin checker at the
51-row state, and records the independent vantage on probable death #5.

All scripts are UNCHANGED from the 0735z midflight-audit2 kit
(sha256-pinned there): audit_midflight_0735z.sh
6e01f09802eb8523ec697dfebc99f7f6ea980866c9c88facfc600020c46a1188,
logvout.sh
e3e547c72cc84ac420361f17d724db895c9f80c55fa88d980d8893a350355ee6,
check_r3338_pin.sh
a596821a7d1f21e806541e66e10f7e58814188e176530c4d156d51d81fe25341.
assemble_dryrun.py is the lane's own
scripts/assemble_lane14102.py (sha256
2f0fe165f05fed5663cc57fc6724a60c485c2ef4e46226e43c6514f3023dc96f)
with the single `LANE =` line pointed at this session's frozen
scratch copy (0735z dry-run convention, one-line diff).

## 1. State audited (frozen 51-row state, 08:41-08:43Z)

- 51/56 rows complete (r3284..r3334, contiguous prefix
  machine-checked), 51 third pairs done, r3335 in flight.
- The frozen state was captured by `cp -r` of the lane
  `output/` + `input/` + `queue.txt` at ~08:43Z
  (evidence/lane-output-listing-frozen-0843z.txt,
  evidence/lane-log-snapshot-frozen-0843z.txt). The driver had been
  silent since 08:38:48Z (START r3335) with zero r3335 partial files
  on the mount — the stall that the 0855z session later claimed as
  probable death #5 (claim 203dead0, 08:55:18Z) and resumed with
  launch6 (LANE14102_START 08:55:32Z, pid 267, deadline 1797422121).
- Operational confirmation of death #5 from this vantage: launch6
  skipped r3284..r3334 and completed r3335 in ~3.5 min (08:55:39
  START -> 08:59:06 third.done), the step the launch-5 driver had
  been silent on for 16+ min — same confirmation pattern as the
  0735z session's death #4 (88 s completion).

## 2. Results (all at the frozen 51-row state unless noted)

- **audit_midflight_0735z.sh (dynamic, all completed rows): PASS=110
  BAD=0, stderr empty, 3x byte-identical**
  (sha256 f4331d4f3ca67ae626a74001b32d76952d28180de1f5ee0c015527c5fa750500),
  and the frozen-scratch runs are byte-identical to the live-mount
  run executed at 08:41Z (output/audit-run-mount-0841z.txt).
  Row accounting: hi0=25, indefthird=4, win=14, loss=35, inflight=0,
  CONTIG done=51 (3284..3334). All gate batteries 4/4 node-exact at
  the resolving cap; all third pairs node-identical; two-impl
  verdicts agree on all gate-decisive rows; third/gate node ratios
  1.137..1.207 (b36-b41 ~1.19 band, observation).
- **NEW OBSERVATION — r3333 is the lane's 4th indef-third row and the
  2nd gate-decisive/third-INDEF row (r3294 shape)**: gate resolved
  WIN(1) @26,138,845 @30M (15M INDET escalation), third A@15M
  (nodes 7,889,834) and A@30M (nodes 15,748,436) both
  `runlimit:cap` INDET, third.done `0 30000001 30000000 indef`,
  no B pass (driver's INDET-at-30M branch, protocol-conformant).
  The 0855z resume claim mentions only the r3294 flag; **the harvest
  report must state the handling of BOTH r3294 and r3333
  explicitly** (escalation is the chain-owner's call, b41
  precedent). Escalation estimate (prediction, b41 method): third
  needs more than the 30M lane cap; a 40M cap would likely resolve
  it (third/gate ratio band ~1.19).
- Complete-INDEF rows at this state: r3310, r3326 (gate + third both
  INDET at both caps) — unchanged from 0735z.
- **assemble dry-run (frozen scratch): BAD=0, 3x byte-identical**
  (sha256 1652498b547ef1009b12796e4d8bc0570724944c7f2866b4652c598390e34637):
  rows_total=56 measured=51 pending=5 (r3335..r3339), win=14,
  loss=35, indef=2 (r3310, r3326), two_impl_measured=47 agree=47.
  No assemble surprises for the harvest beyond the r3294/r3333
  indef-third handling and the r3338 pin gap.
- **logvout.sh (frozen log through 08:38:48Z): PASS=100 BAD=0, 3x
  byte-identical**
  (sha256 acb526fe90282306b32ee814ecbef10f284fd9fc2a3ab10b333d2f538b65447f),
  NO_ABNORMAL_MARKERS, launches=5 skips=82. The live-mount run at
  08:44Z is byte-identical (output/logvout-run-mount-0844z.txt).
- **check_r3338_pin.sh (live mount, 09:02Z, r3338 not yet measured):
  PENDING, PASS=2 BAD=0, 3x byte-identical**
  (sha256 f5df1f7a68115c5bbcf03a8c60c0f18577d6402266ae8bc7ea146e9aba7c6c13 —
  byte-identical to the 0735z kit pincheck-run.txt, same PENDING
  shape). 143rd ref row 634 exact
  (`634,1190357676509364256:0,94,15000000,2,7230832,4,C`), r3338
  facts key/legal match the pin. **The harvest session MUST re-run
  this checker after r3338 is measured and record the result before
  any r634 group discharge claim** (0610z/0735z kit obligation).
- r26286 forward dup (r3293 = r26286, class 12301, unmeasured): no
  `r26286*` measurement files found on the mount at this state
  (r3293 measured first; obligation transfers to r26286's future
  measurement, r1717 mechanism). Re-confirm at harvest.
- Driver and pins re-verified this session (sha256): lane14102.sh
  f7c15532cad5991e81d46f4033a71336bafd36866a5188351a46c58a2cf456d0
  (unmodified), probe-worklist.csv
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (63,759 lines, 230th lane copy).

## 3. Reproduction notes

- Frozen-scratch reproduction: the audit/logvout/dryrun outputs in
  output/ marked `*-scratch-run{1,2,3}.txt` were produced against
  the frozen scratch copy with the single `L=`/`LANE =` path line
  changed (disclosed above); all three runs per checker are
  byte-identical, and the audit/logvout scratch runs are
  byte-identical to the live-mount runs taken at 08:41/08:44Z
  (before launch6 wrote anything). A third party with mount access
  can re-derive by re-copying the lane at a quiescent state.
- The pincheck runs were taken against the live mount (read-only)
  at 09:02Z while r3338 was still unmeasured; they are
  byte-identical to the 0735z kit's PENDING-state run.
- Lane touched by nothing in this session except read-only
  observation; the only writer after 08:38:48Z was the 0855z
  session's launch6 driver.

## 4. Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS determination is the
  chain-owner's alone; result=1/2 are per-row df-pn gate results,
  NOT board verdicts.
- check.py/build.py not run (no repo checkout; n11-lane convention).
- PC unreachable (scheduled task); knowledge mount reachable
  read-only.

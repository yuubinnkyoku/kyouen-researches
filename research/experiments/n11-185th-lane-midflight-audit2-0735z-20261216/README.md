# n11 185th class-14102 lane: second mid-flight integrity audit (0735z, 2026-12-16)

Read-only extension of the 0610z mid-flight audit kit
(`n11-185th-lane-midflight-audit-0610z-20261216`) to **all completed rows**
of the 185th class-14102 lane, plus a pre-harvest dry-run of the lane's own
assemble script, plus documentation of the launch-4 resume and the probable
death #4 observed during this session. The lane itself was NOT touched:
every script here either reads the lane in place or works on a scratch copy.

## Capture state (2026-12-16 ~07:39Z)

- 43/56 rows completed (r3284..r3326, contiguous prefix, machine-checked),
  r3326 gate done (INDET @30M) with third in flight; 13 rows pending
  (r3327..r3339, including the r3338 = r634 backward-pin row).
- Lane log: 4 launches (see `evidence/launch-history.txt`):
  - launch1 04:10:08Z (deadline 1797401407), launch2 04:23:40Z (1797402218),
    launch3 05:20:15Z (1797409205) — all three already documented by the
    0610z audit (2 deaths / 3 launches);
  - **launch4 06:21:29Z (deadline 1797412886 ≈ 09:21:26Z) — NEW since the
    0610z audit** (death #3 occurred between the 0610z session's last
    observation 06:13:19Z and 06:21:29Z; resumed by a parallel session;
    no dedicated resume-claim commit was found on main between 06:11Z and
    06:25Z — flagged here for the record, the resume itself is
    protocol-conformant: same driver, fresh 3h deadline, guards skipped
    40 completed rows).
- **Probable death #4 (disclosed as probable, not certain)**: last log line
  07:19:00 `r3326 30M 4/4 node-exact INDET (gate-indef-30m)`;
  `r3326.third.A.15000000` written 07:19 (complete 127B pass,
  `runlimit:cap`, wallS 43.20); **no `third.A.30000000`, no log progress,
  no r3327 files as of 07:41Z+ (22+ min silence)**. The r3310 precedent
  (the lane's previous complete-INDEF row) wrote third A@15M → A@30M in
  ~2 min. Signature matches deaths #2/#3 (mid-third stall). A mount sync
  lag of this length has no precedent in this lane's observation history
  (0610z observed a fresh write within seconds), but cannot be fully
  excluded from a single vantage point; recorded as probable death #4,
  silence start 07:19:00Z.

## What was run

1. **`scripts/audit_midflight_0735z.sh`** — the 0610z audit logic extended
   from the fixed range 3284..3309 to dynamic detection of all completed
   rows, plus: in-flight rows (gate done, third not) audited gate-only and
   reported `IN-FLIGHT`; completed rows must form a contiguous prefix
   3284..N. Gate/third check logic is byte-identical to the 0610z script.
   Result (`output/audit-run{1,2,3}.txt`, 3x byte-identical, stderr empty):
   **PASS=93 BAD=0**, `hi0=25 indefthird=2 win=11 loss=30 inflight=1`,
   `CONTIG done=43 (3284..3326)`.
   Row outcomes (adoption-pending scratch, NOT board verdicts):
   - gate-decisive rows: win=11 / loss=30, all 4/4 node-exact at the
     resolving cap, all third pairs node-identical, all two-impl verdicts
     agree (40/40);
   - **indef-third rows: r3294** (gate LOSS(2) @30M 26,587,382; third both
     caps INDET, protocol-conformant `0 30000001 30000000 indef`, no B
     files — same flag as the 0610z audit; escalation is the chain-owner's
     call, b41 precedent) **and r3310** (gate INDET @30M; third both caps
     INDET — the lane's first complete-INDEF row, already flagged at
     0611Z by the 0610z session);
   - **r3326**: gate INDET @30M (0 30000000 30000000 indef), third A@15M
     INDET complete, A@30M pending (in-flight at capture).
   - third/gate node ratios on resolved rows: 1.137..1.206 (observation
     only, consistent with the b36-b41 ~1.19 band).
2. **`scripts/logvout.sh`** (unchanged from the 0610z kit, sha256
   `e3e547c7…`): **LOGVOUT PASS=83 BAD=0**, NO_ABNORMAL_MARKERS,
   **launches=4 skips=40** (the launch-4 discovery above).
3. **`scripts/check_r3338_pin.sh`** (unchanged, sha256 `a596821a…`):
   143rd reference row 634 exact, r3338 facts key/legal match pin,
   **PENDING** (r3338 not yet measured; rerun at harvest — MUST).
4. **`scripts/assemble_dryrun.py`** — the lane's own
   `scripts/assemble_lane14102.py` with the single `LANE =` path line
   pointed at a scratch copy of `output/` + `input/` (diff verified:
   only that line). Pre-harvest de-risk: **BAD=0, rows_total=56
   measured=43 pending=13, win=11 loss=30 indef=2 (r3310, r3326),
   two_impl_measured=40 agree=40**. Confirms the assemble script handles
   the mid-flight state, the r3294 gate-decisive/third-INDEF split, and
   the INDEF rows exactly as the 0610z audit predicted. The scratch copy
   is not part of this kit (regenerable from the lane + the one-line
   diff); its emitted CSV/report are in `output/` for shape reference
   (`results-gate-14102-dryrun.csv`, `verify-report-14102-dryrun.txt`).
5. **r26286 forward dup** (`evidence/r26286-check.txt`): no `r26286*`
   measurement files anywhere in the knowledge mount (filename search,
   depth ≤ 3, covers all lane output/asm/bank layouts). r3293 (= r26286
   key, class 12301) is measured first by this lane; per the r1717
   mechanism the node-exact reproduction obligation transfers to r26286's
   future measurement. No forward pin obligation is currently due.
   Re-confirm at harvest.

## Known assemble gap (unchanged from 0610z)

`assemble_lane14102.py` still does not machine-check the r3338 backward
pin; `check_r3338_pin.sh` (this kit, 0610z kit) MUST be run and recorded
at harvest before any r634 group discharge claim.

## Epistemic state

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts are NOT consumed
  here; all rows remain adoption-pending scratch; WIN/LOSS determination
  is the chain-owner's alone. result=1/2 are per-row df-pn gate results,
  NOT board verdicts.
- PC unreachable (scheduled task); lane observed read-only via the
  knowledge mount; this session did not write anything into the lane
  directory.
- check.py/build.py not run (no repo checkout; standing disclosure).

## Post-resume update (07:58Z, same session)

After this kit's capture, the session pushed resume claim
`research/log/2026-12-16-n11-lane14102-resume-claim-0735z.md`
(commit f62ace45, claim-before-launch, 34+ min silence disclosed) and
launched the same unmodified driver (launch5, 07:54:31Z, deadline
1797418500 = 10:55:00Z, setsid nohup nice 19). The resume behaved
exactly as the guards predict: 40 SKIP lines (r3284..r3325), r3326
gate skipped via .done, third A@15M skipped as valid, **third A@30M
completed in 88s (nodes 15,240,593, runlimit:cap) -> r3326 is now the
lane's 3rd complete-INDEF row** (`r3326.third.done` =
`0 30000001 30000000 indef`), r3327 gate battery started 07:55:59Z.
Post-resume log snapshot: `evidence/lane-log-snapshot-0758z-postresume.txt`.
This confirms probable death #4 operationally (the resumed driver
completed in 88 s the step the launch-4 driver had been silent on for
35 min). Harvest expectations update: indef_rows at assembly will be
{r3310, r3326} (complete-INDEF) plus r3294 (gate-decisive LOSS,
third-INDEF, chain-owner escalation call), pending r3327..r3339.

## Files

- `scripts/` — audit_midflight_0735z.sh (new), logvout.sh (0610z kit,
  unchanged), check_r3338_pin.sh (0610z kit, unchanged),
  assemble_dryrun.py (one-line path diff vs lane script).
- `evidence/` — lane log snapshots 0739Z (pre-resume) + 0758Z (post-resume), lane state listing 0739Z,
  launch history, r3326 done + third A@15M raws, r26286 check.
- `output/` — audit 3x runs (+empty .err), logvout, pincheck,
  assemble dry-run output/CSV/report.
- `MANIFEST-sha256` — pins every file above.

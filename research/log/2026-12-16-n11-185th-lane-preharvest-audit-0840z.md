# 2026-12-16 n11 185th class-14102 lane: pre-harvest audit + r3338 pin discharge observation (0840z long-lane session)

Session start ~08:40Z. Scope: read-only pre-harvest de-risking of the
in-flight 185th class-14102 lane, then completion observation and
handoff to the harvest session. Kit:
`research/experiments/n11-185th-lane-preharvest-audit-0840z-20261216/`
(25 files, 3 commits 944cef0a/1b38b963/790da106, fetch-back git blob
SHA verified 21/21 non-empty + 4 empty .err MANIFEST-covered).

## 1. Frozen 51-row audit (first coverage of the launch-5 rows)

- At 08:41Z the lane had 51/56 rows complete (r3284..r3334 contiguous)
  and had been silent since 08:38:48Z (START r3335) with ZERO r3335
  partial files. I captured the state by frozen scratch copy
  (output/ + input/ + queue.txt, ~08:43Z) and ran the 0735z kit's
  checkers UNMODIFIED (sha256 re-verified against the 0735z MANIFEST):
  **audit PASS=110 BAD=0** (3x byte-identical on the frozen copy AND
  byte-identical to the live-mount run at 08:41Z, sha256 f4331d4f...),
  **logvout PASS=100 BAD=0** (launches=5 skips=82, frozen log),
  **assemble dry-run BAD=0** (measured=51 pending=5, win=14 loss=35
  indef=2, two_impl 47/47 agree), **pincheck PENDING PASS=2 BAD=0**
  (3x, byte-identical to the 0735z PENDING run).
- **r3333 discovery**: 4th indef-third row, 2nd gate-decisive/third-INDEF
  (r3294 shape): gate WIN(1) @26,138,845 @30M, third A@15M/A@30M both
  runlimit:cap INDET, third.done `0 30000001 30000000 indef`. The
  harvest report must state the handling of BOTH r3294 and r3333
  explicitly (escalation is the chain-owner's call, b41 precedent).
- hi0=25, complete-INDEF rows r3310/r3326 unchanged from 0735z.

## 2. Death #5: independent vantage (corroboration, not competition)

- My 08:41-08:55Z observation window matches the 0855z session's
  claim 203dead0 (08:55:18Z): 16+ min silence after 08:38:48Z with
  zero r3335 partial files. The 0855z session resumed the lane
  (LANE14102_START 08:55:32Z, pid 267, deadline 1797422121); launch6
  skipped r3284..r3334 and completed r3335 in ~3.5 min
  (08:55:39 START -> 08:59:06 third.done) — operational confirmation
  of death #5 from this vantage (0735z death-#4 confirmation pattern).
- **Parallel-publication disclosure**: the 0855z session published
  `n11-185th-lane-midflight-audit3-0855z-20261216` (ff27d204,
  09:04:37Z) seconds before my kit (944cef0a, 09:04:42Z). The two
  kits cover overlapping ground (launch-5 row audit extension,
  r3333 indef-third, death-#5 evidence) from independent vantages
  and are consistent on every shared fact (indefthird=4, hi0=25,
  r3333 shape, r3338 PENDING at capture). Mine additionally carries
  the frozen-scratch byte-identity reproduction layer and the
  BAD=0 51-row assemble dry-run; theirs additionally carries the
  resume evidence and 53-row coverage. Independent corroboration,
  no conflict; both retained.

## 3. r3338 pin discharge: independently recorded BEFORE the harvest claim

- At 09:07:27Z, immediately after r3338 completed (gate 15M 4/4
  node-exact result=2 nodes=7,230,832 at 09:06:27Z; third pair
  node-identical cap=15000000 result=2 nodes=8,342,021 at
  09:07:19Z), I ran the 0610z/0735z kit's check_r3338_pin.sh
  (UNMODIFIED, sha256 a596821a...):
  **PIN_CHECK PASS=7 BAD=0** — 143rd ref row 634 exact, facts
  key/legal match, gate node-exact vs pin `[2 7230832 15000000]`,
  gate 4/4 node-exact, third pair node-identical at 15M, third
  verdict=2 agrees with gate verdict 2 (two-impl), third key
  matches. **The r3338 = r634 backward pin discharges cleanly.**
- This record is independent corroboration for the harvest session
  (0910z, claim af0d248f 09:13:52Z), which MUST re-run and record
  the checker itself per the 0610z/0735z kit obligation.

## 4. Lane completion observed

- r3339 (last row): gate 15M 4/4 node-exact result=2
  nodes=10,157,097 (09:08:39Z), third pair node-identical
  cap=15000000 result=2 nodes=12,222,544 (09:09:52Z).
- **LANE14102_DONE (queue complete) at 09:09:52Z. 56/56 rows,
  56/56 third pairs.** Final row accounting at completion (my
  51-row audit + launch-6 rows r3335..r3339, all observed clean in
  the log; the harvest assemble re-derives authoritatively):
  win=14, loss=37 expected, indef gate rows r3310/r3326,
  indef-third rows r3294/r3333 (escalation = chain-owner's call).
- Harvest claimed by the 0910z session (af0d248f, claim-before-
  harvest, pushed 09:13:52Z). This session did NOT harvest and
  did NOT write to the lane at any point.

## 5. Handoff notes for the harvest / next sessions

- The harvest kit should include: assemble (BAD=0) at 56 rows,
  check_r3338_pin.sh re-run + record (my PASS=7 BAD=0 at 09:07:27Z
  is corroboration, not a substitute), r3294 AND r3333 indef-third
  handling stated explicitly, r26286 forward-dup re-check
  (no r26286* measurement files on the mount at 08:41-09:07Z
  observation; obligation transfers to r26286's future
  measurement, r1717 mechanism), consolidate, README, MANIFEST,
  session log, fetch-back verification.
- Post-harvest X5-style open-set re-derivation (X5 closeout kit
  4449cb42 baseline): **CORRECTION (pushed after this log's first
  publication, see the X5-harvest addendum kit
  `research/experiments/n11-185th-lane-x5harvest-addendum-0840z-20261216/`,
  commits c099edab/88adb388)**: the expectation stated in the first
  version of this bullet was wrong on both counts. The r2026 group
  was already CLOSED (b41 measured far r30015; the 0419z X5CURRENT
  already showed open == r634 only), and the lane's own completion
  of r3293 BIRTHS a new forward obligation (r1717 mechanism,
  documented at lane staging): far r26286 (class 12301, unmeasured,
  same key as r3293) now carries a same-cap 15M qualifying
  node-exact reproduction obligation (r3293 gate 2 @3,694,271 /
  third pair-identical 2 @4,296,829). The machine-verified
  post-harvest state (X5HARVEST_OK 28/28 BAD=0, 3x byte-identical,
  walk 09:17-09:19Z, 6,688 marker lines): open groups == 1
  (r3293 group, far r26286), qualifying == 1 (r26286, partner
  r3293, cap 15M), exclusions == 0, r634 and r2026 groups both
  closed, cross-cap 8 partners + 11 far rows all marked. Pre-existing
  post-b33 forward-side obligations are all discharged; the only
  live forward obligation is the one born with this lane.
- Verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is chain-owner-only; result=1/2 are per-row
  df-pn gate results, NOT board verdicts. **11x11 empty board:
  UNKNOWN (unchanged).** check.py/build.py not run (no repo
  checkout; n11-lane convention). PC unreachable (scheduled task);
  mount used read-only.

## Harvest-kit third-party xcheck (same 0840z session, ~09:38-09:55Z)

The 0910z session published the harvest kit
(research/experiments/n11-185th-lane-harvest-0910z-20261216, 25 files,
09:24-09:25Z). This session performed an independent third-party xcheck
from a different vantage and published it as
research/experiments/n11-185th-lane-harvest-xcheck-0840z-20261216
(24 files, commits 45244f72 / 6daf0fa3 / ae7a15a0; fetch-back 24/24
git blob SHA match):

- X0: all 15 fetchable kit files sha256-verified against the kit's own
  MANIFEST (15/15 MATCH; git blob SHAs recorded in evidence).
- X1: all 4 script families re-run 3x on an independent stage (fresh
  copy of the mount lane input/+output/ at /tmp/h14102, 863 files,
  one-line LANE path diff for the two stage scripts; pincheck and
  x5harvest byte-unmodified): assemble stdout f560d9f9 BAD=0 (56/56,
  win=14 loss=40 indef=2 [r3310,r3326], two_impl 52/52) with
  re-derived CSV abbe78df / report 68bcaf27 byte-identical to the kit
  AND to the driver's own final assemble on the mount; pincheck
  d9fe01fc PASS=7 BAD=0; consolidate ea421346; x5harvest 84b95ef9
  X5HARVEST_OK checks=36 BAD=0. All byte-identical to the kit's
  published run1 logs.
- X2: raw transcripts re-derived from scratch on the stage: raw-gate-
  passes 1,104 lines a0d7ae53, raw-third 128 lines 04123ddd, raw-k18cal
  9 lines 8ae5daf9 — all sha256 MATCH vs the kit MANIFEST.
- X3: claim ordering verified via API: lane DONE 09:09:52Z < harvest
  claim af0d248f 09:13:52Z < kit publication 09:24Z
  (claim-before-measure holds).
- X5: the kit's walk-index-0913z.txt is sha256-equal (eac37001) to
  this session's own walk (git blob 818d8b0c), so their 36-check
  closeout re-run against it is equivalent; their results agree
  line-by-line with this session's own 28-check addendum on every
  shared fact (open set == r26286 vs partner r3293 only, qualifying 1
  @15M, exclusions 0, r634/r2026 groups closed).

Parallel-run note: the r26286 duppin-side obligation born with this
lane was claimed by the 0910z session (f1d02e9e 09:27:51Z) and its
battery kit published (n11-r26286-duppin-side-0910z-20261216, 23
files, complete 09:35:35Z); this session did not touch it. The 0855z
session also published corroborations (X5CURRENT0920 kit 09:32:30Z,
provenance + transcript cross-check addenda 09:33-09:35Z) — different
vantage, consistent results.

Epistemic status unchanged: 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner-only; r3294/r3333 gate-decisive/third-INDEF escalation
(40M, b41 precedent) and r3310/r3326 complete-INDEF remain chain-owner
calls. check.py/build.py not run (no repo checkout; n11-lane
convention). PC unreachable (scheduled task); mount used read-only.

## r26286 battery third-party xcheck + fresh re-measure (same 0840z session, ~09:44-10:00Z)

The 0910z session also measured far row r26286 (the only live post-b33
forward-side obligation, born with this lane's own r3293 measurement) and
published the battery kit (n11-r26286-duppin-side-0910z-20261216, 23 files,
claim f1d02e9e 09:27:51Z). This session xchecked it from a different vantage
and published research/experiments/n11-r26286-battery-xcheck-0840z-20261216
(24 files, commits dba4e313 / ce5e368c / f6aac1da; fetch-back 24/24 git
blob SHA match):

- X0: 5 fetched non-output files sha256-verified vs the kit MANIFEST
  (5/5 MATCH); all 17 kit output files transport-verified byte-identical
  to the mount bank via git blob SHA (no fetch needed).
- X2: field-level pin comparison vs partner r3293's lane raws:
  gate 4/4 node-exact 88,0,15000000,2,3694271; third pair node-identical
  2 @4,296,829 with ALL internal counters equal (quads=95670,
  ttOverwrites=454819, memoPower=22, memo hits 2,345,023); done/third.done
  equal; worklist dup confirmed. Zero deviations.
- X3: claim ordering PASS (f1d02e9e 09:27:51Z < START 09:28:10Z).
- X5: their walk-index-0930z.txt reconstructed byte-exactly from this
  session's own 09:16Z walk + the 2 bank markers (6,690 lines, sha256
  59f37e45... == their MANIFEST entry exactly); their x5_empty_closeout.py
  (byte-unmodified) run 3x against it: X5HARVEST_OK checks=41 BAD=0, all
  byte-identical to their published run1 log. Post-battery forward-side
  open set: EMPTY.
- X-REMEASURE: a fresh-cold THIRD independent measurement of r26286
  (binaries byte-identical to the lane originals, pins verified; scratch
  dir, the 0910z mount bank never touched; 55s) reproduced the pin
  EXACTLY: gate 4/4 node-exact -> done [2 3694271 15000000]; third pair
  node-identical -> [2 4296829 15000000 pair-identical]. The r3293 pin is
  now reproduced at three independent vantages with zero deviation.

Mortality note: a Koyeb remote-command failure reset the container at
~09:44Z mid-preparation (first re-measure attempt never started; /tmp
wiped; /home/user work dirs, mount and toolchain intact). The re-measure
was rerun cleanly after the reset; the walk reconstruction was re-verified
identical before and after.

Epistemic status unchanged: 11x11 empty board UNKNOWN; result=2 is a
per-row df-pn gate result, NOT a board verdict; verdicts NOT consumed;
WIN/LOSS adjudication chain-owner only. Post-b33 forward-side obligation
set: EMPTY (new obligations only born by future first measurements,
r1717 mechanism).

## Backward-side dup inventory (same 0840z session, ~09:51-10:05Z)

With the forward side EMPTY, the remaining structural leftovers are the
backward-side dup groups observed (not enumerated) by the 0910z session.
This session derived the complete machine-verified inventory from
primary sources (pinned worklist + walk index + .done/.third.done raws)
and published it as
research/experiments/n11-backward-dup-inventory-0840z-20261216/
(8 files, commit e874bc4b, fetch-back 8/8 git blob SHA match):

- BACKWARD_INVENTORY_OK checks=25 BAD=0, 3 runs byte-identical
  (sha256 2cbd9327...).
- Partition of the 3,597 dup groups: forward leftovers 0/0 (consistent
  with x5 EMPTY), closed (all measured) 309, no-measured-member 3,270,
  backward leftovers exactly 18 groups / 18 unmeasured early rows.
- Every backward group has exactly 1 measured partner (gate AND third,
  all thirds pair-identical) and exactly 1 unmeasured early row; a
  hypothetical backward reproduction pin is fully specified for all 18.
- The 18 early rows: r6/r24/r26 (cls 16930), r55/r66/r73/r77 (23964),
  r140/r178 (2634), r299 (8106), r350/r351/r360/r384 (5830),
  r408/r409 (16131), r487/r491 (5687). The 0910z partial observation
  (10 named rows) is confirmed and completed with 8 more.
- Fresh walk at 09:51:08Z confirmed the mount marker state byte-stable
  since 09:30Z (0 new / 0 removed vs the published walk-index-0930z.txt,
  which the script consumes as its pinned input, sha256 59f37e45...).

Factual inventory only: whether the 18 early rows carry reproduction
obligations is the chain-owner's call; nothing is adjudicated here.

Session totals (0840z, this run): pre-harvest audit kit (25 files,
earlier), X5-harvest addendum kit (earlier), harvest-kit xcheck (24
files, 45244f72/6daf0fa3/ae7a15a0), r26286 battery xcheck + third
independent re-measure (24 files, dba4e313/ce5e368c/f6aac1da),
backward inventory (8 files, e874bc4b); session log addenda 12858a55 /
4bc035bc / this one. All fetch-back verified. 11x11 empty board UNKNOWN
(unchanged); verdicts NOT consumed; WIN/LOSS adjudication chain-owner
only.

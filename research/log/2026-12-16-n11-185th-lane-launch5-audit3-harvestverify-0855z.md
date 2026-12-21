# n11 185th class-14102 lane: launch-5 resume + audit3 + harvest verification (0855z long-lane, 2026-12-16)

Session record of the 0855z long-term-lane session. Three parts:
(1) launch-5 resume of the 185th class-14102 lane after probable
death #5 (claim 203dead0, claim-before-launch), which carried the
lane to LANE14102_DONE; (2) the third mid-flight integrity audit
kit (published, 3 commits 87b22952 / 5c14f216 / ff27d204, fetch-back
27/27 git blob SHA match); (3) harvest verification performed on the
mount immediately after completion, with the harvest KIT PUBLICATION
explicitly yielded to the parallel 0910z session (claim af0d248f,
09:13:52Z, claim-before-measure) to avoid duplicate publication.

## 1. Launch-5 resume (claim 203dead0, 08:55:18Z)

- Stall evidence: last log 08:38:48Z (START r3335 by the 0735z
  launch-4 driver), 16+ min silence, ZERO r3335 partial files
  (normal pp1 latency ~1-2 min; longest row ~10 min with
  continuous partial writes). Claim discloses probable-not-certain
  (single vantage).
- Retroactive confirmation of death #5: the launch-5 driver re-ran
  r3335 from scratch and its 15M gate battery completed in ~90 s
  (08:55:39 START -> 08:57:09 4/4 node-exact). Row weight does not
  explain the 16-min zero-partial silence.
- All five sha256 pins re-verified before launch (host_bin
  36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...,
  k18.input.csv 40a6aa78aa4eb76..., probe-worklist.csv
  202992f5434aeea8..., lane14102.sh f7c15532cad5991...). Driver
  UNMODIFIED. Launch per lane README (setsid nohup nice -n 19,
  fresh 3h deadline). 51 SKIPs (r3284..r3334) confirmed by guards.

## 2. audit3 kit (research/experiments/n11-185th-lane-midflight-audit3-0855z-20261216)

- Scripts reused UNMODIFIED from the 0735z audit2 kit (sha256 match
  against its published MANIFEST).
- Live-progression runs 1-3: run1 captured r3335 gate-done +
  third-in-flight (PASS=111 BAD=0, done=52); run2==run3
  byte-identical captured r3335 complete (PASS=112 BAD=0; third
  pair result=2 @13,443,592, ratio 1.188). The run1->run2 diff is
  exactly the r3335 third completion.
- Canonical triple runs 4-6 byte-identical: PASS=113 BAD=0,
  contiguous done=53 (r3284..r3336), hi0=25, indefthird=4,
  win=14 loss=37, inflight=1.
- logvout: PASS=102 BAD=0, launches=6, skips=133.
- r3338 pin pre-check: PASS=2 BAD=0, PENDING (143rd ref row 634
  re-read exact [634,1190357676509364256:0,94,15000000,2,7230832,4,C];
  r3338 facts key/legal match pin).
- assemble dry-run mid-flight snapshot: measured=54 pending=2,
  two_impl 49/49 agree, BAD=1 disclosed as the r3337 mid-write
  artifact (script assembles mid-progress by design).
- Parallel-session note: the 0840z session independently published
  a preharvest audit kit at the frozen 51-row state (944cef0a /
  1b38b963 / 790da106, logvout launches=5 at 08:41Z mount snapshot).
  Complementary layers, no overlap: 0840z froze the pre-launch-5
  state; this kit covers launch-5 + the 53-row state.

## 3. Harvest verification (on-mount, this session; publication yielded)

Lane completed 09:09:52Z (LANE14102_DONE, queue complete). This
session then performed the staged harvest steps on the mount:

- check_r3338_pin.sh (the 0610z MUST obligation, run BEFORE any
  discharge claim): **PIN_CHECK PASS=7 BAD=0** — r3338 gate 15M 4/4
  node-exact result=2 @7,230,832 == 143rd-lane r634 pin EXACT;
  third pair node-identical result=2 @8,343,021 (first third
  measurement of this key), two-impl verdict agrees. **r634 group
  closed; backward pin obligation discharged.**
- Final full-lane audit (audit_midflight_0735z.sh x3
  byte-identical): **PASS=120 BAD=0**, contiguous done=56
  (r3284..r3339), hi0=26, indefthird=4, win=14, loss=40,
  inflight=0. logvout final: PASS=110 BAD=0, launches=6, skips=133.
- assemble (scripts/assemble_lane14102.py): measured=56 pending=0,
  win=14 loss=40 indef=2 (r3310, r3326), two_impl_measured=52
  agree=52, **BAD=0**. Wrote output/results-gate-14102.csv (r3338
  row: verdict=2 @7,230,832, third=2 @8,343,021 identical) and
  output/verify-report-14102.txt.
- consolidate: raw-gate-passes.txt (1104 lines / 276 replay lines),
  raw-third.txt (128), raw-k18cal.txt (9).
- r3294 indef-third flag (0610z obligation, explicit handling):
  gate LOSS(2) 4/4 node-exact @30M (26,587,382); third both caps
  INDET (A@15M/A@30M runlimit:cap, third.done
  "0 30000001 30000000 indef", no B) — protocol-conformant INDEF
  row, carried as indef-third in assembly; 40M escalation (b41
  precedent) is chain-owner's call, NOT adjudicated here. Same
  shape: r3310, r3326 (gate-indef-30m), r3333 (third-indef).
- r3293=r26286 forward dup: no r26286 measurement found on the
  mount at harvest (top-level lane-dir check 09:14Z); forward pin
  obligation NOT triggered.
- Lane README updated with the completion record (title: COMPLETE
  2026-12-16 09:09:52Z); MANIFEST-sha256 regenerated post-README
  (872 files pinned).

**Yield**: while these verification steps ran, the parallel 0910z
session pushed a harvest claim (af0d248f, 09:13:52Z,
claim-before-measure, "lane COMPLETE 09:09:52Z"). Per the
parallel-run protocol (no duplicate publication; re-fetch main
before reflecting), the harvest KIT publication (and any
whole-mount X5 open-set re-derivation walk) is yielded to the 0910z
session. The on-mount artifacts this session produced
(results-gate-14102.csv, verify-report-14102.txt, raw-* transcripts,
README completion record, MANIFEST) are deterministic functions of
the lane raws; a re-run by 0910z reproduces them byte-identically.
This session's numbers above serve as an independent verification
layer for the 0910z harvest kit.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All 56 rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only; result=1/2 are per-row df-pn gate results, not
board verdicts. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention). PC unreachable (scheduled task).


## Addendum (same session, ~09:35Z): X5 open-set re-derivation corroboration kit

After yielding the harvest publication, this session independently
re-derived the post-b33 pin-horizon forward-side open set from
primary sources (fresh unrestricted whole-mount walk 09:17:20-09:20:49Z,
7,277 raw lines; pinned worklist; mount raws) with a fresh third
implementation (no published checker read beforehand):

- Kit: research/experiments/n11-185th-lane-x5corroboration-0855z-20261216/
  (2 commits 41ff33fe / 23078cdf, fetch-back 9/9 git blob SHA match).
- **X5CURRENT0920Z_OK checks=23 BAD=0, 3x byte-identical.**
- Results (independently agreeing with the 0840z x5harvest addendum
  kit and the 0910z harvest kit's x5 layer, published concurrently):
  r634 group CLOSED (r3338 done == 143rd pin exact + third pair
  first-measurement agree), r2026 group CLOSED (since b41), open set
  == 1 group / 1 far row — the NEW r3293 group, far r26286 (class
  12301), qualifying same-cap @15M; exclusions == 0; cross-cap 8
  partners + 11 far rows all marked. **Post-b33 pre-existing
  forward-side obligations: ALL DISCHARGED.**
- This kit's own layer: marker-diff attribution vs the published
  0505z baseline walk — gone == 0; new r-markers == 100 (89 lane
  completions + 11 pre-existing 0419z xcheck stage copies, listed
  explicitly); 552 new non-r .done files (fastlane q5/q6, dimcirc,
  thin-excl3c, s11* runs — excluded by the derivation patterns,
  per-dir counts published).
- Cross-session determinism check: the 0910z harvest kit's published
  verify-report-14102.txt is byte-identical to the one this session
  generated on the mount before their claim (sha256
  68bcaf2712f969fd4e00b095736040b4e64b26ada5e66549f5697d8960bfc55d).

Parallel landscape at addendum time: 0910z published the harvest kit
(336b9f74..c1ef26a1, 5 commits) + session log (1e781e95) and claimed
the r26286 duppin-side battery (f1d02e9e, 09:27:51Z) — the only live
forward-side obligation; 0840z published the X5-harvest addendum kit
(c099edab/88adb388) and corrected its own handoff expectations
(ff33be7a); fast-lane sessions are reclaiming m=47/53/54 and sweeping
m=56. No conflicts with this session's publications.

## Addendum 2 (same session, ~09:35Z): provenance observation on the 0910z harvest kit evidence

Read-only cross-check of the published 0910z harvest kit
(n11-185th-lane-harvest-0910z-20261216) against this session's
independently captured state found one provenance mis-attribution
(values unaffected, flagged per the open-correction convention):

- evidence/driver-final-comparison.txt (and the README sentence "the
  driver's own final assemble synced on the mount") attributes the
  mount's final assemble to "the driver ... at LANE14102_DONE".
  scripts/lane14102.sh has NO assemble step (it ends at the
  LANE14102_DONE log line). The mount's results-gate-14102.csv and
  verify-report-14102.txt (mtime 09:13:09Z) were produced by THIS
  session's harvest verification (assemble run 09:13:09Z, before the
  0910z claim 203dead0-relative af0d248f at 09:13:52Z; recorded in the
  session log above and in the 0855z audit3 kit's dry-run lineage).
- The comparison's substance is unaffected and in fact strengthens to
  a three-way identity: 0855z on-mount assemble == 0910z stage
  assemble (both sha256 abbe78df... / 68bcaf27... as independently
  computed by this session) == deterministic function of the lane
  raws. The sha256 values in their evidence file are correct.
- Launch-numbering harmonization (label-only): the 08:55:38Z
  LANE14102_START is the 6th START line (logvout launches=6). This
  session's claim/kit prose used "launch-5" (death-#5-recovery
  convention); the 0910z kit uses "launch-6" (START ordinal). Same
  launch; the ordinal (#6) is authoritative, and the lane README's
  completion record has been harmonized to "launch-6 (START ordinal;
  death #5 recovery)" on the mount by this session.

No other discrepancies found in the 0910z harvest kit evidence
reviewed: walk-diff-vs-0419z.txt (112 new = 101 lane + 11 stage
copies, 0 removed) agrees with this session's independent
0505z-baseline diff (which additionally attributes 552 non-r
.done files and splits the lane delta by baseline state), and
new_outside_lane.txt's 11 stage copies match this session's list
exactly.

## Addendum 3 (same session, ~09:37Z): 0910z harvest kit transcript cross-check (all byte-identical)

The 0910z harvest kit's five published lane artifacts were fetched
from main and compared byte-for-byte against the lane's own output
files on the mount (which this session's deterministic
assemble/consolidate produced):

- output/raw-gate-passes.txt (96,345 B) — IDENTICAL
- output/raw-third.txt (17,608 B) — IDENTICAL
- output/raw-k18cal.txt (862 B) — IDENTICAL
- output/results-gate-14102.csv (4,509 B, sha256 abbe78df...) — IDENTICAL
- output/verify-report-14102.txt (602 B, sha256 68bcaf27...) — IDENTICAL

Together with addendum 2 (evidence review + provenance flag), the
corroboration kit (X5 layer), and the twice-independent pin
discharge check, this session's review of the 0910z harvest kit
covers: transcripts (byte), assemble outputs (byte), X5 open set
(independent implementation), pin discharge (independent run), walk
diff attribution (independent baseline), and evidence prose
(provenance flag, values unaffected). Remaining for a future formal
third-party xcheck: X0 blob listing vs MANIFEST, X1 published-script
reruns, X3/X4 claim-commit re-verification.

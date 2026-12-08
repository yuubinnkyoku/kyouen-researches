# 2026-12-08 n11 lane 6203 claim + launch (BEFORE-launch ownership claim)

Session: 2026-12-08 ~10:06Z long-term-lane session.

## Claim (published BEFORE launch)

This session claims the staged, unclaimed **class-6203 lane**
(`_n11-173rd-class6203-lane/`, probe worklist rows 2221-2275, 55 rows,
closeout-queue rank 28 in the 0600Z coverage census; staged PREPARED,
NOT STARTED by the ~08:47Z session, addendum 894a4735). Latest main
re-fetched immediately before this push (HEAD e3597963, 10:03:55Z):
no 6203 claim or launch exists in research/log.

Pre-launch checks done by this session (all machine-checked):

- output/ pristine: 0 files, no LANE6203_START line anywhere, no
  running driver evidence (shared-log START lines are the only
  cross-sandbox evidence; none exist).
- Four sha256 pins re-verified byte-exact against the staging README:
  - bin/host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  - third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  - input/probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  - input/k18.input.csv 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
- scripts/lane6203.sh: bash -n OK.
- CPU budget: this sandbox runs 1 CPU-bound driver (nice -n 19,
  deadline +3h), within the <=~4 guideline for the box.

## Forward-dup disclosure (from staging, unchanged)

11 forward cross-segment duplicate keys, all partners UNMEASURED in
the 0600Z census ledger, so no current pin obligations; whichever
side is measured first creates a node-exact reproduction obligation
for the other (r1717 precedent, 213th kit): r2224=r49758,
r2228=r18382, r2231=r30513, r2234=r11371, r2241=r10856, r2244=r39868,
r2245=r13404, r2255=r39956, r2260=r55470, r2262=r34849, r2275=r17691
(partner classes 3560/14497/4255/11941/5087/5258/9176/6037/6197/6200/11038).

## Launch

Launched immediately after the claim push (resume-safe, SKIP guards):
```
cd /home/user/knowledge/kyouen-research/_n11-173rd-class6203-lane
setsid nohup nice -n 19 bash scripts/lane6203.sh $(( $(date +%s) + 10800 )) < /dev/null > /tmp/d6203.log 2>&1 &
```

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention).

## Addendum 1 (10:11Z): launch result + k18cal + first rows

- Driver started 10:07:17Z (LANE6203_START pid=402, deadline
  1796735237 = 13:07:17Z, bin=36542394eb3f7ab0,
  third=08ea958ff59c3234 — both pins match the staging README).
- k18cal PASS (gate 2 passes node-exact `88,0,15000000,2,2794769`,
  third prefix exact `third,k18cal,5,88,88,2,3206199,1825665`),
  k18cal.gate.ok written 10:07:40Z.
- r2221 LOSS(2): gate 15M 4/4 node-exact @3,508,332 (10:08:08Z),
  third pair node-identical result=2 @4,001,074 (10:08:34Z).
- r2222 LOSS(2): gate 15M 4/4 node-exact @3,379,284 (10:09:02Z),
  third pair node-identical result=2 @3,849,404 (10:09:27Z).
- r2223 gate in progress at addendum time. Pace ~55s gate + ~26s
  third per row so far (~1.4 min/row, faster than the ~3 min/row
  planning estimate); 55 rows ETA roughly 11:30-12:30Z, within the
  13:07Z deadline. All measurements fresh-cold two-implementation;
  verdicts NOT consumed; rows adoption-pending scratch.

## Addendum 2 (10:20Z): class-4137 lane STAGED (PREPARED, NOT STARTED)

This session also staged the next frontier segment as
`_n11-174th-class4137-lane/` (rows 2276-2331, 56 rows, FULL CLASS
in one lane; closeout-queue rank 21 in the 0600Z census, class-planner
row 4137 = 56 rows / 1 measured / 55 remaining / first_row 2276 /
last_row 2331). A completed lane closes class 4137 outright.

Machine-checked at preparation (all by this session):

- All four sha256 pins cmp-verified byte-identical against the 6203
  lane copies (same pinned values as above).
- Boundary: row 2275 = class 6203, row 2332 = class 4725; class 4137
  spans exactly rows 2276-2331.
- Dupkey (awk + independent python string-keyed dict, both agree):
  intra 0; **backward r2317 = r350** (class 5830, s5_index 153601,
  key 4035788216077389824:0, legal 90; row 350 is ledger-measured
  WIN(1) via r544end.cache — a verdict-cache source with NO published
  lane-battery node-count pin; the lane's fresh measurement of r2317
  is the first full battery measurement of this key, agreement
  expected, WIN/LOSS conflict must be flagged at assembly);
  **forward r2328 = r7026** (partner unmeasured, no pin obligation
  yet, r1717 mechanism applies).
- facts-vs-input 56/56 exact; independent worklist-vs-facts
  re-derivation 56/56 exact, serving_class uniform {4137}; legal
  range 85..103; 41 rows with hi=0 keys (normal, 5535/1016
  precedents).
- Scripts adapted by ordered string replacement from the 6203 lane
  (bash -n OK, py-compile OK, stale-token sweep clean); assembler
  dry-run on the empty lane: 56 pending, BAD=0; dry-run artifacts
  removed, output/ pristine (0 files).
- **Robustness improvements implementing the r1508 lesson** (diff vs
  lane6203.sh is exactly: labels/paths + three guards; guard logic
  machine-verified by a 4-case standalone test — valid line OK,
  GATE_FAIL-shaped corrupt detected, header-only truncated
  detected, INDET field6=0 correctly valid):
  1. FACTS_READ_FAIL guard (empty key/legal -> explicit log line +
     row skip; root-cause fix for the r1508 empty-facts transient),
  2. third.A content validation (prefix `third` + field6 in
     {0,1,2}, else logged stale/corrupt and re-run — no more silent
     skips),
  3. third.B content validation (a corrupt B would otherwise loop
     PAIR_MISMATCH forever on resume).
- Launch is a future session's call per the claim protocol (claim
  BEFORE launch, latest-main re-fetch, pins re-verify, driver-absence
  check); this session's box keeps 1 CPU-bound driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 3 (10:25Z): class-4725 lane STAGED (PREPARED, NOT STARTED)

This session also staged the next-next frontier segment as
`_n11-175th-class4725-lane/` (rows 2332-2387, 56 rows, FULL CLASS in
one lane; closeout-queue rank 22 in the 0600Z census, class-planner
row 4725 = 56 rows / 1 measured / 55 remaining / first_row 2332 /
last_row 2387). A completed lane closes class 4725 outright.

Machine-checked at preparation (all by this session):

- All four sha256 pins cmp-verified byte-identical against the 4137
  lane copies (same pinned values as the claim above).
- Boundary: row 2331 = class 4137, row 2388 = class 5596; class 4725
  spans exactly rows 2332-2387.
- Dupkey (awk + independent python string-keyed dict, both agree):
  intra 0; **backward r2377 = r363** (class 5830, s5_index 178520,
  key 4035788216094162944:0, legal 89; row 363 ledger-measured WIN(1)
  via r544end.cache, verdict-cache source with NO published
  lane-battery node pin; lane's fresh r2377 measurement is the first
  full battery measurement of this key, agreement expected, conflict
  must be flagged at assembly); **forward r2380 = r7038** (partner
  unmeasured, no pin obligation yet, r1717 mechanism).
- Observation recorded for the ledger: class 5830 is
  verdict-cache-dense — both frontier backward dups found by this
  session (r2317=r350 and r2377=r363) point INTO class 5830 rows
  measured via r544end.cache. No action needed here.
- facts-vs-input 56/56 exact; independent worklist-vs-facts
  re-derivation 56/56 exact, serving_class uniform {4725}; legal
  range 82..103; 41 rows with hi=0 keys (normal, precedents).
- Scripts adapted by ordered string replacement from the 4137 lane
  (bash -n OK, py-compile OK, stale-token sweep clean); the driver
  INHERITS the three r1508-lesson guards implemented at 4137 prep;
  assembler dry-run on the empty lane: 56 pending, BAD=0; dry-run
  artifacts removed, output/ pristine (0 files).
- Launch is a future session's call per the claim protocol; this
  session's box keeps 1 CPU-bound driver (6203, healthy at addendum
  time: r2221-r2223 measured LOSS(2) two-impl node-exact, r2224 gate
  in progress, pace ~1.5-2 min/row).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 4 (10:40Z): class-14165 lane STAGED (PREPARED, NOT STARTED) — first lane for the rank-13..20 58-row-class block

This session also staged `_n11-176th-class14165-lane/` (rows
5796-5853, 58 rows, FULL CLASS in one lane; closeout-queue rank 13
in the 0600Z census, class-planner row 14165 = 58 rows / 2 measured /
55 remaining keys / first_row 5796 / last_row 5853). A completed lane
closes class 14165 outright. This is the FIRST staged lane for the
rank-13..20 block of 58-row classes (14165/14168/14170/8583/18683/
19299/20417/20423, worklist rows 5796-6955) — verified by
enumerating all 40 `_n11-*-lane` dirs before staging (the 207th/
208th duplicate-staging lesson).

Machine-checked at preparation (all by this session):

- All four sha256 pins cmp-verified byte-identical against the 4725
  lane copies (same pinned values as the claim above).
- Boundary: row 5795 = class 14161 (staged-unstarted), row 5854 =
  class 14168 (no lane yet); class 14165 spans exactly rows 5796-5853.
- Dupkey (awk + independent python, both agree; 58 distinct keys):
  intra 0; backward 5, forward 2. **Three backward partners carry
  PUBLISHED pin obligations** (fetched and re-read at prep):
  - r5813 = r1285 (class 12857, 193rd host kit): gate 15M result=2
    @5,379,289 AND third pair result=2 @6,200,989 @15M
    pair-identical.
  - r5830 = r588 (class 13758, 143rd gate lane, gate-only): gate 15M
    result=2 @4,227,341; no third pin exists (lane's third pair is a
    new measurement).
  - r5838 = r641 (class 14103, 143rd gate lane, gate-only): gate 15M
    result=2 @4,301,231; same no-third-pin note.
  The other partners (r5844=r5791 in staged-unstarted 14161,
  r5851=r2775 in staged-unstarted 14171, forward r5850=r5906 in
  14168, r5853=r5964 in 14170) are UNMEASURED — r1717 mechanism,
  no current obligation.
- facts-vs-input 58/58 exact; independent worklist-vs-facts
  re-derivation 58/58 exact, serving_class uniform {14165}; legal
  range 82..110; 0 rows with hi=0 keys.
- Scripts adapted by ordered string replacement from the 4725 lane
  (bash -n OK, py-compile OK, stale-token sweep clean); the driver
  INHERITS the three r1508-lesson guards; assembler dry-run on the
  empty lane: 58 pending, BAD=0; dry-run artifacts removed,
  output/ pristine (0 files).
- Launch is a future session's call per the claim protocol; this
  session's box keeps 1 CPU-bound driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 5: class-14168 lane staged (177th prep, NOT started)

Same session, ~10:40-10:55Z: staged the class-14168 FULL-CLASS lane
`_n11-177th-class14168-lane/` (probe worklist rows 5854-5911, 58
rows, closeout-queue rank 14 in the 0600Z census, second lane of the
rank-13..20 58-row-class block after 14165). Same staging protocol as
the 14165 lane: 4 sha256 pins cmp-verified against the 14165 lane
copy (host_bin 36542394..., third_impl.js 08ea958f...,
probe-worklist.csv 202992f5..., k18.input.csv 40a6aa78...);
boundary check row 5853 = class 14165 (staged-unstarted), row 5912 =
class 14170 (no lane); serving_class uniform {14168}; legal range
82..110; 0 rows with hi=0 keys.

Dupkey disclosure (awk + independent python string-keyed dict
derivation, both agree; 58 distinct keys / 58 rows; intra 0;
backward 6, forward 1):
- **r5871 = r1275** (class 12857, 193rd kit): **WIN pin** — gate 15M
  result=**1** @7,055,066 AND third pair result=**1** @8,238,527
  @15M pair-identical (results-gate-12857.csv row 1275, key
  1152921504607895584:67108866, re-fetched from latest main and
  re-read at prep). Node-exact reproduction required at assembly;
  this is the first staged lane of the block carrying a WIN-keyed
  pin — a gate/third disagreement here is a two-implementation
  conflict on a WIN row and must be flagged immediately.
- **r5889 = r593** (class 13758, 143rd gate lane, gate-only): gate
  15M result=2 @2,504,702; no third pin exists (lane's third pair is
  a new measurement).
- **r5896 = r646** (class 14103, 143rd gate lane, gate-only): gate
  15M result=2 @3,168,656; same no-third-pin note.
- r5902 = r5786 (14161 staged-unstarted), r5906 = r5850 (14165
  staged-unstarted, same staging session), r5911 = r2777 (14171
  staged-unstarted): UNMEASURED — r1717 mechanism, no current
  obligation. Forward r5910 = r5967 (14170, unmeasured), same.

Ledger context: census counted class 14168 as 2 measured rows
(r5889, r5896, verdict-inherited LOSS(2) via 143rd-lane dups); the
lane re-measures both fresh (gate+third). r5871 was NOT counted as
measured (partner r1275 sits in class 12857); the lane's fresh
gate+third measurement discharges the WIN pin and adds the row to
the measured ledger.

facts-vs-input 58/58 exact (prep python re-run; initial
separator-mismatch false positives resolved: input rows are
stones,mask,depth, facts lines are stones:mask,depth);
worklist-vs-facts awk diff 58/58 exact. Scripts adapted by ordered
string replacement from the 14165 lane (bash -n OK, py-compile OK,
stale-token sweep clean — the single remaining "14165" string in
the assembler is the intentional r5906=r5850 dupkey disclosure);
the driver INHERITS the three r1508-lesson guards; assembler
dry-run on the empty lane: 58 pending, BAD=0; dry-run artifacts
removed, output/ pristine (0 files). README written with the full
pin-obligation disclosure and the WIN nature of the r5871 pin.

6203 lane status at this addendum: driver alive (pid 402), r2221
through r2229 measured (all LOSS(2) so far, r2225 only 30M
escalation), r2230 in flight at 10:25:33Z; pace ~2 min/row, ETA
~11:58Z vs deadline 13:07:17Z. Launch of 14168 is a future
session's call per the claim protocol; this session's box keeps 1
CPU-bound driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 6: class-14170 lane staged (178th prep, NOT started)

Same session, ~10:55-11:05Z: staged the class-14170 FULL-CLASS lane
`_n11-178th-class14170-lane/` (probe worklist rows 5912-5969, 58
rows, closeout-queue rank 15 in the 0600Z census, third lane of the
rank-13..20 58-row-class block). Same staging protocol: 4 sha256
pins cmp-verified against the 14168 lane copy; boundary check row
5911 = class 14168 (staged-unstarted), row 5970 = class 34796;
serving_class uniform {14170}; legal range 82..109; 0 rows with
hi=0 keys.

Dupkey disclosure (awk + independent python derivation, both agree;
58 distinct keys / 58 rows; intra 0; backward 7, forward 0):
- **r5929 = r1278** (class 12857, 193rd kit): **WIN pin** — gate 15M
  result=**1** @6,295,954 AND third pair result=**1** @7,348,597
  @15M pair-identical (results-gate-12857.csv row 1278, key
  1152921504607895584:68719476738, re-fetched from latest main and
  re-read at prep).
- **r5947 = r597** (class 13758, 143rd gate lane, gate-only): gate
  15M result=2 @12,769,284; no third pin exists (lane's third pair
  is a new measurement).
- **r5954 = r649** (class 14103, 143rd gate lane, gate-only):
  **WIN pin** — gate 15M result=**1** @4,207,891; no third pin
  exists; the lane's third pair must agree with the WIN gate
  verdict. Census ledger already carries r5954 as verdict-inherited
  WIN via 143rd-asm-14103.
- r5960 = r5794 (14161 staged-unstarted), r5964 = r5853 (14165
  staged-unstarted), r5967 = r5910 (14168 staged-unstarted, same
  staging session), r5969 = r2779 (14171 staged-unstarted):
  UNMEASURED — r1717 mechanism, no current obligation. Forward:
  none.

Ledger context: census counted class 14170 as 2 measured rows
(r5947 LOSS(2) via 143rd-asm-13758, r5954 WIN(1) via
143rd-asm-14103); the lane re-measures both fresh (gate+third).
r5929 was NOT counted as measured (partner r1278 sits in class
12857); the lane's fresh measurement discharges the WIN pin and
adds the row to the measured ledger. NOTE: this lane carries TWO
WIN-keyed pins (r5929, r5954) — the highest WIN-pin count of any
staged lane of the block so far.

facts-vs-input 58/58 exact; worklist-vs-facts awk diff 58/58 exact.
Scripts adapted by ordered string replacement from the 14168 lane
(bash -n OK, py-compile OK, stale-token sweep clean — the single
remaining "14168" string in the assembler is the intentional
r5967=r5910 dupkey disclosure); the driver INHERITS the three
r1508-lesson guards; assembler dry-run on the empty lane: 58
pending, BAD=0; dry-run artifacts removed, output/ pristine
(0 files). README written with the full pin-obligation disclosure.

6203 lane status: driver alive (pid 402), r2221-r2229 measured (all
LOSS(2) so far, r2225 only 30M escalation), r2230 in flight at
10:25:33Z; pace ~2 min/row. Launch of 14170 is a future session's
call per the claim protocol; this session's box keeps 1 CPU-bound
driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 7: rank-13..20 block staging COMPLETED (179th-183rd prep, NOT started)

Same session, ~11:10-12:00Z: staged the remaining FIVE full-class
lanes of the rank-13..20 58-row-class block, completing launch-ready
staging for ALL EIGHT classes of the block:

- `_n11-179th-class8583-lane/` (rows 6376-6433, rank 16, **0
  measured rows** — the largest single-class fresh-measurement gain
  available in the block, 58 new rows; **30 of 58 rows have hi=0
  keys**, the first substantial hi=0 population in a staged block
  lane, recorded for assembly-time expectations; 3 backward dups
  r6378=r1694 (5535), r6379=r1780 (6040), r6409=r1898 (14338) and 3
  forward dups r6389=r7786 (11426), r6407=r7693 (9001),
  r6416=r7906 (11779), ALL unmeasured, NO pin obligations).
- `_n11-180th-class18683-lane/` (rows 6666-6723, rank 17; **r6677
  = r860 is a WIN pin** — 153rd class-16901 lane FULL battery: gate
  15M result=1 @5,041,501, third result=1 @5,829,819
  pair-identical; r6706 = r888 LOSS pin gate 15M result=2 @4,569,398,
  third @5,261,541 pair-identical, 153rd class-19749 lane; r6675 =
  r1964 (16686) unmeasured; 4 forward dups into 19299/20418/20423/
  20417, all staged-unstarted).
- `_n11-181st-class19299-lane/` (rows 6782-6839, rank 18; 2 LOSS
  pins from the 153rd lanes: r6793 = r862 gate @3,531,578 third
  @4,022,698; r6822 = r894 gate @3,240,501 third @3,679,363, both
  pair-identical; r6791 = r1973 (16686) unmeasured; r6810 = r6701
  (18683) staged-unstarted; 3 forward dups).
- `_n11-182nd-class20417-lane/` (rows 6840-6897, rank 19; 2 LOSS
  pins from the 153rd lanes: r6849 = r842 gate @6,115,460 third
  @7,010,880; r6884 = r912 gate @2,448,637 third @2,748,333, both
  pair-identical; r6851 = r1995 (16686) unmeasured; r6869 = r6723
  (18683), r6876 = r6838 (19299) staged-unstarted; 2 forward dups).
- `_n11-183rd-class20423-lane/` (rows 6898-6955, rank 20; 2 LOSS
  pins from the 153rd lanes: r6907 = r835 gate @5,755,092 third
  @6,623,275; r6942 = r914 gate @2,731,189 third @3,078,646, both
  pair-identical; r6909 = r1994 (16686) unmeasured; r6927 = r6717
  (18683), r6936 = r6837 (19299), r6951 = r6896 (20417)
  staged-unstarted; 1 forward dup r6952 = r8252 (20418)).

All 153rd-lane pin values were re-read at prep from the authoritative
local .done files (_n11-153rd-class16901-lane/output/,
_n11-153rd-class19749-lane/output/), cross-checked against the 0600Z
census raw-done snapshot. All five lanes: 4 sha256 pins cmp-verified
chain (host_bin 36542394..., third_impl.js 08ea958f...,
probe-worklist.csv 202992f5..., k18.input.csv 40a6aa78...);
boundary checks clean; serving_class uniform per segment; facts-vs-
input 58/58 exact and worklist-vs-facts awk diff 58/58 exact per
lane; dupkey awk + independent python derivations agree per lane;
scripts adapted by ordered string replacement (bash -n OK,
py-compile OK, stale-token sweeps clean — remaining cross-class
strings are intentional dupkey disclosures only); assembler
dry-runs 58 pending BAD=0 per lane; dry-run artifacts removed,
output/ pristine (0 files) per lane; READMEs written with full
pin-obligation disclosures.

Block-level dup topology note (machine-derived at prep): the eight
staged lanes are mutually linked by 12 intra-block dup pairs
(14165<->14168: r5850=r5906; 14165<->14170: r5853=r5964; 14168<->
14170: r5910=r5967; 18683<->19299: r6701=r6810; 18683<->20417:
r6723=r6869; 18683<->20423: r6717=r6927; 19299<->20417:
r6838=r6876; 19299<->20423: r6837=r6936; 20417<->20423:
r6896=r6951; plus 14161/14171 cross-links noted in prior addenda).
Whichever lane measures a shared key first creates a node-exact
reproduction obligation for the partner lane's closeout (r1717
precedent). Total published pin obligations across the block: 11
(3 in 14165, 3 in 14168, 3 in 14170, 2 in 18683, 2 in 19299, 2 in
20417, 2 in 20423 — of which 3 are WIN-keyed: r5871 (14168),
r5929+r5954 (14170), r6677 (18683)).

6203 lane status at this addendum: the sandbox environment reset
~10:31Z killed the original driver (pid 402) mid-r2233; relaunched
resume-safe at 10:31:41Z (SKIP guards confirmed: r2221-r2232 SKIP
(done), r2233 third pair completed node-identical, r2234 in flight);
25 .done guards persisted through the reset (knowledge mount);
deadline extended to ~13:10Z. All rows so far LOSS(2) two-impl
node-exact (r2221-r2233), r2225 the only 30M escalation.

Launch of any of these lanes is a future session's call per the
claim protocol; this session's box keeps 1 CPU-bound driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 8: classes 8816 + 14102 staged (184th/185th prep, NOT started)

Same session, ~12:00-12:20Z: staged the next two full-class lanes
BEYOND the rank-13..20 block, extending the launch-ready pipeline
through closeout-queue ranks 23-24 (ranks 21-22, classes 4137 and
4725, were already staged by this session):

- `_n11-184th-class8816-lane/` (rows 2612-2667, 56 rows, rank 23,
  1 measured row). Dupkey: intra 0; backward 1: **r2653 = r128
  (class 8811) — CACHE-SOURCED verdict** (r544end.cache,
  verdict-inherited LOSS(2)): no node-exact pin exists or is
  possible from a cache entry; the lane's gate+third battery is the
  FIRST real two-implementation measurement of this key. A
  battery-vs-cache disagreement is a cache conflict (not a node
  pin conflict) and must be flagged immediately. Forward 2:
  r2651=r5494 (8661), r2667=r12397 (8825), both unmeasured, r1717
  mechanism. Legal 78..103, 0 hi=0 rows.
- `_n11-185th-class14102-lane/` (rows 3284-3339, 56 rows, rank 24,
  1 measured row). Dupkey: intra 0; backward 1: **r3338 = r634
  (class 14103, 143rd gate lane, gate-only)**: PIN gate 15M
  result=2 @7,230,832 (key 1190357676509364256:0, an hi=0 key);
  no third pin exists (lane's third pair is a new measurement).
  Forward 1: r3293=r26286 (12301, unmeasured). Legal 82..104,
  **26 of 56 rows have hi=0 keys** (second substantial hi=0
  population after 8583's 30).

Both lanes: 4 sha256 pins cmp-verified chain; boundary checks clean
(8816: r2611=8247 / r2668=13938; 14102: r3283=26776 / r3340=1924);
serving_class uniform per segment; facts-vs-input 56/56 exact and
worklist-vs-facts awk diff 56/56 exact per lane; dupkey awk +
independent python derivations agree per lane; scripts adapted by
ordered string replacement (bash -n OK, py-compile OK, stale-token
sweeps clean); assembler dry-runs 56 pending BAD=0 per lane;
dry-run artifacts removed, output/ pristine (0 files) per lane;
READMEs written with full disclosures (including the cache-sourced
verdict caveat for 8816, a new disclosure type for staged lanes).

Context: the 1030Z coverage census was published at 10:33Z by the
parallel session (measured keys 1954/59962, +113 since 0600Z,
conflicts 0, secured 32 unchanged, no new secured class); it does
not change the standing of the staged classes. Staged-unstarted
lane inventory after this addendum: 4137, 4725, 14161 (other
session), 14165, 14168, 14170, 8583, 18683, 19299, 20417, 20423,
8816, 14102, 14171 (other session) — 14 lanes launch-ready.

6203 lane: still running (relaunch of 10:31Z), all rows so far
LOSS(2) two-impl node-exact. Launch of the staged lanes is future
sessions' call per the claim protocol; this session's box keeps 1
CPU-bound driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 9: 9001/11426/11779 cluster staged (186th-188th prep, NOT started)

Same session, ~12:20-12:35Z: staged the three 59-row zero-measured
classes of closeout-queue ranks 29-31, completing the linked
9001/11426/11779/8583 dup cluster (all four lanes now staged):

- `_n11-186th-class9001-lane/` (rows 7663-7721, 59 rows, rank 29,
  0 measured). Dups: backward 4 (r7666=r1748/6040, r7667=r1709/5535,
  r7673=r1896/14338 — all unmeasured; r7693=r6407/8583
  staged-unstarted), forward 2 (r7679=r7904/11779, r7721=r7788/11426,
  both staged-unstarted). NO pin obligations. Legal 79..110, 0 hi=0.
- `_n11-187th-class11426-lane/` (rows 7781-7839, 59 rows, rank 30,
  0 measured). Dups: backward 5 (r7783=r1682/5535, r7785=r1779/6040,
  r7819=r1901/14338 — unmeasured; r7786=r6389/8583,
  r7788=r7721/9001 — staged-unstarted), forward 1 (r7822=r7931/11779).
  NO pin obligations. Legal 82..110, **29 of 59 rows hi=0** (third
  substantial hi=0 population after 8583's 30 and 14102's 26).
- `_n11-188th-class11779-lane/` (rows 7899-7957, 59 rows, rank 31,
  0 measured). Dups: backward 6 (r7901=r1738/6040, r7903=r1697/5535,
  r7911=r1899/14338 — unmeasured; r7904=r7679/9001,
  r7906=r6416/8583, r7931=r7822/11426 — staged-unstarted), forward 0.
  NO pin obligations. Legal 89..110, 0 hi=0.

Cluster topology (machine-derived at prep): the four cluster lanes
are mutually linked by 6 intra-cluster dup pairs (r7679=r7904,
r7721=r7788, r7822=r7931, r6407=r7693, r6389=r7786, r6416=r7906)
and share unmeasured dup partners in classes 5535/6040/14338 (no
lanes). Whichever cluster lane measures a shared key first creates
the node-exact reproduction obligation for the partner lane's
closeout (r1717 mechanism). All three lanes add 59 fresh rows each
(177 rows total, zero verdict-inherited) — the largest clean
fresh-measurement batch staged in this session.

All three lanes: 4 sha256 pins cmp-verified chain; boundary checks
clean (9001: r7662=6490/r7722=10738; 11426: r7780=10738/r7840=11735;
11779: r7898=11735/r7958=12213); serving_class uniform per segment;
facts-vs-input 59/59 exact and worklist-vs-facts awk diff 59/59
exact per lane; dupkey awk + independent python derivations agree
per lane; scripts adapted by ordered string replacement (bash -n OK,
py-compile OK, stale-token sweeps clean); assembler dry-runs 59
pending BAD=0 per lane; dry-run artifacts removed, output/ pristine
(0 files) per lane; READMEs written.

Staged-unstarted lane inventory after this addendum: 4137, 4725,
14161 (other session), 14165, 14168, 14170, 8583, 18683, 19299,
20417, 20423, 8816, 14102, 9001, 11426, 11779, 14171 (other
session) — 17 lanes launch-ready, covering closeout-queue ranks
13-24 and 29-31 (ranks 25-28 are the four running lanes).

6203 lane: still running (relaunch of 10:31Z), all completed rows
LOSS(2) two-impl node-exact so far. Launch of the staged lanes is
future sessions' call per the claim protocol; this session's box
keeps 1 CPU-bound driver (6203).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; all
rows adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only.

## Addendum 10: class-6203 segment 2221-2275 CLOSED — 227th host kit published

Same session, 11:51-12:05Z: LANE6203_DONE 11:51:01Z (queue
complete). Assemble re-parse from raw files only: 55/55 rows
measured, BAD=0. Consolidate -> kit -> publication.

Results (all adoption-pending scratch, verdicts NOT consumed):

- 4 WIN [r2241, r2249, r2267, r2268], 51 LOSS, 0 gate-INDET.
- Two-implementation agreement 52/52. r2241 (gate 15M WIN
  @6,435,328 + third 15M WIN @7,450,635, pair-identical) and
  r2249 (gate 15M WIN @13,890,369 + third 30M WIN @16,504,811,
  pair-identical) are two-impl WIN rows.
- 3 rows have third runs INDET at the 30M cap and are excluded
  from the two-impl count (gate verdicts stand as
  single-implementation measurements): r2263 (gate 30M LOSS
  @26,185,778), r2267 (gate 30M WIN @27,507,768), r2268 (gate
  30M WIN @25,817,476). r2267/r2268 are WIN-keyed rows whose
  third impl did not resolve at 30M — disclosed here; they
  remain adoption-pending like every other row.
- 4 gate escalations (r2225/r2263/r2267/r2268), all resolved
  node-exact 4/4 at 30M; r2225 resolved as two-impl LOSS (third
  30M LOSS @25,009,489). Gate node sum 343,452,797 (mean ~6.24M,
  max 27,507,768).
- Dup disclosure re-verified at closeout by awk re-derivation
  from the pinned worklist: intra-segment 0, cross vs rows
  1..2220 = 0; 11 rows have 14 forward dup partners (r2224=r37537/
  49758, r2228=r18382, r2231=r30513, r2234=r11371, r2241=r10856,
  r2244=r28963/39868, r2245=r13404, r2255=r27537/39956,
  r2260=r42089/55470, r2262=r34849, r2275=r17691), all unmeasured
  and unstaged as of the 1030Z census and the lane segments known
  to this session, so no node-exact reproduction obligation arises
  at this closeout. r2241 is a WIN-keyed dup (partner r10856) —
  flagged: a future partner measurement must reproduce its node
  count exactly (r1717 mechanism).

227th host kit published to main as
research/experiments/n11-class6203-segment-2221-2275-battery-two-hundred-twenty-seventh-host/
(71 files: README, MANIFEST-sha256, queue, 57 input, 7 output
[raw-gate-passes 2-part midpoint byte split, direct concatenation
reconstructs; per the 213th-kit 64KB lesson], 4 scripts). Host
ordinal re-checked immediately before push: the 226th host kit
(class 22637) was published 10:59-11:11Z by another session; no
227th+ existed; no competing class-6203 closeout claim on main.
Fetch-back verification: directory listings 2+1+57+7+4 = 71
files; MANIFEST-sha256 byte-exact vs local; results-gate-6203.csv,
verify-report-6203.txt, raw-k18cal.txt, raw-third.txt, both
raw-gate-passes parts, lane6203.log, all 4 scripts, README,
k18.input.csv, facts, queue.txt, r2241.input.csv all byte-exact
vs local kit.

Operational: two env resets killed the driver mid-run (~10:31Z,
~11:34Z); both recovered by resume-safe relaunch of the unchanged
driver (58 SKIP guards total; no pass was ever re-run after
completing). k18cal chain pins held at every launch (gate
88,0,15000000,2,2794769 x2; third prefix
third,k18cal,5,88,88,2,3206199,1825665).

Epistemic state unchanged: standard 11x11 empty board UNKNOWN; 19
roots, two-stone root {60,27}, third move {100,108}, S2, every
closure class UNKNOWN at all times; all rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only.

## Addendum 10 erratum: 227th kit MANIFEST regenerated (worklist entry removed)

Same session, ~12:2xZ: the initially published MANIFEST-sha256
pinned 71 files including `input/probe-worklist.csv`, but the
3.6MB worklist is deliberately NOT shipped in kits (213th/217th/
218th/219th/226th convention, stated in the kit README). The
manifest had been generated from a kit directory that still
contained the local worklist copy, so it pinned one file absent
from the published kit. Correction published: MANIFEST-sha256
regenerated without the worklist entry — 70 files pinned, all
present in the published kit; every other sha is unchanged (the
worklist sha 202992f5434aeeaa... remains re-derivable from any
lane, per the README). Fetch-back verified: 70 lines, byte-exact
vs local. No other kit file changed. Lesson recorded: before
generating a kit MANIFEST, remove the local probe-worklist.csv
copy from the kit input/ (or teach gen_manifest.py to exclude
it), then re-verify that every MANIFEST path exists in the
published set.

# n11 93rd host: class-5687 segment fully premeasured by third impl (44 rows, 39 LOSS + 5 WIN, all pairs node-identical) + duplicate-key row 580/628 LOSS; gate confirmation pending; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows below are
premeasure scratch pending gate confirmation; WIN-row
adjudication belongs to the chain owner (r423-end `c5054f33`
remains head of record until adoption). Node counts are df-pn
bookkeeping, not distance or depth claims.

## 0. Environment (audit-class host, third-impl channel only)

Same constraint class as the 89th/90th/91st hosts: direct network
403, no compilers (zig/gcc/clang), python3 + node only, GitHub
through the connector API alone. The zig gate could not be built,
so this session used the one measurement channel that does not
need a compiler: the pinned third_impl.js (k07 kit, sha256
`08ea958f...`, fetched byte-exact from main and sha-verified).
check.py/build.py not run (no full repo checkout, per convention).

Session incident (disclosure): a first attempt to run the
measurement driver as a detached background process was killed
between tool calls, and one 295s bash call timed out and wiped
the working directory (both are host-environment facts, recorded
here as lessons 1-2). All published numbers below were re-measured
from scratch after the wipe; the one row measured both before and
after the wipe (469: 4,158,933) reproduced exactly.

## 1. Calibration

k18 row `1152921504606848033:268435456` legal 88, run twice:
`third,k18cal,5,88,88,2,3206199,1825665,...,quads=95670,ttOverwrites=66792`
both times - byte-exact with the published k18 third calibration
(3,206,199 / 3,206,199, ttOv 66,792, result 2). Raw retained in
the kit (`output/calibration-k18.txt`).

## 2. Class-5687 premeasure: all 44 unmeasured rows (446..491 minus in-chain 451/489)

Queue = 91st-host kit `worklist-facts-446-703-r445end.csv`
(sha `42bc86fc...`) filtered to serving_class 5687,
in_chain_r445end = 0. Protocol: third_impl.js at cap 15M,
escalate to 30M on INDET; every resolved row run twice at the
resolving cap; **all 44 pairs node-identical** (all fields except
wallS). quads 95,670 throughout; legal derived = legal declared
on every row (worklist advisory matched 44/44).

**39 LOSS(2) + 5 WIN(1).** Full table in the kit
(`output/results-class5687-rows446-491.csv`); WIN rows:

- **483** = s5 `4035225403562917920:0` legal 86:
  15M INDET 15,000,001 -> **30M WIN(1) 18,260,792** clean,
  ttOv 14,066,488. Pair node-identical.
- **485** = s5 `4035506741100675104:0` legal 87:
  **15M WIN(1) 11,324,227** clean, ttOv 7,129,923.
- **486** = s5 `4035225266123964448:64` legal 91:
  **15M WIN(1) 13,817,675** clean, ttOv 9,623,371.
- **490** = s5 `5801199270006620160:128` legal 82:
  **15M WIN(1) 4,106,449** clean, ttOv 338,629.
- **491** = s5 `1189513251579232256:129` legal 86:
  **15M WIN(1) 7,765,865** clean, ttOv 3,571,969.

These are the first WIN scratches in the class-5687 lane
(441..445 were all LOSS). They are third-impl-only scratch:
gate confirmation is pending and adjudication belongs to the
chain owner. Largest row: 470 (LOSS(2) 18,798,398 @30M after
15M INDET). Escalation disclosure: only 470 and 483 were INDET
at 15M; both 15M INDET raws are retained in the kit.

## 3. Duplicate-key row 580 = 628 measured (one key, two worklist rows)

The 91st host flagged `1189231845321998368:0` (legal 82) as the
first actionable within-window duplicate: worklist row 580
(class 13758) and row 628 (class 14103) share the exact key.
Measured here: **LOSS(2) 2,511,005 @15M, pair node-identical**
(raw in kit `output/raw-row580.txt`). A single future gate run of
this key closes both rows.

## 4. Segment coverage after this premeasure (conditional, no status claim)

All 53 worklist rows of class 5687 (439..491) now have a
measurement on record: 439/440 in-chain LOSS, 451/489 in-chain WIN
(cross-class duplicates), 441..445 LOSS by the 88th host
(two-impl), 446..491 measured here (third-impl only). Conditional
on gate confirmation of the 44 new rows, the segment tally is
**46 LOSS / 7 WIN**. This is a measurement-order artifact, not a
class claim; the class status stays UNKNOWN and adoption belongs
to the chain owner.

## 5. Publication

Kit `research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/`
(README + output/results-class5687-rows446-491.csv `33acc990...`
+ output/raw-passA.txt `443183e7...` + output/raw-passB.txt
`fff37af1...` + output/raw-row580.txt `8a15a056...` +
output/calibration-k18.txt `77d82dc3...` + scripts/stream2.sh
`0ef0cefd...` + scen/queue5687.csv + scen/queue580.csv).
Every output file sha256-pinned in the README; fetch-back verified
after push.

## 6. Lessons

1. **Detached background processes do not survive between bash
   tool calls on this host class** (setsid nohup included): the
   measurement driver must run synchronously inside one call.
2. **A bash call that hits the tool timeout discards its own and
   earlier workspace writes** (the 295s timeout wiped the whole
   working directory mid-session): deadline-aware batching with
   conservative per-run rate estimates is mandatory, and the
   driver must check the deadline before every node run.
3. Pair comparison for third_impl raws must exclude wallS
   (field 9); whole-file cmp reports spurious mismatches.
4. The escalation ladder (15M -> 30M) reproduced the 88th-host
   pattern exactly: only a minority of rows need 30M, and the
   WIN rows are not the expensive ones (485/486/490/491 resolved
   at 15M; the two 30M rows are 470 LOSS and 483 WIN).

## 7. Next candidates

(a) A measurement host with the zig gate should confirm the 44
rows (expected gate nodes ~0.85x third on the k18/88th ratios;
470 and 483 will need 30M gate budgets) and adopt them into the
chain. (b) The duplicate key `1189231845321998368:0` closes
worklist rows 580 and 628 with a single gate run. (c) After
class 5687, the next untouched class in the window is 12643
(rows 492..544, 53 rows, unknown_now 53).

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending
scratch; WIN-row adjudication belongs to the chain owner;
nodes/wall_s are bookkeeping.

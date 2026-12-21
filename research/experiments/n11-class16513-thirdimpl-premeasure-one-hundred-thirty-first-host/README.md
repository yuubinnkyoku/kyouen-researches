# n11 class-16513 third-impl premeasure (131st host, 2026-12-05)

Frontier-segment premeasure of class 16513: all 53 worklist rows
651..703 measured by the pinned third_impl.js. Per the 100th-host
battery-kit description, class 16513 is the last completely
untouched class of the r528-end frontier window 529-703; this kit
closes the premeasure coverage of the whole worklist beyond the
r544-end frontier pin (rows 545-703: 545-597 by the 127th host,
598-650 by the 128th/129th hosts, 651-703 by this kit).

Verdicts: **44 WIN(1) + 7 LOSS(2) + 2 INDET at 30M** (rows 660 and
695, both runlimit:cap at 15M and 30M, unresolved by third-impl
premeasure). LOSS rows: 666, 670, 677, 683, 689, 691, 694. Every
resolved row was run twice at its resolving cap and **all 51 pairs
are node-identical** (all fields except wallS). Escalations 15M
INDET -> 30M on 20 rows; 18 resolved at 30M (all 18 WIN), 2
remained INDET. Largest row: 674 (WIN(1) 27,460,153 @30M).
Segment third-node sum over the 51 resolving passes: 615,806,496
(bookkeeping; the two capped 30M runs add 30,000,001 each, both
retained in `output/raw-indet-30m.txt`).

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a
class status, or claims a board outcome. All rows below are
premeasure scratch pending gate confirmation; WIN-row adjudication
belongs to the chain owner (r544-end `21f6bf7f...` remains the
ladder frontier pin until adoption). Node counts are df-pn-free
minimax bookkeeping, not distance or depth claims.

## 0. Environment (audit-class host, third-impl channel only)

Same constraint class as the 93rd/127th/128th/129th hosts: direct
network 403, no compilers (zig/gcc/clang), node v22.23.5 +
python3 only, GitHub through the connector API alone. The zig gate
could not be built, so this session used the pinned third_impl.js
(k07 kit, sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
recovered byte-exact from the local knowledge mount and
sha-verified against the published pin, unchanged since the 94th
host). check.py/build.py not run (no full repo checkout, per
convention).

Incident disclosure: this host is a fresh environment instance
after a mid-run sandbox reset that destroyed the local work
directory. All raws live in a knowledge-mounted kit directory and
survived the reset; the measurement driver was killed once at the
reset (~14:10Z, mid row 684) and relaunched at 14:14:43Z, resuming
cleanly at row 684 (the driver re-runs a row from scratch when its
completing pass is missing, so no partial raw was reused). The
published raws span both driver instances of this host.

Parallel-session disclosure: a second live session of the same
hourly lane was measuring the identical segment concurrently (its
driver identifies as a 129th-host continuation). It completed 33
of the 53 pairs (rows 651-684 minus 660) before its own deadline
and had not published at the time of this push. Its raws, plus the
raws of an earlier dead instance of that session (rows 651-683),
were cross-verified against this host's raws after completion:
**35/35 and 33/33 node-identical respectively (wallS excluded)** -
three independent environment instances converge node-exactly on
every shared row (see section 4).

## 1. Calibration

k18 row `1152921504606848033:268435456` legal 88: byte-exact with
the published k18 third calibration on every run
(3,206,199 / ttOv 66,792 / result 2). Run 4 times on this host
(twice before the queue, twice after the reset); the retained
post-queue pair in `output/calibration-k18.txt` is pair-identical
excluding wallS.

## 2. Queue and protocol

Queue derived independently from the published 100th-host battery
kit input manifest (`input/input-manifest-651-703.txt`, sha256
`fac5e466c9a0cb2334570592c8dc1e07d7a68ca2544b0a350d0a76a5e853d1d6`):
exactly rows 651..703, 53 rows, all serving_class 16513. Keys
cross-checked 53/53 against the 99th-host cross-host-audit kit
`frontier-inputs-529-703.csv` (sha256
`86adbc05ea771c008ba75282cf71ec804e6254bca8a83b4ea75f88af312ec4fc`,
lines 123..175; copy retained in `reference/`), and matching the
parallel session's independently derived queue 53/53. Protocol
identical to the 93rd/127th/128th hosts: third_impl.js at cap 15M,
escalate to 30M on INDET, every resolved row run twice at the
resolving cap, pair comparison on fields 1-8,10- (wallS excluded).
Driver `scripts/driver16513b.sh` (adapted from the 127th-host
driver line; deadline-checked before every node run, synchronous
in-call execution only, raws under `out/`). quads 95,670
throughout; legal derived = legal declared on every row (53/53,
worklist advisory matched). Queue file `scen/queue16513.csv`
(sha256
`c01b6fad35627fce692488d85da09b930426412e61031d58217e5953083fb4fd`).

## 3. Results (all class 16513, third-impl only, gate confirmation pending)

Full table in `output/results-class16513-rows651-703.csv` (sha256
`6586312ed8fe193c71d06333ce039ebe7a103fd3553ea71e94e86b14152cbfbc`).
Verdict split: 44 WIN(1) rows, 7 LOSS(2) rows:

- **666** = s5 legal 88: 15M LOSS(2) 1,543,412 clean.
- **670** = s5 legal 92: 15M LOSS(2) 9,966,447 clean.
- **677** = s5 legal 84: 15M LOSS(2) 6,126,057 clean.
- **683** = s5 legal 79: 15M LOSS(2) 2,443,083 clean.
- **689** = s5 legal 82: 15M LOSS(2) 2,750,775 clean.
- **691** = s5 legal 83: 15M LOSS(2) 2,917,108 clean.
- **694** = s5 legal 85: 15M LOSS(2) 2,819,123 clean.

Escalations (15M INDET -> 30M resolving, all WIN(1), all 20 15M
INDET raws retained in `output/raw-indet-15m.txt`): 656 (16,324,457),
657 (19,771,320), 658 (22,392,400), 662 (17,751,741), 663
(17,409,733), 665 (20,156,503), 667 (23,438,850), 669 (17,752,899),
671 (16,554,315), 673 (25,972,403), 674 (27,460,153), 678
(21,411,760), 679 (20,098,654), 684 (19,899,462), 685 (19,930,082),
690 (21,902,096), 693 (26,450,489), 697 (17,892,377).

Unresolved rows (INDET at both caps, status runlimit:cap, raws in
`output/raw-indet-30m.txt`):

- **660** = s5 `1153202980657299458:67108864` legal 94: 15M
  15,000,001 -> 30M 30,000,001, ttOv 25,805,687. Also INDET at
  30M on the parallel session's instance.
- **695** = s5 `1152921505680588802:67109120` legal 95: 15M
  15,000,001 -> 30M 30,000,001, ttOv 25,805,686.

These two rows are the segment's hard rows: they need gate runs
(df-pn) or higher third-impl caps; no verdict is claimed for them.

Structural observation (bookkeeping only): class 16513 is
WIN-heavy in third-impl scratch - 44 of 51 resolved rows WIN
(86%), against 3/53 for class 13758 (127th host) and 11/53 for
class 14103 (128th host), and all 18 cap-escalations resolved WIN.
No status follows from this until gate confirmation.

## 4. Cross-instance determinism (three instances)

This host's raws were compared field-by-field (wallS excluded)
against the two instances of the parallel live session:

- vs its live instance (rows 651-684 raws incl. the 660 30M
  INDET pass and the 684 escalation): **35/35 node-identical**.
- vs its dead earlier work-session instance (rows 651-683):
  **33/33 node-identical**.

Together with this host's own 51/51 within-host pair identity, the
segment now has three-instance node-exact convergence on every
row measured more than once. The parallel session's raws are not
republished here; if that session publishes its own kit later, the
pairing becomes a two-host replication in the 128th/129th sense.

## 5. Milestone and next steps

With this kit, every worklist row beyond the r544-end frontier
pin is now premeasured (rows 545-703, 159 rows, classes
13758/14103/16513). Remaining steps for the segment, in priority
order:

1. Gate confirmation (df-pn 4-pass) of the 51 resolved 16513
   rows, following the 93rd-host premeasure precedent; WIN-row
   adjudication belongs to the chain owner.
2. Rows 660 and 695: gate runs or third-impl caps above 30M.
3. Chain insertion of the premeasured segments 545-703 in row
   order, re-pinning the ladder frontier.

## Files

- `output/raw-passA.txt` - 73 lines: 51 resolving passes + 20 15M
  INDET + 2 30M INDET.
- `output/raw-passB.txt` - 51 lines: B passes of the resolved rows.
- `output/raw-indet-15m.txt` - 20 lines: 15M INDET raws (all
  escalated).
- `output/raw-indet-30m.txt` - 2 lines: 30M INDET raws (660, 695).
- `output/results-class16513-rows651-703.csv` - one line per row:
  `row,key,legal,cap,verdict,nodes,ttHits,ttOverwrites,pair`.
- `output/calibration-k18.txt` - post-queue k18 calibration pair.
- `scen/queue16513.csv` - `row,lo,hi,legal` per row (53 rows).
- `scen/input-manifest-651-703.txt` - copy of the 100th-host
  battery kit input manifest (per-file sha256 + s5 + lo/hi/legal).
- `scripts/driver16513b.sh` - the measurement driver.
- `scripts/assemble_and_verify.py` - assembly + pair + cross-check.
- `scripts/make_outputs.py` - raw consolidation + MANIFEST.
- `reference/frontier-inputs-16513-rows651-703.csv` - 99th-host
  cross-host-audit frontier inputs, lines 123-175 (copy).
- `MANIFEST-sha256` - sha256 over all files above.

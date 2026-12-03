# n11 95th host: class-5687 rows 465..470 six consecutive LOSS (r470 the first 30M-escalated gate in the lane, two-impl agree, third node-identical to the 93rd-host premeasure on all six) + extension pins r465-end..r470-end (7,687 data rows); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner (r423-end `c5054f33` remains head of record until
adoption). Node counts are df-pn bookkeeping, not distance or
depth claims.

## 0. Environment (measurement host)

Fresh sandbox; direct network 403, GitHub via the connector API
only. Toolchain rebuilt from published pins only: zig 0.13.0
tarball sha256 `d45312e6...` (binary + lib extracted from the
53rd-stage kit tarball, chmod +x; the knowledge-mount extracted
copy loses its exec bit), sources sha-verified on copy (root
`9193f5b6`, micro `5976935d`, quarantine `2e36d694`, third
`08ea958f`), build `zig c++ -std=c++20 -O2` via background +
poll. 2 CPUs; gate battery = 4 independent fresh-cold processes
in parallel, `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=<15M|30M>`; third
impl = node pair (r0/r1) with cap following the gate budget.

k18 calibration byte-exact vs published: csv `40a6aa78`, gate 4/4
node-exact legal 88 result 2 nodes 2,794,769 (wall 25), third
pair 3,206,199 / 3,206,199 node-identical clean, expansion
1,825,665, ttOverwrites 66,792, quads 95,670.

Before measuring, the insert/pin logic itself was validated on
this host: rebuilding r446-end..r464-end from the r445-end base
(`ae5ad88e`) plus the 18 published chain rows reproduced all 18
published extension pins byte-exact (`740f4172`..`62788b97`),
so the new pins below are produced by the same verified code path.

## 1. Measurements (all class 5687, all LOSS(2), all two-impl agree)

- 465 = s5 174343 `1189513253726715904:128` legal 84: gate
  3,243,372 4/4 node-exact @15M (wall 31) + third 3,717,285 /
  3,717,285 clean, expansion 2,097,271, ttOv 177,510.
  chain row `s5verdict,1189513253726715904,128,5,2,3243372`
- 466 = s5 177526 `1189513252652974080:128` legal 87: gate
  2,388,339 4/4 node-exact @15M (wall 22) + third 2,732,784 /
  2,732,784 clean, expansion 1,557,172, ttOv 15,494.
  chain row `s5verdict,1189513252652974080,128,5,2,2388339`
- 467 = s5 180596 `1189513252116103168:128` legal 89: gate
  2,497,922 4/4 node-exact @15M (wall 26-27) + third 2,854,558 /
  2,854,558 clean, expansion 1,652,507, ttOv 25,767.
  chain row `s5verdict,1189513252116103168,128,5,2,2497922`
- 468 = s5 183628 `4035295634868142112:0` legal 90: gate
  3,456,442 4/4 node-exact @15M (wall 33) + third 3,947,562 /
  3,947,562 clean, expansion 2,304,232, ttOv 269,934.
  chain row `s5verdict,4035295634868142112,0,5,2,3456442`
- 469 = s5 183679 `4035225266123964448:16` legal 85: gate
  3,619,324 4/4 node-exact @15M (wall 36) + third 4,158,933 /
  4,158,933 clean, expansion 2,309,680, ttOv 361,564.
  chain row `s5verdict,4035225266123964448,16,5,2,3619324`
- 470 = s5 186507 `4035225266123964456:0` legal 96: **first
  30M-escalated row of the lane** (the 93rd-host premeasure
  found it INDET at 15M and escalated): gate 16,026,237 4/4
  node-exact @30M (wall 174-175) + third 18,798,398 / 18,798,398
  clean @30M, expansion 9,576,445, ttOv 14,604,094.
  chain row `s5verdict,4035225266123964456,0,5,2,16026237`

All six keys were machine-verified absent at r464-end before
measurement (r464-end `62788b97`, 7,681 rows, byte-verified
against the 94th-host pin); all legal values cross-check against
the 94th-kit facts CSV on every row. Row 470 closed inside the
30M gate budget; the other five rows closed inside 15M.

**Cross-host corroboration (93rd host, commit `20b5315f`):** the
93rd-host premeasure third-impl results for rows 465..470 are
**node-identical to this host's third pair on every row**
(expansions 3,717,285 / 2,732,784 / 2,854,558 / 3,947,562 /
4,158,933 / 18,798,398 and ttOverwrites 177,510 / 15,494 /
25,767 / 269,934 / 361,564 / 14,604,094 all match exactly),
extending the two-host third-impl agreement to rows 446..470
(25 consecutive rows). This host adds the 4-pass gate battery
(two-impl agree), including the 30M escalation for row 470, and
the extension pins.

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); owner-pending)

Base r464-end `62788b97...` (7,681 rows, byte-verified against
the 94th-host third log):

- r465-end `50ba138d45f674f617780ffba466b95c1be7b622ff944137a79966ee13294c26`
  (7,682) - between `1189513251581329408,128` and `1189513255874199552,128`
- r466-end `d1eed2975d46389f74ca44551c98cb66c9e930fcb0f6acf810a2c86ec18cc50b`
  (7,683) - between `1189513251581329408,128` and `1189513253726715904,128`
- r467-end `98fa7b8367432c03da8d014698f2ea69cd3339d866ab258c86863fcdc75e768d`
  (7,684) - between `1189513251581329408,128` and `1189513252652974080,128`
- r468-end `57f3d6af7d0062ad86c28c3ea18a368e6f762f53efe1cb266a6c9587e428a7b7`
  (7,685) - between `4035260450630270976,0` and `4035295635002359808,0`
- r469-end `216a3b3df815db4b49951b1a05690cf5846df9c98c9de87d00bc67541c8e5cc6`
  (7,686) - between `4035225266123964448,8` and `4035225266123964449,0`
- r470-end `8f5e014086be9d87af3991b39d2bfd71a6d8747c662dec0d0d892fcd0d4caf61`
  (7,687 data rows + header = 7,688 lines) - between
  `4035225266123964452,0` and `4035225266123966496,0`

Rows 466 and 467 insert before 465's position (keys
`1189513252652974080` / `1189513252116103168` <
`1189513253726715904`); the published neighbour pairs are the
state at each insert.

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows 441..470 measured so far: **29 LOSS / 0
WIN** (441..445 five LOSS by the 88th host, 446..464 eighteen
LOSS by the 94th host, 465..470 six LOSS here; 439/440/451
skipped as already present). All other class tallies unchanged.
Total chain at r470-end: 7,687 data rows (7,688 lines with header).

## 4. Next candidates (worklist 202992f5, machine-verified at r464-end by the 94th host)

Frontier: **471 = s5 186565 `1189522047672254464:128` legal
95**, then 472..482, 484..488, 490, 491 (class 5687, 20 rows
left in the window after this batch). The 93rd-host premeasure
predicts 5 WIN rows in the remainder (483/485/486/490/491;
483 escalated to 30M there) - those are this host's
highest-priority gate targets as the ladder reaches them. 489
remains the only other in-chain row in the window (cross-class
duplicate, WIN 2,715,037).

## 5. Lessons

1. The 30M escalation path works end-to-end on this host: row
   470 gate 16,026,237 nodes 4/4 node-exact (wall 174-175 per
   process, 4 processes on 2 CPUs), third pair 18,798,398
   node-identical clean @30M cap. The third/gate node ratio at
   the 30M scale (1.173) matches the 15M band (1.13-1.17), so
   gate budget planning can continue to use third x 0.86.
2. The insert/pin code path was pre-validated by reproducing all
   18 published 94th-host pins from the base + published rows
   before trusting any new pin (0 FAIL).

Correction (republished 2026-12-03 with this host's third
log): the title and tally originally printed the r470-end line
count (7,688) where the repo convention is data rows; the correct
value is 7,687 data rows (7,688 lines with header). Section 2
entries were already data-row counts. All pins and sha256 values
are unchanged and remain byte-verified.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

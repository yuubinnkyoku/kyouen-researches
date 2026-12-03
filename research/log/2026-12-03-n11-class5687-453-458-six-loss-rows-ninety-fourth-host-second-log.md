# n11 94th host second log: class-5687 rows 453..458 six consecutive LOSS (all gate-decisive @15M, two-impl agree, third node-identical to the 93rd-host premeasure on every row) + extension pins r453-end..r458-end (7,675 rows); 11x11 UNKNOWN (2026-12-03)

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

Same host, toolchain and k18 calibration as the first log
(commit `5aad9665`); the r452-end base pin `fb84de4d...` is the
state published by this host's first log and byte-verified there
against the 91st-kit ladder.

## 1. Measurements (all class 5687, all LOSS(2), all gate-decisive @15M, two-impl agree)

- 453 = s5 148301 `1189513251581329408:128` legal 91: gate
  3,964,815 4/4 node-exact (wall 36-37) + third 4,562,685 /
  4,562,685 clean, expansion 2,547,870, ttOv 602,935.
  chain row `s5verdict,1189513251581329408,128,5,2,3964815`
- 454 = s5 152482 `4035225266123968544:0` legal 86: gate
  2,763,935 4/4 node-exact (wall 27) + third 3,149,090 /
  3,149,090 clean, expansion 1,820,750, ttOv 54,794.
  chain row `s5verdict,4035225266123968544,0,5,2,2763935`
- 455 = s5 152540 `1189513251580280832:128` legal 89: gate
  2,595,999 4/4 node-exact (wall 25) + third 2,982,813 /
  2,982,813 clean, expansion 1,660,077, ttOv 34,871.
  chain row `s5verdict,1189513251580280832,128,5,2,2595999`
- 456 = s5 156765 `4035225266132353056:0` legal 88: gate
  2,215,873 4/4 node-exact (wall 21) + third 2,537,905 /
  2,537,905 clean, expansion 1,441,899, ttOv 9,048.
  chain row `s5verdict,4035225266132353056,0,5,2,2215873`
- 457 = s5 156816 `1189513251579756544:128` legal 88: gate
  4,542,921 4/4 node-exact (wall 40) + third 5,241,608 /
  5,241,608 clean, expansion 2,904,622, ttOv 1,120,155.
  chain row `s5verdict,1189513251579756544,128,5,2,4542921`
- 458 = s5 160950 `4035225283303833632:0` legal 95: gate
  5,983,859 4/4 node-exact (wall 62) + third 7,010,663 /
  7,010,663 clean, expansion 3,714,269, ttOv 2,818,896.
  chain row `s5verdict,4035225283303833632,0,5,2,5983859`

All six keys were machine-verified absent at r452-end before
measurement. No budget escalation was needed (max gate nodes
5,983,859, max third nodes 7,010,663, both inside 15M).

**Cross-host corroboration:** the parallel 93rd-host premeasure
(commit `20b5315f`, third impl only, gate confirmation pending)
reports identical third-impl expansions and ttOverwrites for all
six rows (4,562,685/602,935; 3,149,090/54,794; 2,982,813/34,871;
2,537,905/9,048; 5,241,608/1,120,155; 7,010,663/2,818,896) - this
host's gate battery supplies the missing gate confirmation, so
rows 453..458 are now two-host, two-implementation confirmed.

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); whole-file sortedness + key uniqueness re-verified before and after every insert; owner-pending)

Base r452-end `fb84de4dbd9f441b84e477e0a35d4c8d3dcbfe3316e24d75f87134d6679b3a96`
(7,669 rows, published in this host's first log):

- r453-end `127074653a68f6c921ca37a0d7d82643a916f2dce950cfd62b28cc6b960cf099`
  (7,670) - between `1189513251580280832,536870912` and `1190076201533702144,536870912`
- r454-end `56e0f10711a548193a793ec9891ae95e5fe8e64e8af2c41ea12c8da4d2f79dc7`
  (7,671) - between `4035225266123966496,0` and `4035225266128158752,0`
- r455-end `acbeef62125d071e287fa03d2c3a7cf7b83030e0aeaddc7b811768152040e729`
  (7,672) - between `1189513251579233280,128` and `1189513251580280832,536870912`
- r456-end `0705d84aa1b4f7e2ab65ec4cccf74f43917b1d31855a3f8b7d8c42b54ab2b5f3`
  (7,673) - between `4035225266128158752,0` and `4035225266258182144,4`
- r457-end `6ce0b6fe78208732702b04d1d58fabe6ec3f4880a9775130dd13c7991d5ed0e1`
  (7,674) - between `1189513251579233280,128` and `1189513251580280832,128`
- r458-end `a786c4eadaece6503fdab7bf4954f88594d07587003c8c19e0fb35f38efe36c6`
  (7,675)

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows 441..458 measured so far: **17 LOSS / 0 WIN**
(441..445 by the 88th host, 446..452 and 453..458 by this host;
439/440/451 skipped as already present). Total chain at r458-end:
7,675 rows (7,233 LOSS / 442 WIN by chain encoding). The
93rd-host premeasure projects the remaining class-5687 segment
rows 459..491 as 28 LOSS + 5 WIN (483/485/486/490/491, third
impl only, gate confirmation pending; 470 and 483 escalated to
30M there) - those five WIN rows are the highest-priority gate
targets for the next measurement hosts.

## 4. Next candidates (worklist 202992f5, machine-verified at r458-end)

Frontier: **459 = s5 161008 `1189513251579494400:128` legal 93**,
then 460 = s5 165047 `4035260450496053280:0` legal 89, 461 = s5
165116 `4035225266123964448:8` legal 90, 462 = s5 170680
`4035225266123964452:0` legal 91, 463 = s5 170729
`1189513255874199552:128` legal 95, 464 = s5 174287
`4035225266123972640:0` legal 91 (all class 5687, all keys
absent at r458-end). Class 5687 rows left in the 446..703
window: 32.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

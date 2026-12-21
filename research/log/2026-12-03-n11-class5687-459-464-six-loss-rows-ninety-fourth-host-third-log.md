# n11 94th host third log: class-5687 rows 459..464 six consecutive LOSS (all gate-decisive @15M, two-impl agree, third node-identical to the 93rd-host premeasure on every row) + extension pins r459-end..r464-end (7,681 rows); 11x11 UNKNOWN (2026-12-03)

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

Same host, toolchain and k18 calibration as the first two logs
(commits `5aad9665`, `22386c6f`); the r458-end base pin
`a786c4ea...` is the state published in this host's second log.

## 1. Measurements (all class 5687, all LOSS(2), all gate-decisive @15M, two-impl agree)

- 459 = s5 161008 `1189513251579494400:128` legal 93: gate
  2,953,614 4/4 node-exact (wall 30) + third 3,391,773 /
  3,391,773 clean, expansion 1,928,813, ttOv 101,243.
  chain row `s5verdict,1189513251579494400,128,5,2,2953614`
- 460 = s5 165047 `4035260450496053280:0` legal 89: gate
  2,909,794 4/4 node-exact (wall 28) + third 3,323,024 /
  3,323,024 clean, expansion 1,893,262, ttOv 88,126.
  chain row `s5verdict,4035260450496053280,0,5,2,2909794`
- 461 = s5 165116 `4035225266123964448:8` legal 90: gate
  2,316,852 4/4 node-exact (wall 21) + third 2,648,971 /
  2,648,971 clean, expansion 1,503,732, ttOv 14,640.
  chain row `s5verdict,4035225266123964448,8,5,2,2316852`
- 462 = s5 170680 `4035225266123964452:0` legal 91: gate
  2,792,141 4/4 node-exact (wall 25) + third 3,203,000 /
  3,203,000 clean, expansion 1,802,275, ttOv 61,810.
  chain row `s5verdict,4035225266123964452,0,5,2,2792141`
- 463 = s5 170729 `1189513255874199552:128` legal 95: gate
  4,349,741 4/4 node-exact (wall 42) + third 5,168,210 /
  5,168,210 clean, expansion 2,813,085, ttOv 1,064,138.
  chain row `s5verdict,1189513255874199552,128,5,2,4349741`
- 464 = s5 174287 `4035225266123972640:0` legal 91: gate
  3,052,345 4/4 node-exact (wall 30) + third 3,488,829 /
  3,488,829 clean, expansion 2,010,498, ttOv 117,096.
  chain row `s5verdict,4035225266123972640,0,5,2,3052345`

All six keys were machine-verified absent at r458-end before
measurement. No budget escalation was needed (max gate nodes
4,349,741, max third nodes 5,168,210, both inside 15M).

**Cross-host corroboration:** the parallel 93rd-host premeasure
(commit `20b5315f`, third impl only, gate confirmation pending)
reports identical third-impl expansions and ttOverwrites for all
six rows (3,391,773/101,243; 3,323,024/88,126; 2,648,971/14,640;
3,203,000/61,810; 5,168,210/1,064,138; 3,488,829/117,096) - with
this batch, rows 446..464 (18 rows) are all two-host,
two-implementation confirmed.

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); whole-file sortedness + key uniqueness re-verified before and after every insert; owner-pending)

Base r458-end `a786c4eadaece6503fdab7bf4954f88594d07587003c8c19e0fb35f38efe36c6`
(7,675 rows, published in this host's second log):

- r459-end `c940c2c4016212573ba0acdb28ec56de3d1f1ab5fd49b417d2bf07f7682f8d14`
  (7,676) - between `1189513251579233280,128` and `1189513251579756544,128`
- r460-end `482461cb11ea833e98155307b43cc2d25a8a2afd76d49e445f9b2d46eb8b3d0b`
  (7,677) - between `4035242858444226560,0` and `4035260450630270976,0`
- r461-end `a2edc4d2582c44c73e5fb17487e40d05e2f5422d522210c1fc444783d6db923c`
  (7,678) - between `4035225266123964448,4` and `4035225266123964449,0`
- r462-end `08ff08a818dd5ae24f30ce4547c35c7655bbf7a03e097c9260646199458b0648`
  (7,679) - between `4035225266123964450,0` and `4035225266123966496,0`
- r463-end `57c57673d7aa2625142e80fb1cbd230432257f9d770144f8008d37476e198bac`
  (7,680) - between `1189513251581329408,128` and `1190076201533702144,536870912`
- r464-end `62788b9700985fd7b835e2014d12806f90fc9b149d1ca7702ddc66404118de8d`
  (7,681)

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows 441..464 measured so far: **23 LOSS / 0 WIN**
(441..445 by the 88th host; 446..452, 453..458, 459..464 by this
host; 439/440/451 skipped as already present). Total chain at
r464-end: 7,681 rows (7,239 LOSS / 442 WIN by chain encoding). The
93rd-host premeasure projects the remaining class-5687 segment
rows 465..491 as 23 LOSS + 5 WIN (483/485/486/490/491, third impl
only, gate confirmation pending; 470 and 483 escalated to 30M
there) - those five WIN rows are the highest-priority gate targets
for the next measurement hosts.

## 4. Next candidates (worklist 202992f5, machine-verified at r464-end)

Frontier: **465 = s5 174343 `1189513253726715904:128` legal 84**,
then 466 = s5 177526 `1189513252652974080:128` legal 87, 467 = s5
180596 `1189513252116103168:128` legal 89, 468 = s5 183628
`4035295634868142112:0` legal 90, 469 = s5 183679
`4035225266123964448:16` legal 85, 470 = s5 186507
`4035225266123964456:0` legal 96 (all class 5687, all keys
absent at r464-end; the 93rd premeasure reports 470 as the first
row in the remainder that needed a 30M third cap). Class 5687
rows left in the 446..703 window: 26.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

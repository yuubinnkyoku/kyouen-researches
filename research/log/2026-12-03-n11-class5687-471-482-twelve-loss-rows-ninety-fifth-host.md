# n11 95th host second log: class-5687 rows 471..482 twelve consecutive LOSS (all gate-decisive @15M, two-impl agree, third node-identical to the 93rd-host premeasure on all twelve) + extension pins r471-end..r482-end (7,699 data rows); frontier 483 (the first premeasured WIN candidate, 30M); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner (r423-end `c5054f33`
remains head of record until adoption). Node counts are df-pn
bookkeeping, not distance or depth claims.

Environment, k18 calibration, and the insert/pin pre-validation
are as in the first 95th-host log (same session, same toolchain
pins; the 18-pin pre-validation of the insert code path).

## 1. Measurements (all class 5687, all LOSS(2), all gate-decisive @15M, two-impl agree)

- 471 = s5 186565 `1189522047672254464:128` legal 95: gate
  4,279,959 4/4 node-exact (wall 48) + third 4,968,460 /
  4,968,460 clean, expansion 2,687,815, ttOv 904,562.
  chain row `s5verdict,1189522047672254464,128,5,2,4279959`
- 472 = s5 189331 `4035225266123980832:0` legal 93: gate
  3,459,931 4/4 node-exact (wall 32-36) + third 3,979,722 /
  3,979,722 clean, expansion 2,228,165, ttOv 284,107.
  chain row `s5verdict,4035225266123980832,0,5,2,3459931`
- 473 = s5 189376 `1189517649625743360:128` legal 95: gate
  5,460,597 4/4 node-exact (wall 58) + third 6,371,104 /
  6,371,104 clean, expansion 3,444,253, ttOv 2,186,226.
  chain row `s5verdict,1189517649625743360,128,5,2,5460597`
- 474 = s5 192016 `1189515450602487808:128` legal 87: gate
  2,186,491 4/4 node-exact (wall 21) + third 2,477,539 /
  2,477,539 clean, expansion 1,461,013, ttOv 7,077.
  chain row `s5verdict,1189515450602487808,128,5,2,2186491`
- 475 = s5 194369 `1189514351090860032:128` legal 87: gate
  3,264,975 4/4 node-exact (wall 32-33) + third 3,739,159 /
  3,739,159 clean, expansion 2,105,466, ttOv 190,529.
  chain row `s5verdict,1189514351090860032,128,5,2,3264975`
- 476 = s5 196568 `4035366003612319776:0` legal 85: gate
  5,102,692 4/4 node-exact (wall 51) + third 5,931,713 /
  5,931,713 clean, expansion 3,366,164, ttOv 1,762,332.
  chain row `s5verdict,4035366003612319776,0,5,2,5102692`
- 477 = s5 196630 `4035225266123964448:32` legal 77: gate
  1,945,254 4/4 node-exact (wall 19) + third 2,212,376 /
  2,212,376 clean, expansion 1,293,981, ttOv 2,941.
  chain row `s5verdict,4035225266123964448,32,5,2,1945254`
- 478 = s5 199745 `1207527650088714240:128` legal 91: gate
  2,946,936 4/4 node-exact (wall 29-30) + third 3,379,317 /
  3,379,317 clean, expansion 1,923,146, ttOv 97,971.
  chain row `s5verdict,1207527650088714240,128,5,2,2946936`
- 479 = s5 201667 `4035225266123997216:0` legal 84: gate
  2,748,690 4/4 node-exact (wall 26) + third 3,150,207 /
  3,150,207 clean, expansion 1,772,775, ttOv 55,409.
  chain row `s5verdict,4035225266123997216,0,5,2,2748690`
- 480 = s5 201700 `1198520450833973248:128` legal 91: gate
  4,895,153 4/4 node-exact (wall 50) + third 5,680,723 /
  5,680,723 clean, expansion 3,077,373, ttOv 1,523,607.
  chain row `s5verdict,1198520450833973248,128,5,2,4895153`
- 481 = s5 203556 `4035225266191073312:0` legal 86: gate
  2,010,485 4/4 node-exact (wall 19) + third 2,299,404 /
  2,299,404 clean, expansion 1,310,629, ttOv 3,629.
  chain row `s5verdict,4035225266191073312,0,5,2,2010485`
- 482 = s5 203586 `1194016851206602752:128` legal 88: gate
  8,109,240 4/4 node-exact (wall 85) + third 9,391,240 /
  9,391,240 clean, expansion 5,085,122, ttOv 5,196,942.
  chain row `s5verdict,1194016851206602752,128,5,2,8109240`

All twelve keys were machine-verified absent at r470-end before
measurement; all legal values cross-check against the 94th-kit
facts CSV on every row. All twelve closed inside the 15M gate
budget (max gate nodes 8,109,240).

**Cross-host corroboration (93rd host, commit `20b5315f`):** the
premeasure third-impl results for rows 471..482 are
**node-identical to this host's third pair on every row**
(expansions 4,968,460 / 3,979,722 / 6,371,104 / 2,477,539 /
3,739,159 / 5,931,713 / 2,212,376 / 3,379,317 / 3,150,207 /
5,680,723 / 2,299,404 / 9,391,240 and ttOverwrites 904,562 /
284,107 / 2,186,226 / 7,077 / 190,529 / 1,762,332 / 2,941 /
97,971 / 55,409 / 1,523,607 / 3,629 / 5,196,942 all match
exactly), extending the two-host third-impl agreement to rows
446..482 (37 consecutive rows).

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); owner-pending)

Base r470-end `8f5e014086be9d87af3991b39d2bfd71a6d8747c662dec0d0d892fcd0d4caf61`
(7,687 data rows, from the first 95th-host log):

- r471-end `4fc71099fa6e5beb8019aadde903607fc4ffce172e064a249ab49c38ddb9d0b2`
  (7,688) - between `1189513255874199552,128` and `1190076201533702144,536870912`
- r472-end `35139c73cb6e5fe3e659ff0e07939c044ac603d82d5fff01e8b299a6c76347cb`
  (7,689) - between `4035225266123972640,0` and `4035225266128158752,0`
- r473-end `379fcc49afaa783016a6b27f05bcd1dc8c4bf4eeb3c4dc38b564fb51691a40b6`
  (7,690) - between `1189513255874199552,128` and `1189522047672254464,128`
- r474-end `260f577bd9d9cfe1efea9a8010942b1180644e163dd50c8b1fe494cb22d227ea`
  (7,691) - between `1189513255874199552,128` and `1189517649625743360,128`
- r475-end `35065450533805fb3bb31dfcc8786a5bd0de725a033e10e6d6d9917ac56741a4`
  (7,692) - between `1189513255874199552,128` and `1189515450602487808,128`
- r476-end `0caf362815059719733ae4989b1f9ee53fde7a3f41e01d4813fac9baf8cdfc51`
  (7,693) - between `4035295635002359808,0` and `4035788216077385728,4`
- r477-end `8b90a1050a8e8740065296df55e5f9bda54c7e9d25dad201ca50df5a55255f25`
  (7,694) - between `4035225266123964448,16` and `4035225266123964449,0`
- r478-end `153f9d6b6b0c75e48e2cf213cfd57c40cf0f9b74c9e64cc4e5041fdde304d81a`
  (7,695) - between `1206964975013199872,262144` and `1224979098644774913,262145`
- r479-end `e790f46ceab160d2dab908b4649a8c89e55f335feea66d51ab092afdee47bc44`
  (7,696) - between `4035225266123980832,0` and `4035225266128158752,0`
- r480-end `208087108660e97236f82995b1dac0aa176e073ae79f11fe2de488a9952ed336`
  (7,697) - between `1197957775758458880,262144` and `1206964700135292929,70368744177664`
- r481-end `219690fb93d173c2dadc027d6ac6c98b76e8f94f306e4438c1303cbb1512fbab`
  (7,698) - between `4035225266132353056,0` and `4035225266258182144,4`
- r482-end `7915b736e83c726a5ef23a5f17bc60b2cf7eaafee39d5560ee4890a8ec84fdd5`
  (7,699) - between `1193454176131088384,262144` and `1194087219950780416,0`

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows 441..482 measured so far: **41 LOSS / 0
WIN** (441..445 by the 88th host, 446..464 by the 94th host,
465..482 by this host; 439/440/451 skipped as already present).
All other class tallies unchanged. Total chain at r482-end:
7,699 data rows (7,700 lines with header).

## 4. Frontier (machine-verified at r482-end)

**483 = s5 205246 `4035225403562917920:0` legal 86** - the
first of the five premeasured WIN candidates
(483/485/486/490/491). The 93rd-host premeasure found it WIN(1)
at the 30M third cap (18,260,792 expansions, ttOv 14,066,488),
so this host runs it with a 30M gate budget. Then 484..488,
490, 491 (7 more rows, of which 485/486/490/491 are the
remaining WIN candidates at 15M). 489 remains the only other
in-chain row in the window (cross-class duplicate, WIN
2,715,037).

Correction (republished 2026-12-03 with this host's third
log): the base reference, the pin-list parentheticals, and the
tally originally printed line counts (data rows + 1); the correct
values are 7,687 data rows at r470-end (base) and 7,688..7,699
data rows at r471-end..r482-end (7,699 at r482-end, 7,700 lines
with header). All pins and sha256 values are unchanged and remain
byte-verified.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s
are bookkeeping.

# n11 95th host third log: class-5687 rows 483..491 - all five premeasured WIN candidates gate-confirmed WIN(1) (483 at 30M, the lane's first gate-decisive WIN rows; 484/487/488 LOSS; two-impl agree on all eight; third node-identical to the 93rd-host premeasure) + extension pins r483-end..r491-end (7,707 data rows); class-5687 window segment complete, frontier 492; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner (r423-end `c5054f33` remains head of record until
adoption). Node counts are df-pn bookkeeping, not distance or
depth claims. A WIN verdict for an s5 worklist row is a property
of that row under the two-implementation measurement battery; it
is NOT a claim that any closure class, root, or the empty board is
solved.

Environment, k18 calibration, and the insert/pin pre-validation
are as in the first 95th-host log (same session, same toolchain
pins). Base for this batch: r482-end `7915b736...` (7,699 data
rows, published in this host's second log).

## 1. Measurements (all class 5687; five WIN(1), three LOSS(2); all two-impl agree)

- 483 = s5 205246 `4035225403562917920:0` legal 86: **WIN(1)**,
  30M-escalated (the 93rd premeasure found it INDET at 15M):
  gate 15,364,096 4/4 node-exact @30M (wall 168-171) + third
  18,260,792 / 18,260,792 clean @30M, expansion 9,811,295, ttOv
  14,066,488.
  chain row `s5verdict,4035225403562917920,0,5,1,15364096`
- 484 = s5 205287 `1191765051392917504:128` legal 89: gate
  4,271,841 4/4 node-exact @15M (wall 42-43) + third 4,926,480 /
  4,926,480 clean, expansion 2,742,564, ttOv 868,506.
  chain row `s5verdict,1191765051392917504,128,5,2,4271841`
- 485 = s5 206876 `4035506741100675104:0` legal 87: **WIN(1)**:
  gate 9,603,703 4/4 node-exact @15M (wall 101-102) + third
  11,324,227 / 11,324,227 clean, expansion 6,188,547, ttOv
  7,129,923.
  chain row `s5verdict,4035506741100675104,0,5,1,9603703`
- 486 = s5 206962 `4035225266123964448:64` legal 91: **WIN(1)**:
  gate 11,718,565 4/4 node-exact @15M (wall 126-128) + third
  13,817,675 / 13,817,675 clean, expansion 7,343,278, ttOv
  9,623,371.
  chain row `s5verdict,4035225266123964448,64,5,1,11718565`
- 487 = s5 208501 `4035225266124029984:0` legal 88: gate
  4,064,038 4/4 node-exact @15M (wall 44) + third 4,710,499 /
  4,710,499 clean, expansion 2,622,891, ttOv 712,087.
  chain row `s5verdict,4035225266124029984,0,5,2,4064038`
- 488 = s5 208553 `4035225541001871392:0` legal 84: gate
  3,739,873 4/4 node-exact @15M (wall 38) + third 4,314,024 /
  4,314,024 clean, expansion 2,467,746, ttOv 447,430.
  chain row `s5verdict,4035225541001871392,0,5,2,3739873`
- 489 = s5 209583 `3495356260792926208:128` legal 80: skip,
  in-chain WIN 2,715,037 (cross-class duplicate measured in the
  5830 lane; re-verified at r488-end before the r490 insert).
- 490 = s5 209642 `5801199270006620160:128` legal 82: **WIN(1)**:
  gate 3,556,320 4/4 node-exact @15M (wall 36-37) + third
  4,106,449 / 4,106,449 clean, expansion 2,268,457, ttOv
  338,629.
  chain row `s5verdict,5801199270006620160,128,5,1,3556320`
- 491 = s5 209643 `1189513251579232256:129` legal 86: **WIN(1)**:
  gate 6,661,476 4/4 node-exact @15M (wall 71-72) + third
  7,765,865 / 7,765,865 clean, expansion 4,291,619, ttOv
  3,571,969.
  chain row `s5verdict,1189513251579232256,129,5,1,6661476`

All eight keys were machine-verified absent at r482-end before
measurement; all legal values cross-check against the 94th-kit
facts CSV on every row. Row 483 closed inside the 30M gate
budget; the other seven rows closed inside 15M.

**Cross-host corroboration (93rd host, commit `20b5315f`):** the
premeasure third-impl results for rows 483..491 are
**node-identical to this host's third pair on every row**
(expansions 18,260,792 / 4,926,480 / 11,324,227 / 13,817,675 /
4,710,499 / 4,314,024 / 4,106,449 / 7,765,865 and ttOverwrites
14,066,488 / 868,506 / 7,129,923 / 9,623,371 / 712,087 / 447,430
/ 338,629 / 3,571,969 all match exactly). The premeasure's five
WIN predictions (483/485/486/490/491) are **all confirmed WIN by
the 4-pass gate battery** - the 93rd-host premeasure segment
446..491 is now fully gate-confirmed, with third-impl
node-identity on all 46 rows (446..491) across two hosts and two
implementations.

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); owner-pending)

Base r482-end `7915b736e83c726a5ef23a5f17bc60b2cf7eaafee39d5560ee4890a8ec84fdd5`
(7,699 data rows, from this host's second log):

- r483-end `15ac43855137287d5e05cce01735bf7da868df138b41b5ccd7617126066530c5`
  (7,700) - between `4035225300617920512,0` and `4035225541136089088,0`
- r484-end `9fda17b84a4fc9b6fe29cfa021709efbed0204c0f07a4adfd8cf7c8808627be3`
  (7,701) - between `1191342839062069248,0` and `1193453901257375744,16777216`
- r485-end `ddb859dba77d716a291e5031268f65b72239a3677411a477a19c7808427b6d9f`
  (7,702) - between `4035366003612319776,0` and `4035788216077385728,4`
- r486-end `09dd0a565af9b88801edd0565ed50c703679a3bce1bec32e5c9e96ba5945186f`
  (7,703) - between `4035225266123964448,32` and `4035225266123964449,0`
- r487-end `f5f0c310fcf970e72fb6fbcb6b28693c09e50e8334cb5810fe9b7ee64f36bcca`
  (7,704) - between `4035225266123997216,0` and `4035225266128158752,0`
- r488-end `72ce3d9a0cd03c3c6c740b48f450953d38cd7a4940d26bf13a92706cf9e6a688`
  (7,705) - between `4035225403562917920,0` and `4035225541136089088,0`
- r490-end `bf359cafe237ce0334c59ef504446d3bed43491850d8aa84316f85d6c41a0ace`
  (7,706) - between `5800636594931105792,262144` and `5836665117089005568,0`
- r491-end `81f3592c2da0536e3e8d33faf2ca3a5d4e7be7d5dc709c8400b03138efae7872`
  (7,707 data rows; 7,708 lines with header) - between
  `1189231776736739360,0` and `1189513251579232384,128`

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows 441..491 (the whole in-window segment):
**44 LOSS / 5 WIN** (441..445 by the 88th host, 446..464 by the
94th host, 465..491 by this host; 439/440/451/489 skipped as
already present). The five WIN rows are 483, 485, 486, 490, 491 -
exactly the set the 93rd-host premeasure predicted. All other
class tallies unchanged. Total chain at r491-end: 7,707 data rows
(7,260 LOSS / 447 WIN by chain encoding).

## 4. Frontier (machine-verified at r491-end; kit facts CSV)

**492 = s5 23431 `1152921504741064816:0` legal 82 (class
12643)**. The 492..703 window holds 212 rows, all untouched:
classes 12643 (492..544), 13758 (545..597), 14103 (598..650),
16513 (651..703), 53 rows each, in-chain 0 at r491-end.
Within-window duplicate key (from the 92nd-host structure
analysis): `1189231845321998368:0` at rows 580 (class 13758) and
628 (class 14103) - one measurement of row 580 closes row 628 as
well. The 93rd-host premeasure already measured row 580 by third
impl only (LOSS 2,511,005); gate confirmation is a candidate for
the next measurement host.

## 5. Publication

Kit `research/experiments/n11-r491-end-chain-extension-kit-ninety-fifth-host/`
(README + scen/chain-r491-end-extension-rows.json `989ec457...` +
scen/extension-pins.json `4e18f1e4...` +
output/worklist-facts-492-703-r491end.csv `33adf009...` +
reaudit/scripts/replay-r491-end-ninetyfifth.py `50f404c5...`).
The replay script rebuilds the ladder from published bytes (k20
head + 55th increment + 90th increment + 91st extension + 94th
kit + the 94th-host second/third log chain rows + this kit),
verifying every state pin from r434-end to r491-end, the r489
skip claim, and this kit's facts CSV in one pass. On this host a
partial replay from the r445-end base (18 published 94th rows +
this kit's 26 rows) reproduced all 44 pins byte-exact and the
facts CSV before pushing.

## 6. Lessons

1. The five premeasured WIN candidates were all confirmed by the
   gate battery with zero surprises (verdict, node counts, and
   30M-escalation predictions all exact) - the third-impl
   premeasure + gate-confirmation division of labour between
   parallel hosts is now validated end-to-end on a 46-row
   segment.
2. Hand-transcribing pins into a log produced a one-row shift
   (caught before publication, fixed by regenerating the pin
   list from the authoritative pins file); the 92nd-host lesson
   "never re-transcribe pins by hand" is reconfirmed.
3. Row-count bookkeeping error (corrected in this publication):
   the host's pins file records line counts (data rows + header),
   while the repo convention (94th host) records data rows. The
   first log's title/tally and the second log's base reference,
   pin-list parentheticals, and tally therefore carried an
   off-by-one (e.g. "7,688/7,700 rows" where 7,687/7,699 data
   rows is correct). All pins and sha256 values were unaffected
   and remain byte-verified; both earlier logs are republished
   corrected in the same push as this log. Lesson: derive
   published row counts from `wc -l` minus header at generation
   time, never from the pins file's convenience counter.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

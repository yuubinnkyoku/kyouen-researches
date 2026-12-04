# n11 97th host third log: class-12643 rows 520..528 all nine LOSS(2) gate-confirmed (4/4 node-exact @15M, two-impl agree, third node-identical to the recovered premeasure pairs) + extension pins r520-end..r528-end; frontier advances 520 -> 529; r528-end = 7,744 rows; 11x11 UNKNOWN (2026-12-04)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping, not distance or
depth claims.

## 0. Environment (same session as this host's first two logs)

Same toolchain pins as this host's 13758 gate kit earlier today
(zig 0.13.0 tarball `d45312e6`, tenthcost-kit gate sources root
`9193f5b6` / micro `5976935d` / quarantine `2e36d694`, third impl
`08ea958f`, k18 calibration byte-exact: gate 4/4 nodes 2,794,769,
third pair 3,206,199 / 1,825,665 / ttOv 66,792). Gate battery = 4
independent fresh-cold processes @15M; third impl = node pair
(r0/r1) @15M.

## 1. Measurements (all class 12643, all LOSS(2), all gate-decisive @15M, two-impl agree)

- 520 = s5 432069 `1188967895959339008:4` legal 91: gate
  9,046,833 4/4 node-exact (wall 88-96) + third pair 10,567,310 /
  10,567,310 clean, expansion 5,676,393, ttOv 6,373,006.
  chain row `s5verdict,1188967895959339008,4,5,2,9046833`
- 521 = s5 432070 `1188967893811855872:4` legal 96: gate
  8,175,733 4/4 node-exact (wall 82-83) + third pair 9,650,609 /
  9,650,609 clean, expansion 5,027,361, ttOv 5,456,306.
  chain row `s5verdict,1188967893811855872,4,5,2,8175733`
- 522 = s5 432071 `1188972291858366464:4` legal 93: gate
  4,263,602 4/4 node-exact (wall 39) + third pair 4,915,606 /
  4,915,606 clean, expansion 2,746,552, ttOv 860,692.
  chain row `s5verdict,1188972291858366464,4,5,2,4263602`
- 523 = s5 432072 `1152921504611041392:0` legal 93: gate
  3,546,727 4/4 node-exact (wall 32-33) + third pair 4,080,375 /
  4,080,375 clean, expansion 2,278,252, ttOv 339,186.
  chain row `s5verdict,1152921504611041392,0,5,2,3546727`
- 524 = s5 432073 `1152921504615235696:0` legal 89: gate
  2,262,770 4/4 node-exact (wall 23) + third pair 2,585,909 /
  2,585,909 clean, expansion 1,480,145, ttOv 11,253.
  chain row `s5verdict,1152921504615235696,0,5,2,2262770`
- 525 = s5 432074 `1152921504673955952:0` legal 86: gate
  6,377,263 4/4 node-exact (wall 65) + third pair 7,357,648 /
  7,357,648 clean, expansion 4,054,525, ttOv 3,164,344.
  chain row `s5verdict,1152921504673955952,0,5,2,6377263`
- 526 = s5 432075 `1152921513196781680:0` legal 88: gate
  7,707,589 4/4 node-exact (wall 78-79) + third pair 8,871,117 /
  8,871,117 clean, expansion 4,881,106, ttOv 4,676,844.
  chain row `s5verdict,1152921513196781680,0,5,2,7707589`
- 527 = s5 432076 `1152921521786716272:0` legal 80: gate
  2,284,335 4/4 node-exact (wall 22-23) + third pair 2,600,775 /
  2,600,775 clean, expansion 1,510,897, ttOv 14,099.
  chain row `s5verdict,1152921521786716272,0,5,2,2284335`
- 528 = s5 432077 `1152921642045800560:0` legal 87: gate
  3,366,651 4/4 node-exact (wall 29-30) + third pair 3,885,626 /
  3,885,626 clean, expansion 2,148,163, ttOv 252,239.
  chain row `s5verdict,1152921642045800560,0,5,2,3366651`

All nine keys were machine-verified ABSENT at r519-end before
measurement; all legal values cross-check against the worklist
facts CSV on every row. No budget escalation was needed: every
row closed inside the 15M gate budget (max gate nodes 9,046,833).

**Cross-host corroboration:** this host's third pairs are
node-identical to the recovered concurrent-session premeasure
pairs (published in this host's r519-end kit earlier today) on
every row and every field - expansions 10,567,310 / 9,650,609 /
4,915,606 / 4,080,375 / 2,585,909 / 7,357,648 / 8,871,117 /
2,600,775 / 3,885,626 and ttOverwrites 6,373,006 / 5,456,306 /
860,692 / 339,186 / 11,253 / 3,164,344 / 4,676,844 / 14,099 /
252,239 all match exactly. The premeasure's nine LOSS predictions
are all confirmed by the 4-pass gate battery.

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); whole-file sortedness + key uniqueness re-verified before and after every insert; owner-pending)

Base r519-end `a68681dcc1bedce51146cbed1868c7a92fe4f55fb999c3475db2104feca19ed2`
(7,735 rows, byte-reproduced from published bytes):

- r520-end `d7199b2648d9c8e31fc0cfe1045d0d96f908e85dda7a1b5d86e92f9deac2eb11` (7,736)
- r521-end `fcc4d482c31b7e5cd0235357bede97cb40ea2d2ddab259036925c3c70df0dfd3` (7,737)
- r522-end `b1ded737e1f65000561577e93e9e4d4e0dea7576bb1a1ffdffcae1a0668aefc8` (7,738)
- r523-end `0dddf9b5a2eef38d626950314edb24f90c678f911f25193a13af343b372a1fcc` (7,739)
- r524-end `993726bcca017af5e844a8f209c8754c74387b1afe456fe40f8a88017b14eb03` (7,740)
- r525-end `ae65effef82177342837adca6d11d9c448295354bf450af8b553dc8b21b81047` (7,741)
- r526-end `58f8021cc2a637cc922842d7df8ce7df722f5d17f8b6184a19c3a313f2600781` (7,742)
- r527-end `637716e720484aed02de6f9992028a7d83b8c25e5ef272f272265dd37b320e06` (7,743)
- r528-end `cc44c7c6f45e6ee1e0832c291e68d403003211910bc9af3c54c501167327479e` (7,744)

Full 64-hex pins in the kit's `scen/extension-pins.json`. The
kit's reaudit script replays the whole ladder logs-only from the
k20 head through r528-end: every pin byte-exact, the r528end
facts CSV flags/verdicts/nodes MATCH, frontier row 529
(`1188967893811856384:4` legal 88, class 12643), remaining
census 12643:16 / 13758:53 / 14103:53 / 16513:53. PASS before
publication.

## 3. Tally (machine-derived, all adoption-pending)

class 12643 lane rows 492..528 measured: 28 LOSS + 4 WIN
(r492..r519, published earlier today) + 9 LOSS here. Lane tally
441..528: 77 LOSS / 9 WIN (5687: 44L+5W, 12643: 33L+4W). Total
chain at r528-end: 7,744 rows. All other class tallies unchanged.
11x11 UNKNOWN.

## 4. Next candidates (machine-verified at r528-end)

Frontier: **529 = s5 432078 `1188967893811856384:4` legal 88**
(class 12643), then 530..544 complete the 12643 segment (16 rows
left; 529 was single-pass premeasured LOSS 10,897,398 by the
recovered session, pair pending). Then the 13758 gate
confirmation backlog (50 premeasured LOSS rows + the
gate-confirmed 574/582/585 WIN rows awaiting insertion in
worklist order), the 14103 segment (598..650, rows 648/650
premeasure pending), and the unmeasured 16513 segment (651..703).

Kit: `research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/`
(inputs + manifest, 36 gate raws, 18 third raws + stderr,
consolidated raws, results CSV, r528end facts CSV, runner
scripts, reaudit replay script). check.py/build.py not run (no
knowledge items changed; n11-lane convention).

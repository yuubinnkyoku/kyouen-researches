# n11 88th host second log: class-5687 rows 441-445 measured (five consecutive LOSS, two-impl agree on every row) + extension pins r441-end..r445-end; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687 included) remain UNKNOWN. Nothing in this
log adopts a verdict, flips a class status, or claims a board
outcome. All rows below are adoption-pending scratch; WIN-row
adjudication belongs to the chain owner. Node counts are df-pn
bookkeeping, not distance or depth claims.

Same session and environment as the first 88th-host log (rows
435-438, commit f901662b / ddae804e): one zig 0.13.0 build of the
pinned trio, k18 calibration byte-exact (published there). This
log covers the class-5687 worklist rows that follow the completed
class-16131 segment. Worklist rows 439 (`4035225266258182176:0`)
and 440 (`10412885288434008064:128`) were skipped: their exact keys
are already present in the chain (re-verified against the r438-end
state before measuring).

## 1. Rows 441-445 (class 5687): all LOSS(2), two-impl agree

- **441** = s5 119261 `4035225266123964449:0` legal 90:
  gate 15M **LOSS(2) 2,895,152, 4/4 node-exact** (wall 26-27);
  third 15M **3,335,137 / 3,335,137 node-identical clean**,
  ttOv 86,938. csv 8c6b9130.
  Chain row: `s5verdict,4035225266123964449,0,5,2,2895152`.
- **442** = s5 119324 `1189513251579233280:128` legal 92:
  gate 15M **LOSS(2) 8,894,463, 4/4 node-exact** (wall 96-98);
  third 15M **10,257,267 / 10,257,267 node-identical clean**,
  ttOv 6,062,963. csv d4aae467.
  Chain row: `s5verdict,1189513251579233280,128,5,2,8894463`.
- **443** = s5 124909 `4035225266123966496:0` legal 89:
  gate 15M **LOSS(2) 2,507,590, 4/4 node-exact** (wall 23);
  third 15M **2,887,208 / 2,887,208 node-identical clean**,
  ttOv 27,598. csv bf311101.
  Chain row: `s5verdict,4035225266123966496,0,5,2,2507590`.
- **444** = s5 124969 `1189513251579232768:128` legal 94:
  gate 15M INDET 4/4 (result 0, nodes 15,000,000, wall 153);
  gate 30M **LOSS(2) 17,836,023, 4/4 node-exact** (wall 267-268);
  third 30M **20,958,548 / 20,958,548 node-identical clean**,
  ttOv 16,764,244. csv b23a2f0b.
  Chain row: `s5verdict,1189513251579232768,128,5,2,17836023`.
  Disclosure: a third 15M pair launched concurrently with the
  gate 30M battery hit `runlimit:wall` on both runs with
  divergent expansion counts (12,648,448 / 12,582,912) — a CPU
  contention artifact, invalid as evidence, superseded by the
  clean 30M pair above (see lesson 1).
- **445** = s5 130461 `4035225266128158752:0` legal 93:
  gate 15M **LOSS(2) 2,282,617, 4/4 node-exact** (wall 21-22);
  third 15M **2,603,443 / 2,603,443 node-identical clean**,
  ttOv 12,109. csv 2a2c1bc1.
  Chain row: `s5verdict,4035225266128158752,0,5,2,2282617`.

All legal values are gate-derived and match the worklist advisory
on every row; quads 95,670 throughout; all exact keys
machine-checked ABSENT from the r438-end chain state before
measuring.

## 2. Extension pins r441-end..r445-end (owner-pending; r423-end c5054f33 remains head of record until adoption)

Base r438-end `ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4`
(7,658 rows, published in the first 88th-host log). Sequential
sorted-insert under the chain key (len(lo), lo, len(hi), hi) with
whole-file sortedness and key uniqueness re-verified before and
after every insert:

- **r441-end** `19f094fc5f1c69f802bff7b892883bd2e409bacc9afd1667e642c0d89ff796c1` (7,659 rows)
  — inserted between `3747557839925673984,128` and `4035225266258182144,4`.
- **r442-end** `80a845c11034f93ed00cd963e848b4359a026faa521240e965c5df0d661f3c6d` (7,660 rows)
  — inserted between `1189231776736739360,0` and `1189513251580280832,536870912`.
- **r443-end** `8b467e9e51cdd9e596b8a4e94367904719ec9d459778f64aa9a965a3ba22badb` (7,661 rows)
  — inserted between `4035225266123964449,0` and `4035225266258182144,4`.
- **r444-end** `10464374b1e91973f11b79effe864db689f88333e3883cc59da39c1811269eec` (7,662 rows)
  — inserted between `1189231776736739360,0` and `1189513251579233280,128`.
- **r445-end** `ae5ad88e580f0dc554db8bcc3fbce01262b4d8b6bbe0c3fafd5e851a70f6f803` (7,663 rows)
  — inserted between `4035225266123966496,0` and `4035225266258182144,4`.

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows measured so far: 441-445 = **5 LOSS / 0 WIN**
(rows 439/440 skipped as already present). class 16131 segment
386..438 complete at 26W/27L (first 88th-host log). Other classes
unchanged: 5830 52W; 8106 44L/8W; 1518 49L/2W; 8785 55L/1W; 2634
41L/5W; 8811 51L/1W; 23964 49L/1W; 16930 21L/4W.

## 4. Worklist facts for the next host (machine-extracted from probe-worklist 202992f5, sha-verified)

Next unmeasured class-5687 entries, exact keys machine-checked
ABSENT from the r445-end state:

- 446 = s5 130556 `1189513251579232512:128` legal 94
- 447 = s5 135891 `4035225274713899040:0` legal 94
- 448 = s5 135955 `1189513251579232384:128` legal 96
- 449 = s5 141077 `4035242858310008864:0` legal 95
- 450 = s5 141164 `4035225266123964448:4` legal 96
- 451 = s5 144501 `4035788216077385760:0` legal 88 — **exact key
  PRESENT in the chain (re-verified against r445-end): skip.**
- 452 = s5 148247 `4035225266123964450:0` legal 87

## 5. Lessons

1. **Never run a wall-capped third pair concurrently with a gate
   4-pass battery.** r444's third 15M pair, launched alongside the
   gate 30M passes, hit `runlimit:wall` at divergent expansion
   counts (12,648,448 vs 12,582,912) — the pair is not
   node-identical and is invalid as evidence. Third pairs must run
   with the CPUs otherwise free; the re-run 30M pair was
   node-identical clean. The invalid raws are preserved and
   disclosed above.
2. The mv-chain rename of ladder caches is error-prone (one
   intermediate-pin loss this session, recovered by the
   deterministic insert script); generate pin files with the
   final row label directly from the insert script instead of
   renaming afterwards.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

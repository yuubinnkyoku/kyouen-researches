# n11 r528-end chain extension kit (97th host, 2026-12-04)

Frontier continuation of the s5 verdict ladder: class-12643 worklist
rows 520..528, all nine **LOSS(2)**, gate-confirmed by this host's
4-pass gate battery (4/4 node-exact @15M) with a fresh third-impl
pair per row. Extension pins r520-end..r528-end advance the ladder
from r519-end (7,735 rows, published earlier today by this host)
to r528-end (**7,744 rows, sha256 `cc44c7c6...`**). The worklist
frontier moves 520 -> **529**.

Standard 11x11 empty board: **UNKNOWN**. Nothing in this kit
adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. Node counts are df-pn
bookkeeping, not distance or depth claims.

## Toolchain pins (same session as this host's earlier kits)

zig 0.13.0 tarball `d45312e6...`; gate sources from the published
tenthcost kit scripts (root `9193f5b6`, micro `5976935d`,
quarantine `2e36d694`); third impl `08ea958f`; k18 calibration
byte-exact (gate 4/4 nodes 2,794,769; third pair 3,206,199 /
1,825,665 / ttOv 66,792) - all documented in this host's 13758
gate kit earlier today. Gate battery = 4 independent fresh-cold
processes, `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`.

## Results (all class 12643, all LOSS(2), two-impl agree)

| row | key | legal | gate 4/4 nodes | third pair (clean) |
|-----|-----|-------|----------------|--------------------|
| 520 | `1188967895959339008:4` | 91 | 9,046,833 | 10,567,310 / ttOv 6,373,006 |
| 521 | `1188967893811855872:4` | 96 | 8,175,733 | 9,650,609 / 5,456,306 |
| 522 | `1188972291858366464:4` | 93 | 4,263,602 | 4,915,606 / 860,692 |
| 523 | `1152921504611041392:0` | 93 | 3,546,727 | 4,080,375 / 339,186 |
| 524 | `1152921504615235696:0` | 89 | 2,262,770 | 2,585,909 / 11,253 |
| 525 | `1152921504673955952:0` | 86 | 6,377,263 | 7,357,648 / 3,164,344 |
| 526 | `1152921513196781680:0` | 88 | 7,707,589 | 8,871,117 / 4,676,844 |
| 527 | `1152921521786716272:0` | 80 | 2,284,335 | 2,600,775 / 14,099 |
| 528 | `1152921642045800560:0` | 87 | 3,366,651 | 3,885,626 / 252,239 |

Cross-host corroboration: this host's third pairs are node-identical
on every row and every field to the recovered concurrent-session
premeasure pairs published in this host's r519-end kit earlier
today (the session that died 2026-12-03 23:12), a two-host
two-implementation agreement on all nine rows.

## Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); owner-pending)

Base r519-end `a68681dcc1bedce51146cbed1868c7a92fe4f55fb999c3475db2104feca19ed2`
(7,735 rows, byte-reproduced from published bytes before extending):

- r520-end `d7199b26...` (7,736)
- r521-end `fcc4d482...` (7,737)
- r522-end `b1ded737...` (7,738)
- r523-end `0dddf9b5...` (7,739)
- r524-end `993726bc...` (7,740)
- r525-end `ae65effe...` (7,741)
- r526-end `58f8021c...` (7,742)
- r527-end `637716e7...` (7,743)
- r528-end `cc44c7c6...` (7,744)

Full 64-hex pins in `scen/extension-pins.json`. Every key was
machine-verified ABSENT at the current head before its insert
(enforced by the replay script). All pins re-verified by
`reaudit/scripts/replay-r528-end-ninetyseventh.py`: a full
logs-only replay from the k20 head through r528-end, all pins
byte-exact, facts CSV flags/verdicts/nodes MATCH, frontier 529,
remaining census 12643:16 / 13758:53 / 14103:53 / 16513:53.

## Incident notes (honest bookkeeping)

- The gate-batch timeline log for this batch was lost to a sandbox
  reset; per-pass wall times survive inside each gate raw
  (`wall_s` field).
- Two third r0 passes (521, 523) were re-run in the foreground
  after a file-cleanup race deleted their in-flight outputs; both
  re-runs are node-identical to their r1 partners and to the
  premeasure pairs. The working `third-batch.log` (published as-is)
  mixes entries from this host's earlier 13758 pairs and small
  background-survival probes.

## Layout

- `input/` - nine exact-replay input CSVs + sha256 manifest.
- `scen/` - extension rows json + full pins json.
- `output/` - 36 gate raws (4 per row), 18 third raws + stderr
  files, consolidated `gate-raws-520-528.txt` /
  `third-raws-520-528.txt`, results CSV, the r528end facts CSV
  (frontier 529), and the raw third-batch working log.
- `scripts/` - gate4.sh (battery runner), batch9.sh (gate driver),
  tp-a.sh / tp-b.sh (third pair drivers).
- `reaudit/scripts/replay-r528-end-ninetyseventh.py` - the full
  logs-only replay verifier (PASS on this host before publication).

11x11 UNKNOWN. check.py/build.py not run (no knowledge items
changed; n11-lane convention).

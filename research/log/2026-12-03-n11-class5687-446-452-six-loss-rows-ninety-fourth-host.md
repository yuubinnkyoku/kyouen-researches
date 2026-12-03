# n11 94th host: class-5687 rows 446..450 and 452 six consecutive LOSS (all gate-decisive @15M, two-impl agree, third node-identical to the parallel 93rd-host premeasure) + extension pins r446-end..r452-end (7,669 rows) + r452-end kit with logs-only replay; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a class
status, or claims a board outcome. All rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner (r423-end
`c5054f33` remains head of record until adoption). Node counts are
df-pn bookkeeping, not distance or depth claims.

## 0. Environment (measurement host)

Fresh sandbox; direct network 403, GitHub via the connector API
only. Toolchain rebuilt from published pins only: zig 0.13.0
tarball sha256 `d45312e6...` (re-extracted from the 53rd-stage kit
tarball; the extracted copy in the n87 kit lost its exec bit to the
knowledge mount), sources sha-verified on copy (root `9193f5b6`,
micro `5976935d`, quarantine `2e36d694`, third `08ea958f`), build
`zig c++ -std=c++20 -O2` via background setsid + poll (the 88th
lesson: a foreground build resets the sandbox). 2 CPUs; gate
battery = 4 independent fresh-cold processes in parallel,
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`; third
impl = node pair (r0/r1) with cap 15M following the gate-decisive
budget.

k18 calibration byte-exact vs published: csv `40a6aa78`, gate 4/4
node-exact legal 88 result 2 nodes 2,794,769 (wall 26-29), third
pair 3,206,199 / 3,206,199 node-identical clean, expansion
1,825,665, ttOverwrites 66,792, quads 95,670.

## 1. Measurements (all class 5687, all LOSS(2), all gate-decisive @15M, two-impl agree)

- 446 = s5 130556 `1189513251579232512:128` legal 94: gate
  5,740,280 4/4 node-exact (wall 56-58) + third 6,718,330 /
  6,718,330 clean, expansion 3,565,552, ttOv 2,528,057.
  chain row `s5verdict,1189513251579232512,128,5,2,5740280`
- 447 = s5 135891 `4035225274713899040:0` legal 94: gate
  5,772,796 4/4 node-exact (wall 55-56) + third 6,722,767 /
  6,722,767 clean, expansion 3,615,367, ttOv 2,533,253.
  chain row `s5verdict,4035225274713899040,0,5,2,5772796`
- 448 = s5 135955 `1189513251579232384:128` legal 96: gate
  2,687,096 4/4 node-exact (wall 24) + third 3,087,874 / 3,087,874
  clean, expansion 1,747,561, ttOv 50,649.
  chain row `s5verdict,1189513251579232384,128,5,2,2687096`
- 449 = s5 141077 `4035242858310008864:0` legal 95: gate
  4,228,381 4/4 node-exact (wall 42) + third 4,917,434 / 4,917,434
  clean, expansion 2,685,006, ttOv 865,777.
  chain row `s5verdict,4035242858310008864,0,5,2,4228381`
- 450 = s5 141164 `4035225266123964448:4` legal 96: gate
  4,526,859 4/4 node-exact (wall 44) + third 5,277,385 / 5,277,385
  clean, expansion 2,890,792, ttOv 1,164,648.
  chain row `s5verdict,4035225266123964448,4,5,2,4526859`
- 451 = s5 144501 `4035788216077385760:0` legal 88: skip, in-chain
  WIN 6,047,572 (re-verified at r445-end before insert).
- 452 = s5 148247 `4035225266123964450:0` legal 87: gate
  3,875,680 4/4 node-exact (wall 35) + third 4,453,698 / 4,453,698
  clean, expansion 2,483,036, ttOv 529,554.
  chain row `s5verdict,4035225266123964450,0,5,2,3875680`

All six keys were machine-verified absent at r445-end before
measurement; all legal values cross-check against the 89th-host
facts CSV (and the 91st-host frontier facts) on every row. No
budget escalation was needed: every row closed inside the 15M
gate budget (max gate nodes 5,772,796).

**Cross-host corroboration (parallel 93rd host, commit
`20b5315f`):** the parallel session premeasured the whole
class-5687 segment 446..491 by third impl alone (39 LOSS + 5 WIN
at 483/485/486/490/491, gate confirmation pending). Its published
third-impl results for rows 446..452 are **node-identical to this
host's third pair on every row** (expansions 6,718,330 / 6,722,767
/ 3,087,874 / 4,917,434 / 5,277,385 / 4,453,698 and ttOverwrites
2,528,057 / 2,533,253 / 50,649 / 865,777 / 1,164,648 / 529,554
all match exactly), an unplanned two-host independent reproduction
of the third-impl measurements. This host adds what the
premeasurement lacks for these rows: the 4-pass gate battery
(two-impl agree), the extension pins, and the r452-end ladder
state. The 93rd host's rows 453..491 remain gate-confirmation
candidates for the next measurement hosts; its five WIN rows
(483/485/486/490/491) are the highest-priority gate targets in
the segment.

## 2. Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); whole-file sortedness + key uniqueness re-verified before and after every insert; owner-pending)

Base r445-end `ae5ad88e580f0dc554db8bcc3fbce01262b4d8b6bbe0c3fafd5e851a70f6f803`
(7,663 rows, byte-verified against the 88th-host pin and the
91st-host independent rebuild):

- r446-end `740f417265bdff4927a39040167efe5bf00eff7b90d6c82ca29c296432c5d261`
  (7,664) - between `1189231776736739360,0` and `1189513251579232768,128`
- r447-end `65195c4dbacfba0fc301c3697b082cbdb6eaab921ea60dbbec7756a46eea8faa`
  (7,665) - between `4035225266291736576,0` and `4035225274848116736,0`
- r448-end `057be90d22f068b49f5bff6612efe2d7f3591b8e8e4383726bdf05cd4d09bfa2`
  (7,666) - between `1189231776736739360,0` and `1189513251579232512,128`
- r449-end `2a864ef328c7ef7f579c36236554f3457622f2773c108edfd00baa52bc4b0765`
  (7,667) - between `4035225541136089088,0` and `4035242858444226560,0`
- r450-end `6b40e34c3a04e0c8c9d0e87b2b831f4d4ba1af8755bed0d28ef52cbf3152ca93`
  (7,668) - between `3747557839925673984,128` and `4035225266123964449,0`
- r452-end `fb84de4dbd9f441b84e477e0a35d4c8d3dcbfe3316e24d75f87134d6679b3a96`
  (7,669)

Note r448 inserts before r446's position (key
`1189513251579232384,128` < `1189513251579232512,128`); the
published neighbour pairs above are the state at each insert, so
r448's right neighbour is the r446 row already inserted.

## 3. Tally (machine-derived, all adoption-pending)

class 5687 lane rows 441..452 measured so far: **11 LOSS / 0 WIN**
(441..445 five LOSS by the 88th host, 446..452 six LOSS here;
439/440/451 skipped as already present). Segment 386..438 of class
16131 (26W/27L) and all other class tallies unchanged. Total chain
at r452-end: 7,669 rows (7,227 LOSS / 442 WIN by chain encoding).

## 4. Next candidates (worklist 202992f5, machine-verified at r452-end)

Frontier: **453 = s5 148301 `1189513251581329408:128` legal 91**,
then 454 = s5 152482 `4035225266123968544:0` legal 86, 455 = s5
152540 `1189513251580280832:128` legal 89, 456 = s5 156765
`4035225266132353056:0` legal 88, 457 = s5 156816
`1189513251579756544:128` legal 88, 458 = s5 160950
`4035225283303833632:0` legal 95 (all class 5687, all keys absent
at r452-end). Class 5687 rows left in the 446..703 window: 38.
Then classes 12643 (492..544), 13758 (545..597), 14103 (598..650),
16513 (651..703), 53 rows each, untouched. 489 remains the only
other in-chain row in the window (cross-class duplicate, WIN
2,715,037).

## 5. Publication

Kit `research/experiments/n11-r452-end-chain-extension-kit-ninety-fourth-host/`
(README + scen/chain-r452-end-extension-rows.json `b285df63...` +
scen/extension-pins.json `1b53300c...` +
output/worklist-facts-453-703-r452end.csv `67282a8a...` +
reaudit/scripts/replay-r452-end-ninetyfourth.py). The replay script
rebuilds the whole ladder from published bytes (k20 head + 55th
increment + 90th increment + 91st extension + this kit), verifies
the r434-end / r438-end / r445-end state pins, the 91st extension
pins, this kit's six pins and neighbours, the 89th facts CSV, the
skip/absent claims, and this kit's output CSV in one pass; it was
run to completion on this host immediately before pushing.

## 6. Lessons

1. The knowledge-mount zig copy loses its exec bit (mounted
   read-only); re-extract from the tarball (`d45312e6`) and chmod
   instead of copying the extracted tree. The tarball extract of
   binary + lib alone is fast enough; a full-tree cp of the zig
   distribution hit the 120 s bash window and reset the sandbox.
2. `tools.file_system.write_file` writes CRLF line endings on this
   host: a fetched LF file (89th facts CSV, published sha
   `c2469fa1`) came back with 264 CR bytes and a different sha.
   Normalize to LF and re-verify the published sha before using
   fetched bytes as replay inputs; publish-side, fetch-back sha
   verification after push remains mandatory.
3. All six rows closed inside the 15M gate budget with third caps
   at 15M clean (max third nodes 6,722,767, ratio to gate nodes
   1.16-1.17, consistent with the 88th expansion-ratio estimate);
   the class-5687 lane continues to be cheap relative to the
   class-16131 WIN rows.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

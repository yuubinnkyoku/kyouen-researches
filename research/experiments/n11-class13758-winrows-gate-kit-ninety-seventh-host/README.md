# n11 class-13758 WIN-row gate kit (97th host, 2026-12-04)

Gate confirmation of the three WIN(1) candidates that the 96th
host's third-impl premeasure of class 13758 (rows 545..597,
commit `a775e2ae`) identified: rows 574, 582, 585. All three are
confirmed **WIN(1) by the 4-pass gate battery (4/4 node-exact)**
with a fresh third-impl pair on this host that is node-identical
to the 96th host's published third measurements on every field.

This is the first gate-decisive WIN set in the class-13758
segment, and the first time any 13758 worklist row has a
two-implementation (gate + third) agreement.

Standard 11x11 empty board: **UNKNOWN**. Nothing in this kit
adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. Node counts are df-pn
bookkeeping, not distance or depth claims.

## Toolchain pins (all sha-verified on this host before use)

- zig 0.13.0 tarball sha256 `d45312e61ebcc480...` (53rd-stage kit
  tarball, re-extracted; the knowledge-mount copies lose the
  exec bit, so the toolchain runs from the workspace).
- gate sources (from the published tenthcost kit scripts, NOT the
  newer `cpp/solvers` copies, which have different sha256):
  `kyouen_dfpn_root.cpp` `9193f5b6...`,
  `kyouen_residual_micro.hpp` `5976935d...`,
  `n11_s5_quarantine.hpp` `2e36d694...`.
- third impl `third_impl.js` `08ea958f...`.
- built gate binary sha256 `62980386eeb1dc33...` (host-dependent
  bookkeeping, same pins as all previous gate hosts).
- k18 calibration input csv sha256 `40a6aa78...` (reconstructed
  from the published k18 row and byte-verified against the pin).

## Calibration (byte-exact vs published)

- gate: `replay,0,5,88,0,15000000,2,2794769` 4/4 node-exact
  (wall 24-25), identical to the 94th/95th-host published
  calibration nodes 2,794,769.
- third (this session, earlier): pair 3,206,199 / 3,206,199
  node-identical clean, expansion 1,825,665, ttOverwrites 66,792,
  quads 95,670 - byte-exact vs published.

## Results (see output/results CSV)

- 574 `1188950507784241184:0` legal 84: WIN(1), gate 15,412,011
  4/4 node-exact @30M (wall 152-154) + third pair 18,493,080 /
  18,493,080 clean @30M, ttOv 14,298,776.
- 582 `1188950370345287712:2` legal 78: WIN(1), gate 6,807,508
  4/4 node-exact @15M (wall 67) + third pair 7,907,274 /
  7,907,274 clean @15M, ttOv 3,713,297.
- 585 `1152922604118474784:70368744177666` legal 82: WIN(1),
  gate 3,172,022 4/4 node-exact @15M (wall 29-30) + third pair
  3,628,170 / 3,628,170 clean @15M, ttOv 160,768.

Cross-host corroboration: this host's third pairs are
node-identical to the 96th-host premeasure (18,493,080 /
7,907,274 / 3,628,170 expansions and 14,298,776 / 3,713,297 /
160,768 ttOverwrites all match exactly), a two-host
two-implementation agreement on all three rows.

## Extension pins

Deliberately NOT computed here. Rows 574/582/585 sit ahead of the
current worklist frontier (520, after this host's r519-end
publication); inserting them now would fork the ladder head
against any parallel host measuring rows 520..544. The pins are
left to the host that measures the 13758 segment in worklist
order, or to the chain owner. All three rows are
gate-decisive and ready for insertion.

## Layout

- `input/` - the four exact-replay input CSVs + sha256 manifest.
  Row format: `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`.
- `output/calibration-k18-gate.txt` - the 4 gate calibration
  passes.
- `output/gate-raws-574-582-585.txt` - all 12 gate battery
  passes (4 per row).
- `output/third-raws-574-582-585.txt` - the 6 third passes.
- `output/results-class13758-winrows-574-582-585.csv` - summary.
- `output/*.pp*.out`, `output/57*.t*.out` - the individual raw
  files as produced (including stderr files where present).
- `output/gate-batch.log`, `output/third-batch.log` - batch
  timelines.
- `scripts/gate4.sh` - 4-process gate battery runner.
- `scripts/batch3.sh`, `scripts/thirdpairs.sh` - batch drivers.

11x11 UNKNOWN. check.py/build.py not run (no knowledge items
changed; n11-lane convention).

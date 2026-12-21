# n11 class-5687 fourth-host full-segment reproduction (long-term lane, 2026-12-03)

Fourth independent host reproduction of the entire 93rd-host class-5687
third-impl premeasure: all 44 worklist rows (probe_order 446..491 minus
in-chain 451/489) plus duplicate-key row 580, pass A + pass B each, plus
both retained 15M INDET raws (483/470), plus the k18 calibration.
**Every row is node-identical to the published 93rd-host raws (all fields
except wallS), and every A/B pair is node-identical on this host.** This
raises the 93rd-host scratch from single-host to two-host third-impl
agreement. The pinned zig gate is still unavailable here (no compilers),
gate confirmation remains pending, and nothing here adopts a verdict.
11x11 remains UNKNOWN.

## Inputs (sha256-verified byte-exact before use)

- `third_impl.js` sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit, fetched via the GitHub contents API base64 route).
- 93rd-host published pins verified from this host:
  results csv `33acc990...`, raw-passA `443183e7...`,
  raw-passB `fff37af1...`, raw-row580 `8a15a056...`,
  stream2.sh `0ef0cefd...` - all byte-exact.
- Row set: the 44 rows of
  `results-class5687-rows446-491.csv` (row,lo,hi,legal), cap 15M with 30M
  escalation for 483/470, matching the 93rd-host protocol exactly.

## Results

- 44 rows: **39 LOSS(2) + 5 WIN(1)**, identical per-row expansions,
  ttHits and ttOverwrites to the published kit. WIN rows 483/485/486/490/491
  all reproduce (483 at 30M, 15M INDET raw also reproduced with identical
  ttOverwrites 10,805,686; escalated 470 LOSS(2) 18,798,398 at 30M, 15M
  INDET raw reproduced with ttOverwrites 10,805,688).
- Row 580 (= 628) `1189231845321998368:0` legal 82: LOSS(2) 2,511,005,
  pair node-identical, matching the published raw-row580.
- k18 calibration: two runs, both 3,206,199 expansions / 1,825,665 ttHits /
  ttOverwrites 66,792 / result 2 - byte-exact with the published
  calibration line.

## Files (sha256)

- `output/raw-passA-4thhost.txt` (44 lines)
  `4fefe25b249d6308c106822a77be14f3eb3718d649f1dde490e0fc4f9e868ba0`
- `output/raw-passB-4thhost.txt` (44 lines)
  `0b78fbd718f0b68df1a473db4cbf179661b61dcbe2873fcbb7955ff09b81dcd8`
- `output/raw-indet15M-4thhost.txt` (2 lines: 483/470 at cap 15M)
  `aa9ab34ae00ceb67dac4a887d910d5fb0e4beb37bb90d0d822f9fb518529550a`
- `output/raw-row580-4thhost.txt` (2 lines)
  `8c8ed401e8becd68c2de65c2bb8e292c7908d539ffe722280f657fced6f0eadb`
- `output/calibration-k18-4thhost.txt` (2 lines)
  `52c31cf7231c3d8d5813f2187bbe8e25bb23b656da91b11bf82ebf9c7096db2d`

## Protocol notes

Single-core sequential `node third_impl.js --lo --hi --stones=5
--legal --row --cap`, Node v22.23.5, single process per row, two passes
per row. Host rate ~320k expansions/s, comparable to the 93rd host.
This host has no direct egress to github.com from the compute sandbox;
third_impl.js and the published outputs were fetched through the GitHub
contents API (base64) and sha256-verified against the published pins
before use.

Standard disclosure: check.py/build.py not run (no full repo checkout in
this sandbox, per convention). Standard 11x11 empty board UNKNOWN; no
verdict consumed; all rows remain adoption-pending scratch; WIN-row
adjudication belongs to the chain owner; nodes/wall_s are bookkeeping.

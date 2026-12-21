# n11 k306 / k307 / k308 class-16930 s5 verdict measurements (all LOSS, cross-implementation) + pinned-convention chain extension pins — fifty-first host, second log

## Overview

- Same host and environment as the first log (chain reconstruction +
  k293..k305 extension-pin audit). This log measures the next three
  worklist rows (probe_order 23..25 of the k283-end worklist
  `e06a1366`): **k306 / k307 / k308, all LOSS(2), two independent
  implementations agree, all strictly inside the 15M budget, no
  cutoffs.**
- All rows adoption-pending scratch. No verdict claimed or consumed.

## Environment (this host)

- zig 0.13.0 tarball sha-verified `d45312e6...`; gate trio at commit
  `154f3b7a` fetched from `cpp/solvers/` (raw shas verified:
  root `9193f5b6...`, micro `5976935d...`, quarantine
  `2e36d694...`), built `zig c++ -std=c++20 -O2`
  (host_bin `3d6335e1...`).
- k18 calibration: input csv `40a6aa78...`, 15M replay
  **nodes 2,794,769**, result 2, wall_s 5 on both passes — matches the
  published precedent byte-exactly (wall_s=5 conditional noted).

## Measurements (gate 4 fresh-cold passes + third_impl pair, 15M)

- **k306 = s5 528664 `1157706579210932224:268435456` legal 94:
  LOSS(2), gate nodes 7,703,432 = 51.4% of budget, 4/4 passes
  node-identical (wall_s 16/15/16/16), input csv `c3d6bc72`,
  fifth-pass raw sha `f18bf49b`.** third_impl pair (cap 15M):
  `third,r0/r1,5,94,94,2,9058154,4885206` — LOSS(2), nodes
  9,058,154, expansions 4,885,206, ttOverwrites 4,863,864, legal
  derived 94 == 94 clean, pair node-identical.
- **k307 = s5 531239 `1152921504673955840:33555520` legal 90:
  LOSS(2), gate nodes 2,638,290 = 17.6%, 4/4 node-identical (wall_s
  5 all passes), input csv `30898d23`.** third_impl pair:
  `third,r0/r1,5,90,90,2,3014517,1709458` — LOSS(2), nodes
  3,014,517, expansions 1,709,458, ttOverwrites 38,073, legal 90 ==
  90 clean, pair node-identical.
- **k308 = s5 533828 `1152921504673955840:17472` legal 94:
  LOSS(2), gate nodes 4,187,832 = 27.9%, 4/4 node-identical (wall_s
  8 all passes), input csv `7902e159`.** third_impl pair:
  `third,r0/r1,5,94,94,2,4790952,2727956` — LOSS(2), nodes
  4,790,952, expansions 2,727,956, ttOverwrites 767,721, legal 94 ==
  94 clean, pair node-identical.

All legal values match the worklist advisories (94 / 90 / 94) and the
independent third_impl legal derivation. Three LOSS rows flip
nothing in the refresh census (LOSS rows never flip owner classes).

## Chain extension pins (pinned convention, this host)

Rows inserted into the byte-verified k305-end cache
`e47ec582320de0421c47da6274216ce3a7054b3fa2b69f51f4acb94fdafe7fef`
(7,213 rows, first log) by lexicographic insertion:

- k306 row `s5verdict,1157706579210932224,268435456,5,2,7703432` ->
  **k306-end `8d1aaddccd65e238d7cced4c4c21c8b8ceec3366343e87d7af6c8dd7ca103768` (7,214 rows)**
- k307 row `s5verdict,1152921504673955840,33555520,5,2,2638290` ->
  **k307-end `f6b7be0286c3865aee1682345e797beb4e0e8a7fa6386da29622ac3e3e2b7223` (7,215 rows)**
- k308 row `s5verdict,1152921504673955840,17472,5,2,4187832` ->
  **k308-end `f36d16a06d6f36df442da4ba9c92cf356e035b2ee2fa769eb815865b91fd6637` (7,216 rows)**

These follow the pinned convention of the first log (the alternative
ladder); the fiftieth-host serialization lineage remains
comparison-excluded pending chain-owner adjudication, so no
corresponding pins are claimed under it.

## Status guards

Standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class (16930, 16957 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts. All rows
adoption-pending scratch; WIN-row adjudication remains with the
chain owner. No verdict claimed or consumed.

## Next candidates

Continue down the k283-end worklist `e06a1366` (probe_order 26+):
the next rows are in the published worklist file (class 16930
frontier). A k305-end (or later) refresh clone can be run by any host
with the 5 planning inputs and the byte-verified k283-end cache;
CACHE sha expectation must state which serialization lineage it
uses (`e47ec582...` pinned convention vs `e5657ff8...` fiftieth-host
lineage, first-log finding).

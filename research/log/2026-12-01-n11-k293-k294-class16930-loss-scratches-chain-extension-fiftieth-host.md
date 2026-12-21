# n11 chain: k293 / k294 class-16930 s5 verdict scratches (both LOSS, cross-implementation) + chain extension pins — fiftieth host

## Overview

- Continues the published lane: 48th host reconstructed the chain and
  measured k284..k292; the parallel 49th host log
  (2026-12-01-n11-k292-end-full-chain-sandbox-verification-k293-k294-legal-*)
  re-verified the full k21..k292 chain sandbox-only and independently
  confirmed the k293/k294 root legal values (88 / 83), explicitly deferring
  the gate measurements to the next host with a working execution
  environment. This host had one, and measured them.
- **k293 (s5 305820, key 5764607523302670336:272, legal 88): LOSS(2), gate
  nodes 2,291,059, four fresh-cold passes node-identical, inside the 15M
  budget; third_impl.js pair (08ea958f) agrees LOSS(2), expansion
  2,593,393 / tt 1,571,815, legal derived 88.**
- **k294 (s5 382876, key 1152921504875347968:272, legal 83): LOSS(2), gate
  nodes 8,218,772, four fresh-cold passes node-identical, inside the 15M
  budget; third_impl.js pair agrees LOSS(2), expansion 9,434,457 / tt
  5,274,235, legal derived 83.**
- Chain extension pins computed from the reconstructed k292-end cache
  (1df75202..., 7,200 rows, reproduced byte-exact on this host before the
  measurements via published head cache + published log rows):
  **k293-end = 9a134f9838052ebab6002dafd59f234ddb3ef7a3b9609e39276a54a02039f1ad
  (7,201 rows)**, **k294-end =
  c84d751a8fc5cb61de39217580691e707a192c91b5f5e6b8cf764a6713d2e578
  (7,202 rows)**.
- Root legal values match the 49th host's independent from-scratch
  determinant verification (88 / 83) and the 48th host's pre-validated
  worklist values. Two independent solver implementations agree on both
  verdicts.

## Gate build and calibration (this host)

zig 0.13.0 (tarball sha256 d45312e6..., verified), gate sources trio at
commit 154f3b7a fetched from raw.githubusercontent (trio shas verified:
root 9193f5b6..., micro 5976935d..., quarantine 2e36d694...), built with
`zig c++ -std=c++20 -O2`. k18 calibration (input csv sha 40a6aa78,
machine-typed `target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`):
15M replay node-exact with the published precedent - nodes 2,794,769.
Raw-sha note: the published k18 raw pin 04975a19... embeds the wall_s
bookkeeping field; on this host wall_s oscillates 5/6 between runs, and
the raw file hashes to 04975a19... byte-exactly in the wall_s=5 runs
(verified by direct substitution). Future hosts should treat the k18 raw
pin as wall_s-conditional, not unconditional.

## Chain reconstruction (this host, pre-measurement)

k21..k292 rebuilt forward from the published k20 head cache
(a6dfdd15..., 6,928 data rows) plus published lane-log rows, serialized
per the pinned convention (header line, rows sorted by
(len(lo), lo, len(hi), hi), trailing newline), reaching the k292-end pin
1df75202b18b21b8f62c0cc4b5c44541156dc749bda01a9f37e1a10c46a1f55c
(7,200 rows) byte-exactly. This independently corroborates the 49th
host's sandbox reconstruction and the 48th host's original. Remaining
row-level noise pins during extraction (k43/k126/k127) are non-row pins
(commit shas, refresh pins); all downstream canonical pins passed.

## Measurements k293 / k294 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`, FOUR fresh-cold
passes (one process per pass), plus a two-implementation third_impl.js
(08ea958f) pair at cap 15000000, memo-power 22, legal re-derived from
scratch (--legal=-1).

| row | target | key | legal | verdict | gate nodes | third pair nodes | third tt | csv sha |
|-----|--------|-----|-------|---------|-----------|------------------|----------|---------|
| k293 | s5 305820 | 5764607523302670336:272 | 88 | LOSS(2) | 2,291,059 | 2,593,393 | 1,571,815 | 029ae455 |
| k294 | s5 382876 | 1152921504875347968:272 | 83 | LOSS(2) | 8,218,772 | 9,434,457 | 5,274,235 | 05c10554 |

- k293: gate passes 1..4 all `replay,0,5,88,0,15000000,2,2291059`
  (wall_s 4 each); third pair runs identical
  (`third,k293,5,-1,88,2,2593393,1571815,...,clean,quads=95670,
  ttOverwrites=10744,memoPower=22`).
- k294: gate passes 1..4 all `replay,0,5,83,0,15000000,2,8218772`
  (wall_s 16..17); third pair runs identical
  (`third,k294,5,-1,83,2,9434457,5274235,...,clean,quads=95670,
  ttOverwrites=5240154,memoPower=22`).
- Both rows solved strictly inside the 15M budget (no cutoffs). Both
  gate and third derive legal 88 / 83 independently, matching the 49th
  host's from-scratch determinant count.

## Chain extension pins

Inserting the two rows into the reconstructed k292-end cache under the
pinned serialization gives, byte-computable from published bytes plus
the two measured rows:

- k293 row: `s5verdict,5764607523302670336,272,5,2,2291059` ->
  k293-end pin
  9a134f9838052ebab6002dafd59f234ddb3ef7a3b9609e39276a54a02039f1ad
  (7,201 rows).
- k294 row: `s5verdict,1152921504875347968,272,5,2,8218772` ->
  k294-end pin
  c84d751a8fc5cb61de39217580691e707a192c91b5f5e6b8cf764a6713d2e578
  (7,202 rows).

These are scratch-extension pins pending the chain owner's adoption
ruling, like all rows in this lane.

## Status guards

- Standard 11x11 empty board: **UNKNOWN**. This log is a measurement and
  bookkeeping record, not a verdict on the empty board.
- All rows here are adoption-pending scratch; LOSS/WIN row rulings
  belong to the chain owner. Nodes are bookkeeping, not verdicts or
  distances; nothing here reads unfinished search or pn/dn as results.
- Class 16930 status stays UNKNOWN (unknown_now 51 at k283-end refresh;
  these two rows do not close the class).

## Next candidates

- The 48th-host refresh worklist (probe-worklist.csv e06a1366,
  worklist_total 63,906) is not published as a kit, so rows beyond
  k294 (class 16930 probe_order 12..) cannot be cited from published
  bytes yet. Next host options: reproduce the k283-end refresh
  (script byte-clone basis f306885e, cache pin 8f558d2e..., five
  planning inputs graph 54f9c364 / update8 b658290a / board 954d3a10 /
  policy 78655e94 / quarantine 81d23160) to regenerate the worklist
  and publish it, then continue down it; or run a k294-end refresh.
- knowledge (kyouen-research) update to fold in the 49th+50th host
  chain verifications and these two LOSS rows.

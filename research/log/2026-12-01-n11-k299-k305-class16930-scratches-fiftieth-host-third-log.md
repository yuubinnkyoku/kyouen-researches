# n11: k299..k305 class-16930 scratches (seven rows, gate + third cross-verified) — fiftieth host, third log

## Overview

- Continues straight down the unlocked worklist (probe_order 16..22,
  all serving class 16930, second-log reproduction of the refresh).
- Seven more rows measured: **k299 LOSS(2), k300 WIN(1), k301 LOSS(2),
  k302 LOSS(2), k303 LOSS(2), k304 LOSS(2), k305 LOSS(2)** — each four
  fresh-cold gate passes node-identical, each corroborated by an
  identical third_impl.js (08ea958f) pair.
- One protocol-relevant finding: **k300's third pair needed cap
  30,000,000** — at the standard 15M cap the third channel exhausts
  the budget (result 0, runlimit:cap at 15,000,001 expansions) while
  the gate resolves WIN(1) at 12,797,289 nodes inside 15M. At cap 30M
  the third pair resolves WIN(1) clean at 15,231,267 expansions,
  agreeing with the gate. Future hosts should expect occasional
  third-cap insufficiency on rows near the 15M gate boundary and
  re-run third at a raised cap rather than treat the row as
  conflicting.
- A pin bookkeeping slip on this host (k298's row briefly omitted
  from the local extension state) was caught by a row-count
  assertion and the k298-end pin re-derivation (7a7cbc91...,
  matching the published second log) before any publication; the
  corrected sequential pins below are authoritative.

## Measurements (adoption-pending scratch, gate 15M; third cap noted)

| row | probe | target | key | legal | verdict | gate nodes | third pair (cap) | third tt | csv sha |
|-----|-------|--------|-----|-------|---------|-----------|------------------|----------|---------|
| k299 | 16 | s5 507510 | 1152921504673955840:9280 | 97 | LOSS(2) | 5,854,034 | 6,789,020 (15M) | 3,708,180 | 5639c6bd |
| k300 | 17 | s5 511150 | 1152921504673955840:1092 | 87 | WIN(1) | 12,797,289 | 15,231,267 (30M) | 8,294,609 | 729e02ea |
| k301 | 18 | s5 513950 | 1170935903384764416:272 | 95 | LOSS(2) | 2,814,808 | 3,209,881 (15M) | 1,856,615 | ba0077b6 |
| k302 | 19 | s5 517400 | 1152930300968304640:272 | 97 | LOSS(2) | 8,630,554 | 10,029,009 (15M) | 5,287,320 | 9d59cd0e |
| k303 | 20 | s5 520499 | 1152921509170249728:272 | 93 | LOSS(2) | 2,573,754 | 2,916,791 (15M) | 1,710,117 | d3793b0f |
| k304 | 21 | s5 523708 | 1152921504877379584:272 | 98 | LOSS(2) | 4,071,060 | 4,723,213 (15M) | 2,581,012 | 620a59dd |
| k305 | 22 | s5 526648 | 1152921504875283456:272 | 90 | LOSS(2) | 10,930,052 | 12,629,472 (15M) | 6,846,775 | 134b1db9 |

- All gate passes per row identical on (legal,budget,result,nodes),
  all strictly inside the 15M budget. All third pairs identical
  within row; legal derived independently matches the worklist
  (97/87/95/97/93/98/90).
- k300's 15M-cap third pair (result 0, runlimit:cap, expansions
  15,000,001, tt 8,158,657, ttOverwrites 10,805,687) is recorded as
  an experimental fact; the row's verdict rests on the gate plus the
  30M-cap third agreement.

## Chain extension pins (scratch, owner-pending)

Sequential from the published k298-end pin 7a7cbc91... (7,206 rows,
second log):

- +k299 s5verdict,1152921504673955840,9280,5,2,5854034 ->
  k299-end **b0fbe024d6dd19f3bc628bb2ed034708cf4049a053359e2207b6e81ed76c7a67**
  (7,207 rows)
- +k300 s5verdict,1152921504673955840,1092,5,1,12797289 ->
  k300-end **cf5e6dc87837f5a9ebc6f6b1740901d27763b77559bc8d856464a93aa211ce12**
  (7,208 rows)
- +k301 s5verdict,1170935903384764416,272,5,2,2814808 ->
  k301-end **6f93bffecf6923e7c401274f53faf96c7b72055acf76c47ed062fab1013354ef**
  (7,209 rows)
- +k302 s5verdict,1152930300968304640,272,5,2,8630554 ->
  k302-end **1e2c89e98fd79972ebc27b75767123234965c952df031ffcea146720867705fe**
  (7,210 rows)
- +k303 s5verdict,1152921509170249728,272,5,2,2573754 ->
  k303-end **86750d67184e329f2255ed826a24643ecb195338d7e6f013baaae94cc15d0ff4**
  (7,211 rows)
- +k304 s5verdict,1152921504877379584,272,5,2,4071060 ->
  k304-end **fa44a923c2e7dbdd35f8774f4ffb0690d40a94b08c70514455bf13455bd71834**
  (7,212 rows)
- +k305 s5verdict,1152921504875283456,272,5,2,10930052 ->
  k305-end **e5657ff8fff11931083a65f64ccdf5cea10d46c48f69bfc33b668b9ceb7f3941**
  (7,213 rows)

## Next candidates (worklist probe_order 23..25)

- 23: s5 528664 1157706579210932224:268435456 legal 94 (k306)
- 24: s5 531239 1152921504673955840:33555520 legal 90 (k307)
- 25: s5 533828 1152921504673955840:17472 legal 94 (k308)

then the worklist continues (63,906 rows; regenerate per the second
log's recipe, acceptance pin e06a1366...).

## Session tally (this host, three logs)

k293..k305 = 13 measured rows: 11 LOSS, 2 WIN (k296, k300), all
gate+third cross-verified; plus the full k21..k292 chain
byte-exact re-verification, the k283-end refresh reproduction
(three outputs byte-exact), and the k283-end pin re-derivation
(8f558d2e...). All rows adoption-pending scratch.

## Status guards

- Standard 11x11 empty board: **UNKNOWN**.
- Row rulings belong to the chain owner. Class 16930 (unknown_now 51
  at k283-end) and class 16957 stay UNKNOWN; this session's rows do
  not close any class. Nodes are bookkeeping, not verdicts or
  distances; nothing here reads unfinished search or pn/dn as
  results.

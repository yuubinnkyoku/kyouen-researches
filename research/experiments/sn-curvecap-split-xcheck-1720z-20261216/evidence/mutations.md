# MUT — external mutations (scratch copies only; published kit untouched)

| id | locus | change | detected by | result |
|---|---|---|---|---|
| MUT-A | budget constant | R(204835n,46104n) -> R(204836n,46104n) (both occurrences) | CHK-BUDGET: B_eq_product=false, B_decimal 4.442911677945 | allPass=false KILL |
| MUT-B | Lmax overcount | Math.floor(k*(k-1)/6) -> +1 | CHK-LMAX: firstBad=4 (3L > C(k,2) at k=4) | allPass=false KILL |
| MUT-C | K2533 cross table | 12: 163 -> 12: 162 | CHK-K2478-CROSS: mismatch k=12 got=163 want=162 | allPass=false KILL |

Post-run integrity: kit output/log.json sha256 = 396656f2bf7038ddeb5690c2d7ce6a78935d1051bd7b678adc69fc1772efcd4d (MANIFEST value, unchanged).
Note: the kit's own MUT-1/MUT-2 (internal) also re-verified via X1 3x re-run.

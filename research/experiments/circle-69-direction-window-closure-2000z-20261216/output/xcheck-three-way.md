# Three-way implementation agreement (n=69 closure)

All three implementations were run independently in the 2000z session
(2026-12-16). The canonical verifier (`scripts/circle69_closure.py`, forward
DFS) and the Node forward DFS (`scripts/n69_closure.js`) agree CASE BY CASE
on all 125 cases (k, t-subcase, concrete pinned vectors): same effBound,
same enumerated / closed / cyclic counts. The complementary-side
enumeration (`scripts/n69_complement.js`, excluded-set descending DFS with
suffix-MAX pruning via the exact bijection sum(W) <= bound <=> sum(E) >=
TOT - bound) agrees on the three heaviest all-t=1 cases.

## Per-k totals (all three agree)

| k | cases | enumerated | closed | cyclic |
|---|-------|-----------|--------|--------|
| 4 | 9 | 2,042,456 | 3,744 | **0** |
| 3 | 43 | 20,830,280 | 28,088 | **0** |
| 2 | 73 | 150,465,248 | 186,904 | **0** |
| total | 125 | 173,337,984 | 218,736 | **0** |

## All-t=1 cases (heaviest; complementary side agrees)

| k | forward (Python = Node) | complementary (Node) |
|---|--------------------------|----------------------|
| 4 | 1,920,600 / 3,496 / 0 | 1,920,600 / 3,496 / 0 |
| 3 | 19,062,520 / 25,488 / 0 | 19,062,520 / 25,488 / 0 |
| 2 | 130,842,848 / 159,424 / 0 | 130,842,848 / 159,424 / 0 |

## n=70 regression (published K2541 counts reproduced by ALL THREE)

- k=4: 28 / 4 / 0
- k=3: 4,740 / 28 / 0
- k=2: 122,288 / 184 / 0
- k=2 t=2 (per unit choice, 4 choices): 476 / 0 / 0
  (the published kit's single "476" counts 70-element W sets with
  sumFlo <= bound - 1e12; at n=70 every such W contains all four units
  because the t2 window 0.296 < flo12(2) - flo12(1) = 0.414, so the
  per-choice count equals the kit count)

## Files

- `log.json`: canonical Python verifier output (8 checks allPass,
  3 runs content-identical, only meta.generated differs,
  content hash with generated stripped: bd66205dbcf1898d...)
- `node-forward-all.json`: Node forward DFS per-case results (125 cases)
- `node-complement.json`: complementary-side all-t=1 results

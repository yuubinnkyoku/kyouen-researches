# Round 124 — the 27 lines of a cubic surface as the board GQ(2,4)

GQ(2,4) has 27 points and 45 lines.  The 27 points are the 27 lines of a smooth
cubic surface, two points are collinear exactly when the two lines meet, and the
45 lines of the quadrangle are the 45 tritangent planes.  This round builds both
sides from explicit forms, checks that they are the same graph, and reads off the
classical counts as computations rather than transcriptions.

The identification itself is classical (Schlafli; Cayley-Salmon; see
Saniga-Planat-Pracna, *The Veldkamp Space of GQ(2,4)*, arXiv:0903.0715).  What is
new here is the calculation: every board is constructed from a form, the two
constructions are checked against each other, and the counts are gated.

## Constructions

Two independent realisations of the same 27-vertex graph.

1. **Blow-up model.**  Blow up six points of PG(2,q) in general position.  The 27
   lines are the six exceptional divisors `E_i`, the 15 proper transforms of the
   lines `P_iP_j`, and the 6 proper transforms of the conics through five of the
   six.  Incidence is the intersection number on the surface, computed from the
   divisor classes `D = aH - sum b_k E_k` by `D.D' = a a' - sum b b'`.  Built over
   GF(4), GF(7), GF(8), GF(9) and GF(11).

2. **One equation.**  The Fermat cubic `x^3+y^3+z^3+t^3 = 0` over F_4 is smooth
   (its gradient is `(x_i^2)`) and carries exactly 27 rational lines.

The point of having both is that the blow-up model cannot be read off the plane
at q = 4 — see the tangency section — so an equation-level check is worth having.

## Results
### Gates
| gates | failed | digest |
| --- | --- | --- |
| 60 | 0 | `eddfd9f466c967fb` |

### Blow-up model, five fields
| field | six points | params | degree | plane-pairs disagreeing |
| --- | --- | --- | --- | --- |
| GF(4) | (0, 1, 5, 10, 16, 19) | (27, 10, 1, 5) | 10 | 30 / 210 |
| GF(7) | (0, 1, 8, 16, 25, 33) | (27, 10, 1, 5) | 10 | 12 / 210 |
| GF(8) | (0, 1, 9, 18, 28, 35) | (27, 10, 1, 5) | 10 | 6 / 210 |
| GF(9) | (0, 1, 10, 20, 31, 39) | (27, 10, 1, 5) | 10 | 6 / 210 |
| GF(11) | (0, 1, 12, 24, 37, 47) | (27, 10, 1, 5) | 10 | 4 / 210 |

### The same board from an equation
| field | points of PG(3,q) | lines | lines on the cubic | tritangent | params |
| --- | --- | --- | --- | --- | --- |
| GF(4) | 85 | 357 | 27 | 45 | (27, 10, 1, 5) |
| GF(7) | 400 | 2850 | 27 | 45 | (27, 10, 1, 5) |
| GF(5) | 156 | 806 | 3 | 1 | - |

### Classical counts, computed
| quantity | value |
| --- | --- |
| lines of the surface | 27 |
| tritangent planes (3-cliques) | 45 |
| four mutually meeting lines | 0 |
| sixers (6-caps) | 72 |
| double sixes | 36 |
| maximal 5-caps | 216 |
| cap spectrum c_0..c_6 | (1, 27, 216, 720, 1080, 648, 72) |
| chi = 1 - Z(-1) | 27 |

### The cap polynomial
`Z(x) = 72 x^6 + 648 x^5 + 1080 x^4 + 720 x^3 + 216 x^2 + 27 x^1 + 1 x^0`, degree 6.

| log-concave | min ratio | real roots | irreducible over Q | root range |
| --- | --- | --- | --- | --- |
| yes | 20/9 | 6 of 6 | True | -7.0701 to -0.0620 |

### Tangency: why the plane is not the surface
At q = 4 a conic has only q+1 = 5 points, exactly the five marked ones, while a line meets it twice over the closure with the second intersection rational; so `L_ij` is tangent to `C_i` at `P_j` and the two proper transforms meet on the exceptional divisor.  Counting common plane points therefore undercounts.

| field | disagreements with the plane-point rule |
| --- | --- |
| GF(11) | 4 |
| GF(4) | 30 |
| GF(7) | 12 |
| GF(8) | 6 |
| GF(9) | 6 |

The disagreement count changes with the field while the graph does not: on all five fields the incidence graph is `srg(27,10,1,5)`.

### F_5 has no six points in general position
Every six-arc of PG(2,5) is a conic (3100 of 3100), which is Segre's theorem at q = 5, so the blow-up model has no realisation over F_5. The model exists over F_4 (where the conic condition is vacuous because a conic has only five points) and over F_7 and above.

### Separation of the cospectral pair (gate only)
| board | c_1..c_7 |
| --- | --- |
| W(3,3) | (40, 540, 3240, 9450, 13824, 10080, 2880) |
| Q(4,3) | (40, 540, 3240, 9450, 13824, 10800, 5400) |

First difference at k = 6: (10080, 10800).  The value is already published in `K1972` and `K2077`.

## What this round does and does not claim

* The dictionary is classical.  The corpus did not contain it, so it is recorded
  with its literature, not presented as a discovery.
* `72` and `216` are **already owned** by the corpus as cap counts (`K1865`,
  `K1867`); here they reappear as computations and are identified with the
  classical sixers and maximal five-sets.
* The separation value `10080` vs `10800` at layer 6 is **already owned** by
  `K1972` and `K2077`.  It is reproduced here only as a gate.
* Real-rootedness of this board is owned by `K2519`; the increment here is that
  the polynomial is irreducible over Q, so no factorisation explains it.
* There is no proof of log-concavity in this round.

## Files

| file | role |
| --- | --- |
| `pg2.py` | GF(q), PG(2,q), conics, projective canonical forms |
| `cubic.py` | the six-point blow-up, divisor classes, GQ(2,4) from H(3,4) |
| `fermat.py` | lines of PG(3,q) and the Fermat cubic |
| `srg40.py` | W(3,3) and Q(4,3), both srg(40,12,2,4) |
| `caps.py` | cap counts, Sturm, log-concavity, rational roots |
| `run.py` | the gate suite, writes `output/model.json` and `output/timing.json` |
| `test_cubic.py` | 27 tests |
| `mutate.py` | mutation harness |

## Reproduce

```sh
python -B run.py                 # gates + output/model.json
python -B -m unittest test_cubic # 31 tests
python -B mutate.py              # mutation harness
python -B make_readme.py         # regenerate this file from the artifact

`model.json` is byte-identical across runs; the wall clock lives in
`timing.json`, so `git diff --exit-code output/model.json` is a real gate. Use
`-B` (or `PYTHONDONTWRITEBYTECODE=1`) after running the mutation harness: a
mutant in the bytecode cache outlives the restore, and because the restore gives
the file a fresh mtime the cache check does not notice.
```

# Round33 — `PSp(4,7)` orbits of all 1176 tracked spreads and global exchange-side non-containment

**Scope:** new scratch-only research, `scratch/spread-orbits-round33/` (about 0.11 MB total; no commits, no tracked edits). **Verdict:** the five explicit symplectic transvections of tracked round30 generate the **full `PSp(4,7)` line action**, whose orbit on the 1176 tracked spreads is **one orbit of size 1176**. The K3551 anchored residual UNSAT results for the 350 `R42` and 50 `R49` sides at `S0=spreads[8]` therefore pull back to **every side of every restricted `a=42`/`a=49` spread-exchange trade**: **no 100-line 2-cover (known or unknown) contains any such side.**

## Headline results

| object | total | orbit sizes under `G` | orbit count |
|---|---:|---|---:|
| spreads | 1,176 | `1176` | 1 |
| ordered pairs, intersection 8 (`a42`) | 1,029,000 | `411600, 411600, 205800` | 3 |
| ordered pairs, intersection 1 (`a49`) | 352,800 | `352800` | 1 |
| unordered side pairs (= unordered trades), `a42` | 514,500 | `205800, 205800, 102900` | 3 |
| unordered side pairs (= unordered trades), `a49` | 176,400 | `176400` | 1 |

* **Group order:** SymPy Schreier–Sims on the 400-line permutations gives `|G| = 138,297,600 = |Sp(4,7)|/2 = |PSp(4,7)|`. Hence the generated subgroup is the **full `PSp(4,7)` line action** (not a proper subgroup), and these are full `PSp` orbits; `Sp(4,7)` acts through the same quotient and has the same orbits on lines/spreads. Spread stabilizer: `138,297,600 / 1176 = 117,600` in `PSp` (`235,200` preimage in `Sp`).
* **Ordered `a42` orbits:** `O8_0` rep `(0,2)` size 411,600, stabilizer 336; `O8_1` rep `(0,4)` size 411,600, stabilizer 336; `O8_2` rep `(0,1)` size 205,800, stabilizer 672. Each is **self-transpose**, so the unordered trade orbits halve to `205800, 205800, 102900`.
* **Ordered `a49` orbit:** `O1_0` rep `(0,25)` size 352,800, stabilizer 392, self-transpose; unordered trade orbit 176,400.
* **Fixed-`S0` slices (`H=Stab_G(S0)`, order 117,600):** ordered `a42` slices have 350, 350, 175 partners, corresponding to `H`-orbits of sizes 350, 350, 175 on the 875 intersection-8 partners. The distinct anchored `R42` sets split into two `H`-orbits of 175: `O8_0` and `O8_2` both map into one (`D` orbit with 3 partners each: 2 in `O8_0`, 1 in `O8_2`), `O8_1` maps into the other. The ordered `a49` slice is all 300 partners, with all 50 anchored `R49`.
* **Anchor cross-check:** recomputed fixed-`S0` anchors exactly match K3551's recorded rows: 350/350 `a42` rows are distinct `S0\T` (42 lines), 50/50 `a49` rows are distinct `S0\{shared line}` (49 lines), and every recorded status is `UNSAT` (CaDiCaL195, 11,488 clauses / 9,136 clauses). Round33 read these recorded statuses and did not rerun the solver.
* **Exhaustive pullback:** for every ordered tracked pair `(U,V)` (1,381,800 ordered pairs, covering both sides of all 690,900 trades), the explicit witness permutation `toS0[U]` maps `U\ (U∩V)` onto an anchored `R` side of `S0`:
  * `a42`: all 1,029,000 ordered sides map into the 350 `R42` anchors; **all 350 anchors are hit** (175 each with multiplicity 2352 and 175 each with multiplicity 3528).
  * `a49`: all 352,800 ordered sides map into the 50 `R49` anchors; **all 50 anchors are hit**, each with multiplicity 7056.
* **Corollary:** since every anchored image is one of K3551's UNSAT residual completions and line-permutation pullback carries any 100-line 2-cover `C` to a 100-line 2-cover with the containing side, **no 100-line 2-cover contains either side of any restricted `a42`/`a49` trade**. This is universal over known/unknown covers, so the fixed-`S0` known-orbit containment-0 result is subsumed globally. It does **not** assert nonexistence of unrelated 2-covers not containing an exchange side, and round33 constructed no new cover.

## Files

| file | content |
|---|---|
| [README.md](README.md) | this summary |
| [REPORT.md](REPORT.md) | detailed methods, orbit tables, proof of corollary, scope and limits |
| [results/summary.json](results/summary.json) | compact machine-readable headline |
| [results/orbit_results.json](results/orbit_results.json) | full certificate: geometry/pack/generator checks, orbit tables, anchors, pullback counts, timings |
| [results/run.out](results/run.out) | stdout of the main run |
| [scripts/geom33.py](scripts/geom33.py) | self-contained clean-room `W(3,7)` geometry |
| [scripts/orbits.py](scripts/orbits.py) | main computation and verification |
| [scripts/summarize.py](scripts/summarize.py) | builds `results/summary.json` from the full certificate |

## Reproduce

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python scratch/spread-orbits-round33/scripts/orbits.py
python scratch/spread-orbits-round33/scripts/summarize.py
```

Total main-run wall about 50–52 s (Python 3.12, NumPy/NetworkX not needed, SymPy 1.14 for group order). Scratch total about 0.11 MB.

## Limits

* CaDiCaL `UNSAT` statuses are K3551's recorded results on the direct residual CNFs; round33 verified the row/anchor bijection and statuses but did not re-solve or export DRAT.
* The group-order step is a machine computation via SymPy's Schreier–Sims implementation, cross-checked against the `Sp(4,7)` order formula; it is not a hand/Lean proof.
* Global spread completeness (`pack1176` = all spreads) is K3536 and the exchange classification is K3553; round33 validated the pack, all pair intersections `{1,8}`, generator action into the pack, and all side images.
* The universal negative concerns 2-covers **containing an exchange side**. It is not a classification of all 2-covers and excludes no unrelated covers.

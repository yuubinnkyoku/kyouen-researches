# scratch/y0-escape-round19 — Round19 task-90 (fixed-Y0 residual escape)

New, gitignored scratch only. No tracked files edited, no commits. Reporter:
teammate `y0-escape19`; task-90. Full details in `REPORT.md`; aggregate in
`results_summary.json`; per-mask/per-run audit in `results.json`.

## Result in one line

**No E=0 witness and no state with E<16 was observed (bounded heuristic, not a
proof).** Overall minimum remains **E=16**; all round19 E16 masks are exact
copies of round18's **four distinct** E16 masks (six raw E16 rows included two
duplicates), with `{1:8,2:384,3:8}` defects on L103/H117. However, GLS
escaped into an **E24 plateau with new defect supports**: 2,008 E24 masks
from GLS alone (1,981 new vs round18; 1,253 with all defects outside
D=L103∪H117), and **2,937 distinct E24 masks overall** (2,910 new; 1,662
ordered defect supports; 1,835 masks with support entirely outside D). All
E24 states still have E=24 >16; no path from this plateau to E<16 was found.

## Headline checks

* `escape.exe selftest 4 0 2026122619`: `SELFTEST_OK` 160,000 weighted moves;
  incremental E, WE, wdeg and two-swap closed form checked by full recompute.
* 0 HIT rows / 0 valid E0. 536 audited TASK rows + 3,409 distinct VISIT masks
  (3,424 distinct masks incl. high task bests) independently re-expanded from
  tracked `frame_data.txt`: every mask 100 free lines, no Y0 bit, recomputed E
  equals reported E. Overall task-best min E=16.
* 10,832,124 accepted moves excluding kopt2 scans; ~140 s summed run wall,
  16 threads.
* GLS (64 tasks × 10 s + 16 × 2 s pilot): 0 hits; min E16 only from warm E16
  seeds; discovered 2,008 E24 plateau masks. Example new E24:
  `8204a0a241140910988d00908502826220149041440c8481822109219022114025240a410520131109029104c28422502250`
  (low `[2,57,65,73,89,105,351,353,354,355,356,357]`, high
  `[47,78,79,80,82,83,84,129,168,249,281,320]`, both disjoint from D).
* Kicked ILS from E24 plateau: mild kicks 6-18 (96 tasks × 5 s, 4.80M swaps):
  94 tasks only E24, 2 returned to old E16; no segment <16. Strong kicks
  20-50 (64 tasks × 4 s, 2.48M swaps): all min E24, 0 E16/E<24 segments.
* Recombination: 240 children (E16×E16, E16×E24, E24×E24 plateau), min child
  E16, none <16. Warm tabu (240 × 1.5 s, 1.79M swaps): all 210 children with
  E>24 improved; finals E16 95 rows (old 4 masks), E24 130 rows (127 distinct
  masks), 15 stayed E32..58; no E<16/E0.
* Fixed random point weights 1..5 warm pilot (16 × 2 s): no bestE below seed.
* `kopt2`: E16 are strict 2-opt minima (best 2-swap delta +16); E24 are
  zero-delta 2-swap plateau minima (best delta 0). No improving 2-swap in
  36 low seeds or 512 sampled GLS masks (510 E24 + 2 E16 distinct).

## Reproduce / files

```powershell
cd scratch/y0-escape-round19
python prepare.py
gcc -O3 -march=native -funroll-loops -fopenmp -std=gnu11 -o escape.exe escape.c -lm
.\escape.exe selftest 4 0 2026122619 dir=.
# full command list and logs: see REPORT.md section 5
python analyze.py
```

Key new sources: `escape.c` (derived from tracked round18 `ls.c`, reference
copy `ls_round18_ref.c`), `extract_seeds.py`, `collect_visits.py`,
`recombine.py`, `analyze.py`. Raw TSVs: `kopt2_seeds.tsv`, `kopt2_gls24.tsv`,
`smoke_kick.tsv`, `smoke_gls.tsv`, `smoke_wtabu_rand.tsv`, `gls_main.tsv`,
`kick_plateau.tsv`, `kick_plateau_strong.tsv`, `wtabu_children.tsv` (+ `.err`
wall logs). Aggregates: `results_summary.json`, `results.json`,
`recombine_stats.json`, `REPORT.md`. Total scratch ~7 MB, clean.

All inputs used read-only from tracked `research/experiments/`; every write
is inside this directory. No E0 line list/hex certificate exists.

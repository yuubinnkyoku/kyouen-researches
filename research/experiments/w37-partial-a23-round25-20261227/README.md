# partial-a23-round25 — homogeneous exact backtracking for partial-spread trades a=23 (task-113)

Scratch-only deliverable (`scratch/` is gitignored). **No tracked edits, no commits.**
All files are in `scratch/partial-a23-round25/` (about 4.0 MB, under the 200 MB cap).

## Headline

**Partial-spread trades of size a=23 do not exist under the round22 normalization
(`P0=line0`, `N` contains `{1,13,19}` crossing line0 at points 0,1,2), conditional
computationally.** The target was settled by one **complete homogeneous run of a
single fully fixed binary** (`pback_general.exe`, built fresh from
`pback_general.cpp`) over all `7^5 = 16,807` crosser tuples, 16 threads.

| quantity | a=23 (TARGET=23, NN=15) |
|---|---:|
| tuples completed / expected | **16,807 / 16,807** (missing 0) |
| threads | 16 |
| wall elapsed | **581.982 s** (about 9.70 min) |
| C-side DFS nodes | **16,191,092,792** |
| C leaves k=16 | 126 |
| C leaves k=18 | 8,820 |
| C leaves k=19 | 45,360 |
| C leaves k=20 | 215,712 |
| C leaves k=21 | 1,075,788 |
| C leaves k=22 | 3,053,484 |
| total C leaves = completionsTried | **4,399,290** |
| D-enumeration leaves (Dleaves) | **67,606,812** |
| exactCoverN invocations (d=0 k22 leaves + Dleaves) | **70,660,296** |
| exactCalls (passed early checks, entered recursion) | **0** |
| exactNodes (recursion nodes) | **0** |
| tuples capped | **0** |
| FOUND | **0** |
| rows_with_leaves | 16,806 |
| rows with a leaf k<=21 (D path eligible) | 16,758 |
| rows_with_Dleaves | 16,758 |
| rows with only new k22 leaves | 48 |
| rows with no leaf at all | 1 |
| max nodes tuple | 2,983,765 at idx 9219 |
| min nodes tuple | 895,789 at idx 6320 |
| raw progress SHA256 | `ca2316bba15681772c5fefec000f9d2698ee56a7191b8248e5b08c93e0962c0a` |
| final certificate SHA256 | `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9` |

Key facts:

- `progress_a23.tsv` is the raw per-tuple TSV written by the run (out-of-order
  completion, flushed per row). `progress_final.tsv` is the sorted authoritative
  certificate: `idx 0..16806`, one homogeneous `source` column, 16,807 rows.
- `results_summary_a23.json` is the per-target machine-readable summary (totals,
  hashes, invariants). `results_summary.json` is the combined round25 summary,
  including controls, audit status, artifact hashes, and the conditional prior chain.
- **No FOUND certificate exists for a23.** The only `*.FOUND.json` in the directory
  is the fresh a24 positive control. There is no capped tuple and no missing tuple.
- `exactCalls=0`, `exactNodes=0`: in every one of the **70,660,296** exactCoverN
  invocations, the **sound early necessary checks** rejected before the recursive
  exact-cover engine was entered. The negative therefore rests on (i) the exhaustive
  C/D enumeration and (ii) those elementary necessary conditions `nc >= NN` and every
  Z1 point being covered by at least one candidate line (REPORT §3). The recursion
  is positively exercised by the fresh a24 control (`exactCalls=1`, `exactNodes=16`,
  FOUND).
- **Fresh positive control** on the very same round25 binary, mode `a24`
  (TARGET=24, NN=16), tuple index 7,890: **FOUND**; counts identical to round23 and
  round24 (nodes 45,617; leaves k20:4,k21:14,k22:47,k23:75; completions 140;
  Dleaves 8,593; exactCalls 1; exactNodes 16). Independently re-verified with
  `common.verify`: sizes [24,24], incidence {0:208,1:192}, partial_spread=true,
  disjoint=true, pairwise skew both sides, crossings at points 0..7 exactly
  `(1,0),(13,1),(19,2),(25,3),(31,4),(36,5),(43,6),(51,7)`, P contains line0.
  Fresh FOUND certificate and progress row equal the tracked round23 and round24
  references.
- **Regressions on unused modes of the same binary** (single-thread samples
  `0..11` and `7890`, all fields compared): mode `a20` matches tracked round23
  `progress_final.tsv` 13/13 rows; mode `a21` matches tracked round24
  `progress_final.tsv` 13/13 rows; mode `a22` matches tracked round24
  `progress_a22_final.tsv` 13/13 rows; all found0/capped0. See REPORT §7.
- **Determinism**: independent single-thread reruns of indices `0..11` and `7890`
  for a23 match the 16-thread full-run rows exactly in every field (0 mismatches;
  13 indices). Also single-thread `a23` prefix12 and hint log totals are recorded.
- **Audit** (`audit_round25.py` -> `audit_report.json`, `ok=true`): geometry equals
  independent `common.get_geom()`; all 16,807 tuples independently checked for skew
  and crossings; fresh a24 control verified and matched to round23/round24; a20/a21/a22
  regression rows matched; raw progress equals finalized progress; stdout log totals
  equal summary totals; a23 single-vs-16-thread determinism; a20->a21->a22->a23
  cross-target leaf structure consistency; only the control FOUND file.

## Why the search is complete for general a (short version; full proof in REPORT.md)

Normalization (round22, same for every a>=8): fix the 8 N-lines crossing line0 as
lines 1,13,19 at points 0,1,2 and one of 7 lines through each of points 3..7. They
are pairwise skew, giving exactly `7^5=16,807` tuples. For a fixed tuple let Z0 be
the 56 off-line0 points on the 8 crossers.

For target `a=TARGET`, `NN=a-8`: any normalized partial-spread trade P,N has

- P = `{line0} u C u D`, where C is the set of P-lines hitting Z0. C covers Z0
  exactly once, is pairwise skew, `k=|C|`, and NC = points(C)\Z0 has size `8k-56`.
- D is the remaining `d = a-1-k` P-lines with r=0, i.e. lines in C12 (skew to line0
  and all 8 crossers), pairwise skew and point-disjoint from NC. `|R|=|points(D)|=8d`.
- Z1 = NC u R has size `8k-56+8d = 8(a-1)-56 = 8(a-8) = 8*NN`.
- The remaining `NN=a-8` N-lines (`N_extra`) are in C12, exclude D, are pairwise skew,
  and partition Z1 exactly; equivalently they form an exact cover of Z1 by NN lines.

Conversely any C,D,N_extra satisfying these conditions yield a valid normalized
partial-spread trade of size a. Thus the C++ enumeration is exact and both directions
hold. For a=23, NN=15: the new eligible leaf size is k=22 (d=0, direct exact cover
of NC of size 8x22-56=120), while all smaller-k leaves additionally enumerate
d=22-k D lines. Observed leaf counts show exactly this extension of the round24 a22
distribution (REPORT §5).

## Artifacts

- `pback_general.cpp`, `pback_general.exe` — round25 solver built fresh from the
  tracked round24 source. Changes vs tracked round24 `pback_general.cpp`
  (`pback_general_round24_ref.cpp`, SHA256 `4b2c6ef3...b3dd4`): header comment,
  geometry path `scratch/partial-a23-round25/geom.txt`, mode `a23 -> TARGET=23 NN=15`,
  unknown-mode message. `diff_vs_round24_pback_general.txt` is the full diff.
  `MAXT=24` arrays; `assert(NN==TARGET-8)`; `assert(Z1.popcount()==8*NN)` at every
  exact-cover entry; inherited fixes `exactCoverN` local-remainder pointer,
  `dmask.zero()` before `dfsD`, `foundP[k]=0` / `foundP[k+d]=0` for line0,
  crosser loops `50..56` inclusive. Compiled with GCC 15.2.0
  `g++ -O3 -march=native -fopenmp -Wall -Wextra`; warning transcript in
  `compile_stderr.log` (inherited style warnings only, no errors).
  SHA256 exe `e78bbcc624d977d7cae939c0d2aae6001ad784e9cdf9b60903666d40375cdfee`;
  source `a47c4581bbea741cb91a3e9e310c3eb6a853ca130f616909aeed49fde43a7eb4`.
  (The tracked round24 directory contains a prior compiled `pback_general.exe` in the
  workspace with hash `18e3a1ea...b966`, but `git ls-files` lists only its `.cpp`;
  that workspace exe is ignored/untracked and was **not** used for any round25 run.)
- `geom.txt`, `common.py`, `verify_found.py`, `finalize_results.py`, `analyze_run.py`
  — copied from tracked round24; `geom.txt` and `common.py` left byte-identical.
  `verify_found.py` extended only to accept a=23; `finalize_results.py` extended only
  for target a23 and its output naming. `common.get_geom()` is the independent
  geometry module used by the audit.
- `progress_a23.tsv`, `progress_final.tsv` — raw and authoritative a23 certificates.
- `results_summary_a23.json`, `results_summary.json` — per-target and combined summaries.
- `run_a23.log`, `run_a23.err.log`, `run_a23.pid`, `run_start.json` — run provenance.
  Launch record: started `2026-12-27 15:00:55.043 JST`, pid 29144, `OMP_NUM_THREADS=16`,
  `OMP_DYNAMIC=false`, caps all zero, single process invocation. `progress_a23.tsv`
  and `run_a23.log` last written 15:10:37 JST; process confirmed ended before
  finalization. `run_a23.err.log` is empty (0 bytes).
- `finalize_results.py` -> `finalize_a23.log` — audits per-row invariants and
  aggregates from raw TSV (never trusts stdout), writes final certificate + summary.
- `audit_round25.py` -> `audit_report.json` / `audit_run.log` — independent audit suite.
- `build_combined.py` -> `results_summary.json` — merges per-target summary, audit,
  controls, hashes, and conditional prior-chain context.
- `control24_progress.tsv`, `control24_progress.tsv.FOUND.json`, `control24.log` —
  fresh a24 positive control run of this round25 binary; `control24.err.log` empty.
- `regress_a20_prefix12.tsv/.log`, `regress_a20_hint.tsv/.log`,
  `regress_a21_prefix12.tsv/.log`, `regress_a21_hint.tsv/.log`,
  `regress_a22_prefix12.tsv/.log`, `regress_a22_hint.tsv/.log` — a20/a21/a22
  regressions on this binary.
- `regress_a23_single_prefix12.tsv/.log`, `regress_a23_single_hint.tsv/.log` —
  single-thread determinism reruns of the main target.
- `bench_a23_idx0.tsv/.log`, `bench_a23_idx7890.tsv/.log` — preliminary single-thread
  timing on two tuples before launching the homogeneous run (not part of the
  certificate; both are tiny and match the single-thread reruns).
- `pback_general_round24_ref.cpp` — unmodified reference copy of tracked round24 source.
- `results_summary.json` artifacts section records SHA256 of all compact artifacts,
  README.md and REPORT.md as finally built.

## Scope and conditional reading (do not overclaim)

- **Settled here, computationally and exactly under the round22 WLOG normalization:
  no normalized partial-spread trade with a=23.** Complete finite enumeration of all
  16,807 normalized tuples with a single homogeneous fully fixed binary,
  `found=0`, `capped=0`, `missing=[]`, `exactCalls=0`.
- **Combined conditional implication (prior tracked results cited, not reproved here):**
  - Partial-spread: tracked round9 CP-SAT gives a15..19 excluded; K3482/round23
    exhaustively excludes a20; K3484/round24 homogeneously excludes a21 and a22;
    round25 here exhaustively excludes a23. Thus no partial-spread trade of size
    a<24 exists, conditional computationally.
  - Nonpartial: tracked K3476 (a20), K3478 (a21), K3480 (a22), K3483 (a23) exclude
    all nonpartial sizes below 24 conditional computationally (with earlier tracked
    exclusions for smaller a).
  - Hence **all trade sizes a<24 are excluded conditional computationally**
    (a<=14 is additionally ruled out by tracked rigorous combinatorial arguments;
    strict combinatorial lower bound a>=15 is unchanged).
  - Known explicit a=24 trades exist in tracked artifacts (K3390 / `w37-trades25-20261226`:
    two explicit partial-spread examples; round23 normalized a24 hint; the fresh
    round25 control re-finds tuple 7890). Therefore **the minimum incidence-trade
    size is a=24 conditional computationally**.
  - This is a computer-assisted conditional conclusion, **not a rigorous combinatorial
    proof**; no DRAT/LRAT/Lean proof log and no independent second implementation were
    produced. a>=25 is not classified; no claim is made about 2-covers, asymmetric
    2-covers, or fixed-Y0 extension/non-existence. Nothing here is a new a24 result.

## Reproduction (from repo root, PowerShell)

```powershell
$dst = 'scratch/partial-a23-round25'
g++ -O3 -march=native -fopenmp -Wall -Wextra -o "$dst/pback_general.exe" "$dst/pback_general.cpp"

# positive control (fresh run; removes old FOUND file first)
Remove-Item "$dst/control24_progress.tsv.FOUND.json" -ErrorAction SilentlyContinue
$env:OMP_NUM_THREADS = '1'
& "$dst/pback_general.exe" a24 7890 7891 0 0 0 "$dst/control24_progress.tsv" > "$dst/control24.log" 2> "$dst/control24.err.log"
python "$dst/verify_found.py" "$dst/control24_progress.tsv.FOUND.json"

# regressions on unused modes and a23 single-thread determinism samples
& "$dst/pback_general.exe" a20 0 12 0 0 0 "$dst/regress_a20_prefix12.tsv"
& "$dst/pback_general.exe" a20 7890 7891 0 0 0 "$dst/regress_a20_hint.tsv"
& "$dst/pback_general.exe" a21 0 12 0 0 0 "$dst/regress_a21_prefix12.tsv"
& "$dst/pback_general.exe" a21 7890 7891 0 0 0 "$dst/regress_a21_hint.tsv"
& "$dst/pback_general.exe" a22 0 12 0 0 0 "$dst/regress_a22_prefix12.tsv"
& "$dst/pback_general.exe" a22 7890 7891 0 0 0 "$dst/regress_a22_hint.tsv"
& "$dst/pback_general.exe" a23 0 12 0 0 0 "$dst/regress_a23_single_prefix12.tsv"
& "$dst/pback_general.exe" a23 7890 7891 0 0 0 "$dst/regress_a23_single_hint.tsv"

# full homogeneous run (16 threads; observed wall 581.982 s)
$env:OMP_NUM_THREADS = '16'
$env:OMP_DYNAMIC = 'false'
& "$dst/pback_general.exe" a23 0 16807 0 0 0 "$dst/progress_a23.tsv" > "$dst/run_a23.log" 2> "$dst/run_a23.err.log"

python "$dst/finalize_results.py" a23
python "$dst/audit_round25.py"
python "$dst/build_combined.py"
```

See REPORT.md for exact observed logs, controls, audit evidence, and limits.

Full proof, implementation audit, bug history, per-run statistics and controls:
[REPORT.md](REPORT.md).

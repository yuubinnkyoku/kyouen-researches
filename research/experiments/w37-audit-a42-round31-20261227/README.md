# Round31 independent audit — restricted S0-contained `a=42` trade (`task-150`)

Auditor: `audit-a42-31`. This is a **new, untracked scratch audit directory only**; no tracked files were edited or committed. It audits worker `a42-restricted31`'s raw CP-SAT/HiGHS `a=42` witnesses and full positive-histogram scan.

## Verdict

**VALID / CONFIRMED.** Both raw witnesses independently reconstruct from `F49` parameters to explicit `W(3,7)` trades `(A,R)` with `|A|=|R|=42`:

- CP-SAT → `A_cpsat` (42 lines); HiGHS → `A_highs` (42 different lines, overlap 0); both → identical `R` (42 lines, `R⊂S0`).
- Each side is a 42-line partial spread covering the same 336 points once; incidence histogram `{0:64,1:336}`; `A∩R=∅`; `A` contains no `S0` lines; `A` lines are skew to `L0=57` and `L_inf=0`.
- Own explicit incidence check and tracked `common.verify` rerun: `ok=True`, `a=42`, `partial_spread=True`, `bipartite_edges=336`, each degree 8, `component_sizes=[[42,42]]`, `indecomposable=True`, zero double points.
- Model: 7 cells in each of six classes (`m_s=1`, `Σm_s=6`, total 42); all selected maps nonsingular; all 384 equations satisfied; all 8 direction multisets `{a+s u}` equal `T` exactly once.
- Full scan: own enumeration + own CP-SAT and own SciPy/HiGHS rerun of all 462 positive histograms (`Σm_s=6`) gives 461 infeasible in both engines and exactly one feasible histogram, `k=6`, `m=(1,1,1,1,1,1)` (index 461), matching worker statuses on all 462 cases. Worker feasible witnesses equal raw probe `x,y` exactly.

## Key witness values

- CP-SAT `A_hex`: `1002010080500280400014022010080500004002014020140080400805008014020100201100805008040000000000000000`
- HiGHS `A_hex`: `08000c0404042020200020300101808080008004040406020030001010101080808080404202020202020000000000000000`
- Shared `R_hex`: `2001004802009004800401004802401200002001200900401200800480200900480200100480240120080000000000000000`
- Sorted line lists, line hashes, hex, `T`, support points, parameter→line maps: see [REPORT.md](REPORT.md) and [results.json](results.json).
- Raw input SHA-256: `dcf7cf28c0d4131ffd288fa6cebbea93cab6bf3495550ebbeec9d0ec0bf1c3cc`.
- Tracked geometry SHA-256: `53a28a6d0304a06a9f3f5c3a542a88b974db54fa4d60e529dfab6f88d3e7cbb5` (matches round28).
- Worker full-scan certificate SHA-256: `451470843d26844020c87302c9889be3b1a1164e392919e81f68cf03ead01d41`.

## Artifacts

| File | Role |
|---|---|
| [REPORT.md](REPORT.md) | Full independent audit report, explicit sorted CP-SAT/HiGHS `A`, shared `R`, hex/SHA-256, incidence, full-scan evidence, caveats |
| [results.json](results.json) | Machine-readable witness audit: both engines' raw metadata/model checks, per-`u` sorted multisets, parameter→tracked-line maps, sorted line lists, hex, hashes, support points, `common.verify` status |
| [own_full_scan_results.json](own_full_scan_results.json) | Machine-readable full-scan audit: worker structural recomputation + all 462 own solver rows/statuses/timings + own validated feasible assignments |
| [audit_witness.py](audit_witness.py) | Independent `F49`/determinant/kernel/model checks, brute projective graph→tracked line mapping, explicit incidence and `common.verify` rerun |
| [audit_witness.out](audit_witness.out) | stdout log of witness audit (~12 s) |
| [audit_full_scan.py](audit_full_scan.py) | Independent enumeration/summary audit + own CP-SAT/HiGHS rerun for all 462 histograms |
| [audit_full_scan.out](audit_full_scan.out) | stdout log of full-scan audit (~41 s) |
| [common_verify_cpsat_rerun.json](common_verify_cpsat_rerun.json), [common_verify_highs_rerun.json](common_verify_highs_rerun.json) | Own `common.verify` reruns on reconstructed `A,R`; parsed content matches worker precomputed files |

Hash conventions: mask hex uses bit `i` = tracked isotropic line index `i`, 400-bit integer zero-padded to 100 lowercase hex digits; line/SHA-256 uses ASCII comma-separated ascending indices with no spaces/newline. Exact conventions and all hashes are in `REPORT.md` §2 and `results.json["hash_conventions"]`.

## Reproduce

From repository root:

```powershell
python scratch/audit-a42-round31/audit_witness.py
python scratch/audit-a42-round31/audit_full_scan.py --workers 6
```

Inputs are read-only worker scratch `raw_k6_witness_probe.json` / `certificate.json` (worker `common.py` only for its `common.verify`), tracked `wplane.py`/`quotient.py` geometry (via `common`), tracked round28 certificate (geometry/S0 identity) and tracked spread pack (S0 index 8). All newly written files are in this directory; total size is under 1 MB.

## Limits

Existence at `a=42` is an explicit finite witness certificate. The 461 infeasibilities are two-engine computational MILP/CP-SAT statuses from worker and own rerun, not DRAT/Farkas/Lean proofs; own rerun uses the same `θ=3` field representation. Uniqueness is only for the positive histogram at `a=42`, not for the `A` witness (CP-SAT and HiGHS `A` sets are disjoint). Earlier lower-bound exclusions (`a<42`) are inherited, not re-proved here; general/nonpartial trades, other spreads, and fixed-`Y0` extension are out of scope.

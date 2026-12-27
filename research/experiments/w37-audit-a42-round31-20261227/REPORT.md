# Independent audit — restricted S0-contained `a=42` trade witnesses (round31)

Auditor: `audit-a42-31` (task-150). Scope: read-only audit of worker `a42-restricted31`; all new files are under `scratch/audit-a42-round31/`. No tracked files were edited or committed. Date: 2026-12-27 (JST).

## 1. Verdict

**VALID / CONFIRMED.** The raw feasible witnesses from both engines reconstruct independently to explicit restricted `S0`-contained equal-incidence `a=42` trades in `W(3,7)`:

- **CP-SAT raw `x,y` → `A_cpsat` (42 tracked isotropic line indices), `R` (42 tracked indices).**
- **HiGHS raw `x,y` → `A_highs` (42 different tracked line indices), the same `R` (42 indices).**
- For each engine: `|A|=|R|=42`, both sides are partial spreads of 42 pairwise skew lines covering the same **336 points once**; the other 64 points have load 0. Incidence histogram is exactly `{0:64, 1:336}` on both sides, and the full 400-entry point-incidence vectors are equal. `A∩R=∅` as line sets.
- Own explicit tracked-geometry incidence check and the tracked `common.verify` (rerun by this audit) both return `ok=True`, `a=42`, `partial_spread=True`, `bipartite_edges=336`, `component_sizes=[[42,42]]`, `indecomposable=True`, and zero double points.
- Raw CP-SAT and HiGHS `y` sets are identical (`|T|=42`), giving the same `R`; their raw `x` sets and reconstructed `A` sets are disjoint (`|A_cpsat∩A_highs|=0`, symmetric difference 84).
- Model audit: every class `s=1..6` has exactly 7 selected cells, so `m_s=1`, `Σm_s=6`, total `x=42=y`; all 42 selected maps are nonsingular; all 384 equations `Σ_s x[s,t-su]=y[t]` (`t∈F49*`, `u∈μ8`) hold with zero mismatches; the 48 `t=0` rows are identically `0=0`; for **every one of the 8** directions `u∈μ8`, the multiset `{a+s u}` equals `T` exactly once.
- Full-scan unique-histogram summary independently **confirmed**: all 462 positive histograms with `Σm_s=6` were independently enumerated and rerun in own CP-SAT and own SciPy/HiGHS code. Both engines: 461 infeasible, and exactly one feasible histogram — index 461, `k=6`, `m=(1,1,1,1,1,1)`. Zero status disagreements with worker, zero nonstandard statuses. The worker's feasible-record witnesses equal the raw probe `x,y` exactly.

This is a new explicit extremal restricted `S0`-contained trade volume `a=42`, attaining the inherited conditional computational bound `a≥42` of K3527/K3530/K3534 and realizing the unique feasible positive histogram at `a=42`.

## 2. Evidence files and hashes

SHA-256 conventions:

- `mask_hex`: bit `i` (0..399) is tracked isotropic line index `i`; integer `Σ_{i∈S}2^i`, zero-padded 100 lowercase hex digits (same convention as worker `witness_hex.json`).
- `lines_sha256`: SHA-256 of ASCII comma-separated ascending line indices, no spaces/newline.
- `pairs_sha256`: SHA-256 of ASCII comma-separated sorted field elements written `a+bi` (integer component `b`; e.g. `0+1w`), no spaces.
- `support_sha256`: SHA-256 of ASCII comma-separated ascending point indices, no spaces.

| Artifact | Bytes | SHA-256 (lowercase) |
|---|---:|---|
| `scratch/a42-restricted-round31/raw_k6_witness_probe.json` (input) | 2070 | `dcf7cf28c0d4131ffd288fa6cebbea93cab6bf3495550ebbeec9d0ec0bf1c3cc` |
| `scratch/a42-restricted-round31/certificate.json` (worker full scan, input) | 382304 | `451470843d26844020c87302c9889be3b1a1164e392919e81f68cf03ead01d41` |
| `audit_witness.py` | 33652 | `401d1451e71b4d04145d1e1bf485ab6c8b7f40870c36beb9212ea02eaadbb18f` |
| `audit_witness.out` | 5825 | `a9dcb24ef59e4360f114f292ac918830340f169d58181878278d570ae8871e8e` |
| `results.json` (machine-readable witness audit) | 78837 | `b3b4d70babc2dd94bc438165c773b7cc8800ec87381d9985887a91dcb514fd86` |
| `common_verify_cpsat_rerun.json` | 1698 | `fcd7143c874e455075ce571e81b574433f25ab58ae500f439d88ac8021a42477` |
| `common_verify_highs_rerun.json` | 1698 | `df17d85c7fa0ed86873dabacc35c2a60924bcf32b76862313cfc10c1635d3039` |
| `audit_full_scan.py` | 22344 | `7f16e31a6134ddc2665f6b18918ed067fe591b233104cd8f7bcd677bdee2135e` |
| `audit_full_scan.out` | 3650 | `12531fbf55c94540804c48a7bfd4d6943ed2fc55c65393b2fd933859d0591a46` |
| `own_full_scan_results.json` | 379457 | `0dc9d24e5909f751ac4f232286460bb4d4b0571bf2c1c1a8924cfcc95d699294` |

All audit artifacts are well below 100 MB; total audit directory is under 0.6 MB. `results.json` contains the complete parameter-to-line maps, per-`u` multisets, all check fields and the 336 support indices. `own_full_scan_results.json` contains every own-rerun row including solver statuses/timings and own feasible assignments.

## 3. Raw witness and model audit

The worker raw JSON was read directly, without executing worker code to validate it. Raw `x` entries have form `[s,[a0,a1]]` encoding `a=a0+a1 w ∈ F49`, `s∈{1,..,6}`; raw `y` entries are `[t0,t1]` encoding `T⊂F49*`.

- Raw CP-SAT metadata: `OPTIMAL`, `wall=0.17901897430419922`, `conflicts=40`, `branches=4882`. Raw HiGHS metadata: status `0`, message `Optimization terminated successfully. (HiGHS Status 7: Optimal)`, `wall=2.9721908569335938`. These solver metadata are worker-reported; witness validity below does not rely on them.
- Each engine has 42 distinct `x` pairs, 7 in each of classes 1,2,3,4,5,6, and 42 distinct nonzero `y` pairs. No class is missing; `B={1,2,3,4,5,6}`, `m_s=1` for each class, `Σm_s=6`, `Σ|A_s|=7Σm_s=42=Σ_t y[t]`. This is the corrected `7m_s` class-row convention, not the retracted factor-7 round30 mistake.

### 3.1 Field and nonsingularity, checked from scratch

`F49=F7[w]/(w^2-3)` (`3` is a non-square mod 7; `w^2=3`). Frobenius `x↦x^7` equals conjugation `(a,b)↦(a,-b)` on all 49 elements; `F49*` has order 48, every nonzero has `x^48=1`. Independent computation gives
`μ8 = {(0,3),(0,4),(1,0),(2,1),(2,6),(5,1),(5,6),(6,0)}` (lexicographically sorted), size 8, equal to the set of sixth powers `{x^6:x∈F49*}`, with `-1∈μ8` and `-μ8=μ8`.

For `φ_{a,s}(x)=a x+s x^7` (`s∈F7` scalar), we computed the `F7` 2×2 matrix in basis `(1,w)`, its determinant, and explicitly enumerated its kernel on all 48 nonzero elements, for **all 343 pairs `(a,s)`**:

- total 343 maps; nonsingular 294; singular 49; counts by `s`: `s=0` has 48 nonsingular (0 singular), each `s=1..6` has 41 nonsingular and 8 singular;
- `det=0` iff a nonzero kernel exists, for every map; for `s∈F7*`, `det=0 ⇔ a∈s μ8`; the 8 forbidden cells per class are exactly the singular ones (each rank-1 map has kernel size 6 on nonzero vectors);
- every selected raw `(s,a)` lies in `VALID[s]=F49\(s μ8)` (41 allowed cells/class), has `det≠0` and empty nonzero kernel; all 42 selected graphs are isotropic (`β((1,φ(1)),(w,φ(w)))=0`).

This confirms the domain/nonsingularity encoding of the direct 0-1 model for both witnesses.

### 3.2 Equations and all-eight-direction multiset identity

For each engine independently:

- **384 equations (E):** for every `t∈F49*` (48 values) and every `u∈μ8` (8 values), we evaluated `Σ_{s=1..6} [ (s,t-su)∈X ]` from raw `x` and compared with `[t∈Y]`. Result: 384 rows, **0 mismatches**; 336 rows have RHS 1 / LHS 1, and 48 rows have RHS 0 / LHS 0. (42 `T` values × 8 directions = 336 unit rows; 6 non-`T` nonzero values × 8 = 48 zero rows.)
- **`t=0` rows:** for all `u∈μ8,s∈{1..6}`, `a=-su` lies in the forbidden coset `s μ8`, hence no raw `x` hits; the 48 `t=0` equations hold automatically with `y[0]=0`. Checked: `x_hits=0`.
- **All 8 multisets:** for every `u∈μ8`, built `{a+s u : (s,a)∈X}` from raw `x` (abstract slope multiset of the selected graphs). Each has 42 values, 42 distinct values, no zero, and every value has multiplicity exactly 1; its set equals raw `Y=T`. Thus all 8 multiset checks equal `T`, not merely a sum condition. Every per-`u` sorted multiset SHA-256 is `15bfaa14f308a94ff7c1af0644e7ad503376bd0d863679c81e32ff85820bd114`.

Both engines pass identically; `results.json` records the complete 8 sorted multisets under `model_audit.multiset_by_u`.

## 4. Independent mapping to tracked `W(3,7)` line indices

We used the round28 trace-model idea, re-derived rather than importing certificate code. With trace form `β((x,y),(x',y'))=Tr(xy'-x'y)` and `wplane` symplectic form `⟨u,v⟩=u0v2-u2v0+u1v3-u3v1`, the map

`T(x,y) = (2 x0, 6 x1, y0, y1)` satisfies `⟨T(x,y),T(x',y')⟩=β((x,y),(x',y'))` (checked on all 16 standard-basis pairs and 200 deterministic random pairs). Hence a graph `{(x,φ(x)):x∈F49}` becomes the projective line with generators `T(1,φ(1)), T(w,φ(w))`.

To avoid relying only on generator formulas, for every selected pair we **brute-generated its projective point set**: for all 48 `x∈F49*`, compute `y=φ_{a,s}(x)`, map `(x,y)` by `T`, normalize projectively over F7, and collect distinct points. Each graph yields exactly 8 projective points. We matched the resulting 8-tuple of tracked point indices against the dictionary of all 400 tracked `wplane` isotropic lines. The same brute procedure with `y=t x` (all 48 `x∈F49*`) reconstructs every `R` line.

- Tracked geometry built by `research/experiments/w37-3ovoid-plane-20261205/wplane.py`: 400 lexicographically sorted projective points, 400 isotropic lines as sorted 8-tuples of point indices, line index = position in that ordering. Tracked geometry SHA-256 over `"\n".join(",".join(map(str,L)))` is `53a28a6d0304a06a9f3f5c3a542a88b974db54fa4d60e529dfab6f88d3e7cbb5`, exactly the round28 certificate value.
- The quotient geometry used by worker `common.py` (`quotient.geometry(7)`) has identical point list and identical line list/order to `wplane.build(7)`; the same indices were used for both independent incidence checks and `common.verify`.
- All 42 `A` graphs per engine map to 42 distinct tracked lines; all 42 `R` graphs map to 42 distinct tracked lines. For every mapped line, brute graph point set equals the tracked line's 8-point set.
- Exact pair→line maps (`A_map_pair_to_line`, `R_map_t_to_line`) and per-class selected `a` values are in `results.json`.

### 4.1 Standard spread `S0` and containment

Independent brute construction of the 49 finite graphs `y=t x` (`t∈F49`, including `L0` for `t=0`) plus `L_inf` (points `(0,0,y0,y1)`, `y≠0`) gives 50 pairwise skew lines covering all 400 points. Sorted indices:

`[0,57,67,77,80,90,93,103,106,116,126,129,139,142,152,155,165,175,178,188,191,201,204,214,224,227,237,240,250,253,263,273,276,286,289,299,302,312,322,325,335,338,348,351,361,371,374,384,387,397]`

This equals the tracked round28 certificate `S0.indices`; `L0=57`, `L_inf=0`. It also equals spread pack index `8` in tracked `w37-spread-pack-round6-20261226/exactcover_all.json` (1176 tracked spreads; S0 is the unique spread equal to this set). For both engines:

- `R ⊂ S0`, with `L0=57` and `L_inf=0` not in `R`; explicitly `R = S0 \ {57,0} \ {126,188,250,263,325,387}`. The six omitted finite lines correspond to `T`'s six missing nonzero slopes `{1+6w, 2+5w, 3+4w, 4+3w, 5+2w, 6+1w}`; `|S0|-1-1-6=42`.
- `A∩S0=∅`; every `A` line is skew to `L0` and `L_inf` (consistent with the 294 nonsingular graphs of `s∈1..6`). No `A` line is an `S0` line.

Thus both witnesses genuinely satisfy the restricted `S0`-contained hypotheses, with `R⊂S0` and `A∩R=∅`.

## 5. Explicit reconstructed witnesses (sorted tracked line indices)

### 5.1 CP-SAT raw witness

`A_cpsat` (42 lines):

```
[66, 75, 84, 86, 95, 104, 108, 117, 128, 137, 146, 148, 159, 168, 170, 179, 190, 199, 210, 212, 221, 230, 232, 241, 254, 272, 274, 283, 292, 301, 305, 314, 316, 334, 343, 345, 356, 358, 367, 376, 385, 396]
```

- `A_hex` (100 digits): `1002010080500280400014022010080500004002014020140080400805008014020100201100805008040000000000000000`
- `A_lines_sha256`: `1f18f308a2e8bde4f1f074923dfee30e5b62217fa42f3bf055e0e975685f009a`

### 5.2 HiGHS raw witness

`A_highs` (42 lines):

```
[65, 73, 81, 89, 97, 105, 110, 118, 127, 135, 143, 151, 156, 164, 172, 180, 196, 197, 209, 217, 218, 226, 234, 242, 255, 271, 279, 287, 288, 296, 308, 309, 317, 333, 341, 349, 354, 362, 370, 378, 379, 395]
```

- `A_hex` (100 digits): `08000c0404042020200020300101808080008004040406020030001010101080808080404202020202020000000000000000`
- `A_lines_sha256`: `4b0dd660eeb95b40107c6ff0298c9183159abb2213a0a05c12e68a5b23ed5c10`
- `A_highs` and `A_cpsat` are disjoint: overlap 0, symmetric difference 84, union 84. Raw `x` pair overlap is also 0.

### 5.3 Shared `R` side (both engines)

`R` (42 lines):

```
[67, 77, 80, 90, 93, 103, 106, 116, 129, 139, 142, 152, 155, 165, 175, 178, 191, 201, 204, 214, 224, 227, 237, 240, 253, 273, 276, 286, 289, 299, 302, 312, 322, 335, 338, 348, 351, 361, 371, 374, 384, 397]
```

- `R_hex` (100 digits): `2001004802009004800401004802401200002001200900401200800480200900480200100480240120080000000000000000`
- `R_lines_sha256`: `aa1e6fe275a42634bac496177ef65226b661265da70ab11623190c5e7378ddbe`
- Same `T` for both engines, sorted `T` written as `a+bw` (integer pair components `[a,b]`): `0+1w,0+2w,0+3w,0+4w,0+5w,0+6w,1+0w,1+1w,1+2w,1+3w,1+4w,1+5w,2+0w,2+1w,2+2w,2+3w,2+4w,2+6w,3+0w,3+1w,3+2w,3+3w,3+5w,3+6w,4+0w,4+1w,4+2w,4+4w,4+5w,4+6w,5+0w,5+1w,5+3w,5+4w,5+5w,5+6w,6+0w,6+2w,6+3w,6+4w,6+5w,6+6w` (list of `[a,b]` pairs also in `results.json["comparison"]["T_pairs_sorted"]`).
- `T_sha256`: `15bfaa14f308a94ff7c1af0644e7ad503376bd0d863679c81e32ff85820bd114`
- `R` is the 42-line partial spread of `S0` lines for `t∈T`, as confirmed in §4.1.

## 6. Explicit incidence and `common.verify`

Own independent incidence audit (for each engine's `A` with shared `R`, on tracked line point sets):

- sizes `[42,42]`, distinct within each side, `A∩R=∅`; within each side all `C(42,2)=861` line pairs are skew (0 shared points).
- point load vectors `incA,incR` length 400: both histograms `{0:64, 1:336}`, `incA[p]=incR[p]` for all 400 points, max load 1 (partial spreads). Support sets of `A` and `R` coincide and have 336 distinct points.
- Brute-generated graph point union equals tracked line support for each side; every mapped `A`/`R` line's tracked 8-point set equals its brute graph point set. This validates the mapping at the point level, not only line indices.
- At each of the 336 support points there is exactly one `A` line and one `R` line. The resulting `A`-`R` intersection graph is simple bipartite with 336 edges; every `A` vertex has degree 8 and every `R` vertex has degree 8 (each line's 8 points lie on 8 distinct opposite-side lines); one connected component `[42,42]`, so the trade is indecomposable. Zero double points (`n2=0`, all Gamma degrees 0).
- `R⊂S0`, `A∩S0=∅`, `L0,L_inf∉R`, `A` lines skew to `L0,L_inf`; all reported in `incidence` blocks of `results.json`.

`common.verify`: this audit loaded worker `scratch/a42-restricted-round31/common.py` only to rerun its tracked `common.verify(A,R,lines)` on our independently reconstructed `A,R` and tracked geometry. For both engines it returned:

`ok=True, a=42, sizes=[42,42], distinct_each=True, disjoint=True, equal_incidence=True, incidence_hist={'0':64,'1':336}, partial_spread=True, n2=0, gamma_A_degrees_sorted=[0]*42, gamma_R_degrees_sorted=[0]*42, gamma_A_matching=True, gamma_R_matching=True, double_point_lines_ok=True, bipartite_edges=336, component_sizes=[[42,42]], indecomposable=True`

and `A`,`R` equal to our reconstructed lists. The rerun JSONs (`common_verify_cpsat_rerun.json`, `common_verify_highs_rerun.json`) are byte-for-byte equal in parsed content to worker's precomputed `common_verify_{engine}.json` (`matches_worker_precomputed_file=True`). Worker `geom_validation_{engine}.json` and `witness_lines.json` line lists also agree with our reconstruction (secondary cross-check only; our primary results are from raw JSON + brute mapping).

### Shared geometry support

- Support: 336 points, SHA-256 of ascending comma-separated point indices `125c0cb8e1a03c8975e3118481362efca72fa2ee1d96a6368588eb1350ea5142`.
- Support and zero-load lists are explicit in `results.json` (`shared_geometry_support.support_point_indices_ascending`, `...zero_load_point_indices_ascending`).

Support points (ascending):

`9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,36,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,56,58,59,60,61,62,63,64,65,66,67,68,69,71,72,73,74,75,77,78,79,80,81,83,84,85,86,87,89,90,91,92,93,95,96,97,98,99,101,102,103,104,105,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,156,157,158,159,160,161,162,163,164,165,166,168,169,170,171,173,174,175,176,178,179,180,181,182,183,184,185,186,187,188,190,191,192,193,195,196,197,198,200,201,202,203,205,206,207,208,209,210,212,213,214,215,216,217,219,220,221,222,223,224,226,227,228,229,230,231,233,234,235,236,237,238,240,241,242,243,244,245,247,248,249,250,251,252,254,255,256,257,258,259,260,261,262,264,265,266,267,268,269,270,271,272,274,275,277,278,279,280,281,282,283,284,285,287,288,290,291,292,293,294,295,296,297,298,300,301,303,304,305,306,307,308,309,311,312,313,314,315,316,317,319,320,321,322,323,324,325,327,328,329,330,331,332,333,335,336,337,338,339,340,341,343,344,345,346,347,348,349,352,353,354,355,356,357,358,359,360,361,363,364,365,367,368,369,370,371,372,373,374,375,376,378,379,380,382,383,384,385,386,387,388,389,390,391,393,394,395,397,398,399`

Zero-load complement (64 points):

`0,1,2,3,4,5,6,7,8,17,26,35,37,46,55,57,70,76,82,88,94,100,106,107,108,109,110,111,112,155,167,172,177,189,194,199,204,211,218,225,232,239,246,253,263,273,276,286,289,299,302,310,318,326,334,342,350,351,362,366,377,381,392,396`

## 7. Full-scan audit: all 462 positive histograms at `a=42`

Input: worker `certificate.json` (382304 bytes, SHA-256 `451470843d26844020c87302c9889be3b1a1164e392919e81f68cf03ead01d41`), generated by its full scan.

### 7.1 Independent enumeration and structural recomputation

The positive histograms are nonempty `B⊆F7*` with positive integer `m_s` and `Σm_s=6`. Own enumeration yields 462 distinct histograms by support size:

| k | count | profile/composition count |
|---|---:|---|
| 1 | 6 | 6 supports × 1 |
| 2 | 75 | 15 supports × 5 compositions |
| 3 | 200 | 20 supports × 10 compositions |
| 4 | 150 | 15 supports × 10 compositions |
| 5 | 30 | 6 supports × 5 compositions |
| 6 | 1 | 1 support × 1 |
| **total** | **462** | |

- Worker rows: 462, indices `0..461`; independent key set `(k,B,m_s)` exactly equals own 462 keys; no duplicates/missing. All `profile_desc`, dimensions, per-class `Σ7m_s=42` checks pass.
- From raw rows only: CP-SAT statuses `{INFEASIBLE:461, OPTIMAL:1}`, HiGHS statuses `{2:461, 0:1}`. Only feasible row is index 461, `k=6`, `B=[1..6]`, `m_s=1` for all six, profile `[1,1,1,1,1,1]`. Every other row is both infeasible; no `UNKNOWN`, timeout, `FEASIBLE`, nonstandard status, or feasibility disagreement.
- Independent recomputation from rows matches every worker `summary` field: counts by k, global and per-k status counts, feasible count/indices, infeasible-both count 461, empty disagreement/nonstandard/validation-failure lists, `all_returned_solutions_valid=True`, both max wall fields, and the single feasible histogram summary. All checks pass.
- Worker's feasible row raw CP-SAT `x,y` and HiGHS `x,y` equal the raw probe witness JSON exactly (`cpsat_x_equal=True`, `cpsat_y_equal=True`, `highs_x_equal=True`, `highs_y_equal=True`); CP-SAT branches 4882/conflicts 40 also match. Thus the detailed geometry audit above covers both full-scan feasible witnesses as well.

### 7.2 Own independent solver rerun of all 462

We did not stop at parsing worker records. `audit_full_scan.py` independently rebuilt the 0-1 multiset model from our own `F49`/`VALID` field code (`audit_witness.py`, `θ=3`) for arbitrary positive `m_s`, enumerated all 462 histograms, and solved each with **own** CP-SAT model and **own** SciPy/HiGHS MILP matrix:

`Σ_a x[s,a]=7m_s` for `s∈B`; `Σ_t y[t]=42`; `Σ_{s∈B} x[s,t-su]=y[t]` for all `t∈F49*,u∈μ8`; `x,y` binary; 41 allowed cells per class; `y[0]=0` automatic.

Solver versions: OR-Tools `9.15.6755` (CP-SAT, 1 worker, seed 1, exact integer, 60 s limit per case) and SciPy `1.18.0` embedded HiGHS MILP (float MIP with integrality tolerance recorded, 60 s limit). Own results (39–41 s wall total, 6 processes, `own_full_scan_results.json`):

| engine | infeasible | feasible | other/nonstandard | wall/timing note |
|---|---:|---:|---:|---|
| own CP-SAT | 461 `INFEASIBLE` | 1 `OPTIMAL` (idx461) | 0 | per-row timings in own JSON |
| own SciPy/HiGHS | 461 status `2` | 1 status `0` (idx461) | 0 | per-row timings in own JSON |

- Own status for every one of 462 histograms matches worker status for both engines: `status_disagreements_with_worker=[]`.
- Own only feasible key is `k=6, m=(1,1,1,1,1,1)` at own enumeration index 461.
- Both own feasible assignments were independently validated: 42 distinct `x` pairs (7 per class), 42 nonzero `y`, all selected cells nonsingular, all 384 equations zero mismatches, all 8 direction multisets equal `T` with multiplicity one. Both own solutions have `T_sha256=15bfaa14f308a94ff7c1af0644e7ad503376bd0d863679c81e32ff85820bd114`; exact own assignments are preserved in `own_full_scan_results.json` (`own_rows[461].cpsat.own_validation.x_sorted` and `.highs_milp.own_validation.x_sorted`).
- Note `k=1,m=(6)` is infeasible for a trivial legitimate reason: its class would need `7·6=42` distinct allowed cells among only 41; both engines still ran it and returned infeasible. This is a feature of the histogram, not a vacuous total-size inconsistency. All class sums remain `7m_s` and total `42` in both worker and own code.

**Conclusion of full scan:** within the audited positive-histogram model at `a=42`, the all-one `k=6` histogram is the only feasible one. This confirms the worker's unique-hist summary and all status counts both from raw records/core checks and from an independent two-engine rerun.

## 8. Scope, proof status, and caveats

- **Existence is an explicit finite certificate**, not a solver-status assertion: raw field assignments + brute projective graph→tracked line mapping + point incidence checks + `common.verify` establish a restricted `S0`-contained equal-incidence trade with `|A|=|R|=42`, both partial spreads, shared support 336, `R⊂S0`. This is unconditional subject to exact arithmetic and the standard tracked geometry definitions (which were matched against round28 hash and spread pack).
- The model equivalence is the inherited restricted model: `R` consists of `S0` finite nonzero linear graphs `y=t x` (`T⊂F49*`), `A` uses only `s∈{1..6}` nonsingular graphs `φ_{a,s}`, and equal point incidence is equivalent to the multiset identity `{a+s u}=T` for every `u∈μ8`, encoded as binary `x,y` with classes `7m_s`. We verified every selected map/line/incidence explicitly. The `k=6` all-one histogram gives `|A_s|=7` for each `s`, total 42.
- **Unique histogram vs unique witness:** the scan proves uniqueness only of the feasible positive histogram at `a=42` in this model. It does not claim uniqueness of `A` or of trades: CP-SAT and HiGHS raw witnesses here have disjoint `A` sets (42 each, same `R`), and own rerun may find further feasible `A` assignments; all are in the same histogram.
- **Computational infeasibility caveats:** the 461 infeasible histograms rest on integer/MILP solver statuses from worker CP-SAT+HiGHS and this audit's own CP-SAT+HiGHS rerun; no DRAT/LRAT proof, rational Farkas certificate, or Lean proof was produced. Both own rerun and worker use the same `F49` representation `w^2=3`; unlike the round30 auditor's alternate-field check, this audit's own rerun is an independent implementation in the same field. No timeout/UNKNOWN occurred; every case returned a definite solver status. Worker's four relaxed-direction positive controls exist in `certificate.json`; this audit did not independently rerun those controls, but own rerun found the full-8-direction feasible witness and validated it, so the full model is not trivially unsatisfiable.
- **Inherited lower bound not re-proved here:** the statement "42 is the minimum" combines this explicit `a=42` existence with K3527 (`7|a`), K3530 (`a=7,14,21,28` impossible) and K3534 (`a=35` impossible, conditional computational). This audit only certifies `a=42` existence and the full-scan unique positive histogram; it does not re-audit those earlier exclusions, and does not address other spread orbits, general/nonpartial trades, new 2-covers, or fixed-`Y0` extension. DRAT/Lean formalization is absent.
- No tracked files were modified, staged, or committed. Only new scratch files under `scratch/audit-a42-round31/` were written.

## 9. Reproduction

From repository root (`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`, PowerShell; Python with numpy, scipy, ortools, sympy/networkx as available):

```powershell
python scratch/audit-a42-round31/audit_witness.py
python scratch/audit-a42-round31/audit_full_scan.py --workers 6
```

- `audit_witness.py` takes ~12 s (geometry build dominates), rewrites `results.json`, `common_verify_{engine}_rerun.json`, prints witness lists/hex/hashes/checks to `audit_witness.out`.
- `audit_full_scan.py --workers 6` takes ~41 s, reads worker `certificate.json` and raw probe, writes `own_full_scan_results.json`, prints status summary to `audit_full_scan.out`. It refuses to pass unless own counts are exactly 461 infeasible + 1 feasible all-one and all statuses agree.
- Inputs are read-only: worker scratch `raw_k6_witness_probe.json`, `certificate.json` (and worker `common.py` for `common.verify`), tracked `wplane.py`/`quotient.py` geometry (via `common`), tracked round28 `certificate.json`, and tracked spread pack `exactcover_all.json`. No worker solver/validation code was imported to produce the witness reconstruction; own field/model checks and own full-scan solvers live in this audit directory.

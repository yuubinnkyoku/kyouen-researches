# Non-Singer-invariant m=4 line covers of W(3,7): GSp(4,7) transports, split tests, and bounded unfixed search

Status: finite exact computation and explicitly time-boxed negative probes, W(3,7), q=7.
New directory only; no tracked file was edited, committed, or pushed.

## Answer at a glance

1. **Explicit non-`S`-invariant m=4 covers exist and are easy to write down as
   GSp(4,7)-transports of the 12 Singer-invariant covers.** A cover `C` is
   invariant under one fixed order-25 subgroup `S`; a generic projective
   symplectic similitude `g` (`g^T J g = lambda J`, `lambda in F7*`) does not
   normalise `S`, so `g(C)` is still a 200-line m=4 cover but is not `S`-invariant
   and is not one of the 12. Three random outer-coset elements produced
   **36 distinct explicit covers** (`new_N000..new_N035`), all verified
   `{4:400}` and all non-`S`-invariant.
2. **These 36 are NOT a new projective orbit.** They are projectively equivalent
   to the Singer covers: each is `g(C)` for a checked `g in GSp(4,7)`, so they lie
   in the GSp orbit(s) of the 12 known covers. Their unsplittability is inherited
   from K3291 (`g^{-1}` maps any split back to a split of the source Singer cover).
   They must not be reported as genuinely new non-projective covers.
3. **Every one of the 48 explicit covers (12 mapped known + 36 transports) is
   unsplittable.** Exact HiGHS raw split MILP: **48/48 INFEASIBLE** (presolve on
   and off); independent pysat CaDiCaL195 direct exactly-2-of-4 split CNF:
   **48/48 UNSAT**; split witnesses found: **0**.
4. **Genuinely non-automorphic unfixed search is a bounded negative only.**
   Time-boxed unfixed SAT, CP-SAT, HiGHS MILP, and simulated-annealing probes
   found **no m=4 cover at all**, hence in particular no cover outside the GSp
   orbit of the 12. Direct unfixed disjoint-pair CP-SAT returned `UNKNOWN` at its
   210 s limit. No claim of non-existence is made.

All geometry and covers here use **one fixed indexing**: the wplane indexing
of `w37-3ovoid-plane-20261205/wplane.py` (form `J0`). Known census-indexed
Singer covers were transported explicitly with `T` and checked point-by-point;
no census line index is used directly.

## 1. Fixed geometry, mapping and the subgroup S

`common.py` rebuilds `wplane.build(7)` (400 points, 400 isotropic lines, 8 points
per line, 8 lines per point). Inputs read from tracked files only:

* 2-covers in wplane indexing from `w37-3ovoid-satcl-20261205/output/`:
  `Y0 = dual_q7_m2.json`, `seed1 = q7_m2_seed1.json`,
  `seed2 = q7_m2_seed2.json`; each re-verified 100 distinct lines, `{2:400}`.
  Hashes: Y0 `sha256:b0aa52a8…f7049`, seed1 `sha256:33c1e357…6d1`,
  seed2 `sha256:66639718…eec` (full values in `output/cover_analysis.json`).
* 12 Singer covers and `index_map.json` from `w37-singer-m4-split-20261225/output/`.
  `census_to_wplane_line` maps census line `c` to wplane line `w`; for all 400
  lines the stored census 8-point sets, passed through
  `census_to_wplane_point`, equal `wplane.iso_lines[w]` exactly. The 12 mapped
  covers each re-verified 200 lines, `{4:400}`; overlaps with Y0/seed1/seed2
  reproduce K3291 (`Y0` 46..54, `seed1` 41..59, `seed2` 35..65).

Singer generator in wplane coordinates: `g_w = T g_1 T^{-1}` from class `a=1`.
Checked exactly: `g_w^25 = I`, no `g_w^e` (`1<=e<25`) is a scalar matrix
(projective order 25), `g_w` preserves `J0`. Its induced permutations of the 400
points and 400 lines were computed from coordinates; its 16 line orbits of size
25 and 16 point orbits of size 25 coincide as sets with the mapped census orbits.
Thus this is the same subgroup `S` as in K3291, now acting on wplane indices.
For each of the 12 covers, `|C ∩ g_w^e C| = 200` for all `e=0..24` and the 16
fixed-orbit intersection counts are eight 25s and eight 0s.

Mapped known covers (canonical sorted line indices and full records in
`output/cover_analysis.json`):

| id | hash of 200-line set | `|C∩Y0|` | `|C∩seed1|` | `|C∩seed2|` |
|---|---|---:|---:|---:|
| known_c00 | `sha256:179d1f59e813aee6636cd383f6221f5355f5ea99aee9084a0086d72613801adb` | 53 | 41 | 52 |
| known_c01 | `sha256:be16debf044a1c170e498e63e87866c39156d5a4bf352b45fc653727c05b7230` | 49 | 56 | 65 |
| known_c02 | `sha256:103a389cf52a4534074f4805560bfc16ccd9d1e7526b6a301be754b8a860150c` | 51 | 51 | 56 |
| known_c03 | `sha256:0bfa0a1f29fa6e1e4084a6397d25d3b754805e0f8a4a4b2b962e23119c80a7fe` | 50 | 47 | 45 |
| known_c04 | `sha256:04ffb4d59ed86886217037a8934620c59d2a185a4363a47420c2881f945b3690` | 50 | 53 | 48 |
| known_c05 | `sha256:cb24664bab94a0df64b58f5a88e4c4da6ea0c3d315ab977dde81df58bdfa3104` | 46 | 55 | 52 |
| known_c06 | `sha256:39f1e99fa8f9808cb7a9d3b7ba5f5af28740546b93c6d82f1f20c546c9366217` | 54 | 45 | 48 |
| known_c07 | `sha256:97a8edd20a865a7b10d1206480c6324635cf6a48d5252a3efa3d082038ea514e` | 50 | 47 | 52 |
| known_c08 | `sha256:dff64537021db505a00126ae0c0dd681a808b6158bea4177afb9956840117b50` | 50 | 53 | 55 |
| known_c09 | `sha256:3925e3f3e6da496a21b5baed2f81f1938bb7b6e08514a5370e9db2f9dd76cfbb` | 49 | 49 | 44 |
| known_c10 | `sha256:8c3a8e42dd916fe6693bc2b387ebc58d9b765feb32a8f5b8f58021dc2428af46` | 51 | 44 | 35 |
| known_c11 | `sha256:3120fac5dc769d54d73d24d5568a922720de5bea77c41aa2d9ca1ee4e868e636` | 47 | 59 | 48 |

(Hash = SHA-256 of the 400-bit line-set bitmask, 50 little-endian bytes; see
`common.cover_hash`.)

## 2. GSp(4,7) transport: explicit non-S-invariant covers (same projective orbit)

`orbit_images.py` samples projective similitudes. `g in Sp(4,7)` is a random
product of 8..32 symplectic transvections `tau_{v,t}(x)=x+t<x,v>v`
(`v in F7^4\{0}`, `t in F7*`). The outer GSp coset is obtained by
`D*g`, `D=diag(1,1,3,3)`, where `D^T J0 D = 3 J0`. Every sampled matrix is
checked exactly. Its point permutation is computed from coordinates and its
line permutation by mapping line point sets; the image of each Singer cover is
then re-verified directly.

Run `--seed 20261226 --target 36 --per-source 3` (runtime 2.66 s). The first
three sampled elements were all outer-coset; each gave 3 new distinct images of
each of the 12 sources (36 images total):

| statistic | value |
|---|---|
| sampled group elements `g` | 3 (all outer coset `D*g` with multiplier 3) |
| images tested / emitted distinct | 36 / 36 |
| images landing in known 12 | 0 |
| images `S`-invariant | 0 |
| invalid images | 0 |
| duplicate images among the 36 | 0 |
| `|g(C) ∩ C|` with its own source | 76..116 |
| `|g(C) ∩ D|`, D among the 12 known covers | 75..125 (no 0, no 200) |
| `|g(C) ∩ Y0|` | 37..63 |
| `|g(C) ∩ seed1|`, `|g(C) ∩ seed2|` | 37..63, 40..60 |

The 36 are saved as `emitted_new_covers` in
`output/orbit_psp_outer_sample.json` (each: sorted 200 wplane lines, hash,
source cover id, explicit transport matrix `g`, overlap vector with all 12
known covers, overlaps with Y0/seed1/seed2). In `output/cover_analysis.json`
they are `new_N000..new_N035` with `source.transport_g`. Example first cover:
`new_N000`, source `c00`, hash
`sha256:4791c6f8bdd6914ba7cf17ebf32297ecd378cfe9125442ca12bc608575277d43`.
All 36 hashes are listed in `output/cover_analysis.json`; the 48 hashes (12+36)
are pairwise distinct.

Non-`S`-invariance is established several ways per cover: the 16 fixed `S`-orbit
intersections are not 0/25 (counts range 6..19, all 16 sum to 200);
`|C∩g_w^e C| < 200` for every `e=1..24` (observed nontrivial values 82..123),
so the `S`-stabilizer is only exponent `0`. Since the covers are explicit
`g(C)`, they remain in the GSp orbit of the Singer cluster: **non-`S`-invariant
is not the same as non-projectively-equivalent**.

Structural invariants observed (detail in JSON): every one of the 48 covers has
a 24-regular 200-vertex line-collinearity graph, 2400 edges, 1600 triangles,
and adjacent lines always have 2 common neighbours. **Correction (round3):**
the skew common-neighbour histogram is NOT the same for all 48; it has three
profiles, one for each rank class:

* `{c00,c06,c07,c08}` (rank 8): `{0:525,1:1325,2:5325,3:5175,4:3200,5:1600,6:350}`;
* `{c01,c02,c09,c10}` (rank 7): `{0:500,1:1275,2:5675,3:4950,4:2950,5:1775,6:375}`;
* `{c03,c04,c05,c11}` (rank 6): `{0:475,1:1400,2:5325,3:5175,4:3200,5:1525,6:400}`.

Each of the 36 new images has the profile and rounded spectrum of its named
source (max deviation 0.0 at 6 dp). The 200-line graph spectrum separates the
12 Singer covers into the same three classes of four (K3291 rank classes).
These are invariants, not a proof of projective orbit classification.

## 3. Split tests for every explicit cover

A split of a 200-line cover `C` is a subset `H ⊂ C` of 100 lines with every point
on exactly 2 lines; `C\H` is then also a 2-cover, and the two halves are disjoint.
For all 48 covers in `output/cover_analysis.json`:

| method | model | status | timing | witnesses |
|---|---|---|---|---:|
| scipy.optimize.milp / HiGHS, presolve on | 200 binaries, 400 equalities `sum=2`, 1600 nonzeros, row degrees `{4:400}`, column degrees `{8:200}` | **48/48 status 2 INFEASIBLE** | 0.072–0.403 s each, total 6.91 s | 0 |
| same raw MILP, presolve off | same | **48/48 status 2 INFEASIBLE** | 0.070–0.319 s each, total 6.59 s | 0 |
| pysat CaDiCaL195 direct SAT | 200 vars, 400 points × 8 clauses (exactly 2 of the 4 cover lines through each point) = 3200 clauses | **48/48 UNSAT (`False`)** | 0.029–0.138 s each, total 2.66 s; 451–812 conflicts | 0 |

No timeout occurred in any split test. Zero positive witnesses were found, so
there are no half-cover witnesses to compare with Y0 by PSp images; no PSp search
for halves was performed because the set of halves is empty.

For the 12 known covers this reproduces K3291. For the 36 new images the
unsplittability has a solver-independent transport proof: `g` induces a bijection
on the 400 isotropic lines preserving incidence, so a 100-line load-2 subset of
`g(C)` would map under `g^{-1}` to a 100-line load-2 subset of `C`, impossible by
the exact rational orbit-count integrality certificate of K3291 (a coordinate of
`M u=50·1` forced to 25/2). The fresh HiGHS/CaDiCaL results on each image are
independent solver corroboration.

Relation to Y0/seed1/seed2: for the 36 new covers, overlaps with Y0 are 37..63,
seed1 37..63, seed2 40..60, so none contains or is disjoint from a known 2-cover
in this sample. In fact no GSp image of a Singer cover can contain or be disjoint
from Y0: containing Y0 would split it; if disjoint from Y0 then Y0 lies in its
complement, which is another GSp image of a Singer cover (complements of the 12
are among the 12) and is unsplittable, again a contradiction. Overlaps with the
12-cover cluster are 75..125, never 0 or 200.

## 4. Genuinely non-automorphic unfixed search: bounded negatives only

No solver below was given a blocking clause against the 12 or the 36; these are
plain unfixed searches. None produced any cover, so none produced a cover outside
the GSp orbit of the 12. Machine-readable table:
`output/unfixed_search_summary.json`.

### m=4 covers, unfixed (400 line variables, exactly 4 of 8 lines per point, `y_0=1` WLOG)

`y_0=1` is lossless because PSp(4,7) is transitive on the 400 isotropic lines.

| probe | encoding / model | time budget and outcome |
|---|---|---|
| pysat Glucose4, direct | 400 vars; per point 56 negative + 56 positive width-5 clauses (at most/at least 4); 44,801 clauses; random initial phases, seed 1 | launched 04:09:50, stopped 04:20:09 local (~619 s): **no answer** before kill; log `output/sat_g4_direct_s1.log` |
| pysat CaDiCaL195, totalizer | `CardEnc.equals(bound=4,totalizer)` per point; 19,600 vars, 42,401 clauses; shuffled variable order, seed 1 | launched 04:09:51, stopped 04:15:56 (~365 s): **no answer** before kill; log `output/sat_cad_totalizer_s1.log` |
| pysat CaDiCaL195, seqcounter | `CardEnc.equals(bound=4,seqcounter)` per point; 13,200 vars, 25,601 clauses; shuffled order + random phases, seed 2 | launched 04:09:52, stopped 04:15:56 (~364 s): **no answer** before kill; log `output/sat_cad_seq_s2.log` |
| OR-Tools CP-SAT free | 400 bools, 400 `sum=4` rows, `y0=1`; 4 workers, seed 1 | `UNKNOWN` in 30.10 s (wall 33.94 s), 0 solutions; `output/cpsat_free_s1_w4_30.json` |
| OR-Tools CP-SAT with valid hint | same + `AddHint` of valid cover `new_N000`; 8 workers, seed 1 | `UNKNOWN` in 210.43 s (wall 214.18 s), 0 solutions returned; `output/cpsat_hintN000_w8_210.json` |
| HiGHS MILP zero objective | 400 binaries, 400 equalities, `y0=1`; presolve on | status 1, time limit reached after 20.397 s, no primal; `output/milp_zero_s1_20.json` |
| HiGHS MILP random objective | same, random normal objective, seed 1 | status 1, time limit reached after 20.025 s, no primal; `output/milp_rand_s1_20.json` |
| simulated annealing, random starts | 200 selected lines; exact 1-swap delta; objective `f=sum_p(load_p-4)^2`; T from 20 to 0.2, 7 restarts of 4 s, seed 1 | 30 s, no cover; best `f` per restart `64,68,74,66,64,64,68`; `output/ls_probe_rand_30.json` |
| simulated annealing, Singer/kernel starts | alternating the known cover (initial f=0 trivial) and Singer+25 random swaps; T 8→0.2, 4 s per restart, seed 2 | 30 s, no new cover; nontrivial best `f=56` (kernel restarts); `output/ls_probe_sing_30.json` |

A first unlogged CaDiCaL direct probe was also killed after >120 s with no
answer. SAT probes that were killed by the time box have no JSON verdict; the
only claim is "no SAT/UNSAT answer observed in the stated time". CP-SAT
`UNKNOWN` is resource-limited, not a proof of infeasibility.

### Direct disjoint pair of 2-covers, unfixed

`pair_search.py` (OR-Tools CP-SAT, 4 workers, seed 1): 800 booleans `a_L,b_L`;
400 constraints `a_L+b_L<=1`; for each of 400 points `sum_{L through p} a_L=2`
and `sum_{L through p} b_L=2`; `a_0=1` WLOG (PSp transitive on lines, pair
unordered). Any solution extends to a split m=4 cover `A union B`.
Result: **`UNKNOWN` at the 210 s limit (wall 214.04 s), 0 solutions**
(`output/pair_free_s1_w4_210.json`). No disjoint pair was found; no
infeasibility is claimed.

### Scope

* Exact verified facts: 36 explicit GSp transports are valid non-`S`-invariant
  m=4 covers; all 48 explicit covers are unsplittable by three independent
  solver runs, and transport + K3291 gives a non-solver proof for the 36.
* Bounded negatives: no genuinely non-automorphic cover and no disjoint 2-cover
  pair was found within the stated time boxes. No exhaustive classification of
  m=4 covers, no proof that only the GSp orbit exists, and no general-q statement
  is made.
* The three sampled group elements were all in the outer GSp coset; no claim is
  made about PSp-inner images or about how the 12 split into GSp orbits. Each new
  cover is individually an explicit member of the GSp orbit of its source.

## 5. Files and reproduction

Environment used: Python 3.12.13, numpy 2.5.1, scipy 1.18.0 (HiGHS),
python-sat 1.9.dev27 (CaDiCaL195, Glucose4), OR-Tools 9.15.6755, Windows.
Generated files are text/JSON, total well under 2 MB.

```
cd research/experiments/w37-nonsinger-m4-20261226
python common.py                    # ~2 s: build fixed geometry, map/verify known covers and S
python orbit_images.py --tag psp_outer_sample --seed 20261226 --target 36 --max-g 120 --per-source 3
python analyze_covers.py --orbit-files output/orbit_psp_outer_sample.json --out cover_analysis.json --presolve-off --sat-split
python -u cpsat_search.py --tag free_s1_w4_30 --time 30 --workers 4 --seed 1 --max-sols 10
python -u cpsat_search.py --tag hintN000_w8_210 --time 210 --workers 8 --seed 1 --hint-file output/hint_N000.json --max-sols 12
python -u pair_search.py --tag free_s1_w4_210 --time 210 --workers 4 --seed 1
python -u milp_search.py --tag zero_s1_20 --objective zero --seed 1 --time 20
python -u milp_search.py --tag rand_s1_20 --objective random --seed 1 --time 20
python -u local_search.py --tag probe_rand_30 --time 30 --seed 1 --init random --move random --t-start 20 --t-end 0.2 --restart-time 4 --verbose
python -u local_search.py --tag probe_sing_30 --time 30 --seed 2 --init singer,kernel --perturb 25 --move random --t-start 8 --t-end 0.2 --restart-time 4 --verbose
# SAT probes: sat_search.py --tag ... --solver glucose4|cadical195 --encoding direct|totalizer|seqcounter with time box; killed probes have no JSON.
```

| file | role |
|---|---|
| `common.py` | fixed wplane geometry, known 2-cover loading, census→wplane transport and verification, Singer generator transport/orbits, cover hash/verification |
| `orbit_images.py` | random Sp/GSp similitudes via transvections + outer `D`; exact checks; emits explicit non-S transports |
| `analyze_covers.py` | per-cover verification, invariants, graph data, HiGHS raw split MILP (presolve on/off), CaDiCaL195 split SAT |
| `cpsat_search.py`, `pair_search.py`, `milp_search.py`, `sat_search.py`, `local_search.py` | bounded unfixed searches (m=4 cover; disjoint 2-cover pair; MILP; SAT; annealing) |
| `output/orbit_psp_outer_sample.json` | 36 explicit non-S covers, transport matrices, overlaps, sampled group elements |
| `output/cover_analysis.json` | all 48 covers: canonical line lists, hashes, verification, S-invariance/orbit counts, overlaps, graphs/spectra, every split status and timings |
| `output/analyze.log`, `output/orbit_psp_outer_sample.log` | full per-cover logs |
| `output/unfixed_search_summary.json` | consolidated bounded-search parameters, outcomes, timings, best objectives |
| `output/cpsat_*.json`, `output/pair_*.json`, `output/milp_*.json`, `output/ls_*.json`, `output/sat_*.log`, `output/hint_N000.json` | raw probe evidence |

## 6. Suggested K wording

Draft (Japanese; provisional number, not written outside this directory):

```
title: "W(3,7) の Singer 不変 m=4 直線 cover の GSp(4,7) 移送は非 S 不変な明示 cover を 36 個与えるが、すべて同じ射影軌道に属し 2-cover に分割できない。非自己同型な新規 m=4 cover と素な 2-cover 対は unfixed 有限時間探索では未発見（有界負結果）"
kind: computation
status: computed (exact part) + bounded negative (search part; possibly split/describe as open)
topics: [geometry, verification, search-methods]
relations:
- depends_on K3291: "Singer 不変 12 cover の非分割性は K3291 の厳密軌道カウント証書を使用。本項は wplane 添字へ移した 12 個を再検証し、その GSp 像 36 個も非分割であることを移送と solver 検算で示す"
- related K2903: "既知 2-cover Y0, seed1, seed2 と 36 移送像の交差は各 37..63,37..63,40..60。含む/素の関係はない"
- related K1708: "Singer 系 m=4 cover は GSp 作用で非 S 不変な明示 cover を生む。ただし射影軌道は新しくない"
scope: "W(3,7) 固定 wplane 添字。12 既知 Singer cover の明示 GSp 移送 36 個の検証・非 S 不変性・非分割性、および unfixed 探索の時間上限付き負結果。非自己同型な m=4 cover の存在・非存在や完全分類は主張しない"
evidence: |
  (1) 12 Singer cover を census→wplane の T と点集合で厳密移送、{4:400} 再検証。g_w=Tg_1T^{-1} は位数25、16 直線軌道25本。
  (2) ランダム GSp 3 元（すべて外側 coset, 検定済み）で 12×3=36 個の異なる m=4 cover。全 36 が非 S 不変（S 軌道交差数は 0/25 でない、|C∩g_w^eC|<200 for e=1..24）、既知12とも補集合とも不一致、互いに相異。しかし各々が明示 g(C) なので GSp 軌道内。
  (3) 48 cover の分割を HiGHS 生 MILP 200 binary/400 eq で presolve on/off とも 48/48 INFEASIBLE、CaDiCaL195 の直接 exactly-2-of-4 CNF も 48/48 UNSAT、witness 0。36 個は K3291 の整数性障害を g^{-1} で引き戻す非 solver 証明もある。
  (4) unfixed 探索: CaDiCaL direct/totalizer/seqcounter と Glucose direct は 364–619 s で答なし kill、CP-SAT free 30 s/hint 210 s は UNKNOWN・解0、HiGHS 20 s は time limit・primal なし、SA 30 s は best f 56–64（f=0 が cover）。直接素対 CP-SAT 210 s は UNKNOWN。自己同型でない新 cover や素対は未発見であり、非存在の証明ではない。
```

If a shorter proposition-style title is preferred:

> "GSp(4,7)-transports of the Singer-invariant m=4 covers of W(3,7) give 36 explicit
> non-S-invariant covers, but they stay in the Singer projective orbit(s), and all
> are unsplittable; unfixed time-boxed searches found no genuinely non-automorphic
> cover and no disjoint pair of 2-covers."

# Round25 / task-115 report — Y0 geometric stabilizer, orbits, E16/E24 closure, lex-leader CP-SAT

**Bottom line.** The full geometric stabilizer is **H = Aut_geom(Y0) = Stab_PGSp(4,7)(Y0)**, of order **16**, entirely inside PSp(4,7), abstractly the dihedral group **D16** (`r^8=s^2=1, s r s = r^-1`). The tracked exhaustive PGSp orbit histogram was recompiled and rerun from scratch: 276,595,200 projective elements, min overlap **2**, overlap-100 count **16**, PSp 16 / outer coset 0. The induced action has **25 regular orbits of size 16 on the 400 points**, **31 orbits on all 400 lines** (`21x16, 7x8, 1x4, 2x2`), **9 orbits on Y0** (`5x16, 2x8, 2x2`), and **22 orbits on the 300 free lines** (`16x16, 5x8, 1x4`). The E16 defect set D is one regular H-orbit. H-closure of the four tracked E16 seeds produces **8 distinct valid E16 masks in two H-orbits of size 4: the 4 tracked masks + 4 new E16 masks** (same E=16, I=408, hist `{1:8,2:384,3:8}`, defects exactly on D), each with V4 stabilizer of order 4. The three tracked E24 seeds have three disjoint free H-orbits of size 16 (48 images; 45 outside the tracked three). A 300 s 16-worker CP-SAT run of the full 300-free-line model with an exact full-300-bit lex-leader under all 15 nonidentity H elements returned **FEASIBLE with the canonical E16 incumbent E=16 and raw dual bound 400 (only E>=0)**; **no improvement, no E0 witness, no proof**. All work is new scratch under `scratch/y0-orbits-round25/` (<1 MB); no commits, no tracked edits.

## 1. Exact geometric group H

* Geometry is rebuilt directly from tracked `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`: 400 projective points of PG(3,7) (first-nonzero coordinate normalized to 1), 400 isotropic lines of W(3,7) (8 points each, each point on 8 lines), Y0 = 100 original line ids with loads `{2:400}`.
* `gsp_orbit_hist.c` (tracked exhaustive-orbit tool from `w37-frame-pgl-orbit-20261225/tools`) was compiled to `gsp_orbit_hist.exe` and rerun on tracked `frame_data.txt` into this scratch directory. The fresh full histogram differs from the tracked one only in the `wall_s` comment (`4.725` vs `9.612`): `TOTAL pairs=276595200 sum_overlap=6914880000 min_overlap=2`, `hist[100]=16` (PSp 16, outer 0). The fresh `.small` matrix/witness dump has the same 2,096 non-comment lines as a multiset: overlaps `{100:16, 2:32, 3:256, 4:1792}`. Full log `gsp_hist_repro.log`.
* The 16 overlap-100 projective matrices are extracted from the fresh dump and independently checked in `stab.py`: every matrix is nonsingular mod 7, maps the 400 frame points bijectively to themselves, maps each of the 400 isotropic lines to an isotropic line, and maps the Y0 line set onto itself. All satisfy `M^T J M = c J` with `c in {1,2,4}` (squares), so all 16 lie in PSp(4,7). Multipliers: `c=1:6, c=2:2, c=4:8`. They are projectively distinct and closed projectively as matrices and as permutations on points, all lines and free lines.
* Closure in permutation representation is 16 elements; element orders (same in point, 400-line and free-300 actions): `{1:1, 2:9, 4:2, 8:4}`. H element indices `0..15` have orders `[1, 2, 2, 2, 2, 8, 2, 4, 2, 2, 2, 2, 8, 8, 4, 8]`.
* Abstract structure: element `r` = H-index 5 has order 8; element `s` = H-index 1 has order 2; `s r s = r^{-1}`; `<r,s>` closure has 16 elements. Order distribution forces **D16**. H-index 0 is identity.
* Exhaustiveness: the orbit-stabilizer identity on the fresh exhaustive PGSp histogram gives `|Stab_PGSp(Y0)| = 276,595,200 / (276,595,200/16) = 16`. Since the 16 verified matrices already form a subgroup of order 16, they are the entire geometric stabilizer. The histogram also shows all other overlap counts are multiples of 16 by free left multiplication of H; the multiplicity of overlap-3 near covers is 256 matrices = 16 images; overlap-4 is 1792 = 112 images; overlap-100 is 16 = 1 image.
* Smallest image overlap is **2** (`hist[2]=32` = two distinct images each with 16 stabilizer representatives). Thus no PGSp image of Y0 is disjoint from Y0 (min overlap 2), consistent with tracked round orbit results.

## 2. H-orbits on points and lines

### 2.1 Points: 25 orbits, all size16 (semiregular)

Every point stabilizer is trivial. Full partition (orbit id / size / members):

| orbit | size | points |
|---|---:|---|
| P0 | 16 | 0 53 90 128 173 211 256 350 351 352 353 354 355 356 357 388 |
| P1 | 16 | 1 45 80 117 155 162 169 176 183 190 197 203 233 270 307 386 |
| P2 | 16 | 2 46 57 65 73 81 89 91 97 105 122 160 240 278 309 396 |
| P3 | 16 | 3 27 64 114 124 138 144 153 194 250 255 257 272 316 331 397 |
| P4 | 16 | 4 8 18 24 28 31 41 44 54 83 141 157 222 287 345 361 |
| P5 | 16 | 5 9 63 126 127 132 201 221 230 264 268 277 294 327 334 358 |
| P6 | 16 | 6 56 96 113 150 164 207 210 232 276 299 314 336 342 346 362 |
| P7 | 16 | 7 36 66 107 195 212 214 229 235 241 260 282 308 312 317 364 |
| P8 | 16 | 10 17 61 98 119 142 170 193 228 244 286 288 337 339 390 395 |
| P9 | 16 | 11 34 79 101 118 120 163 184 204 215 217 223 247 289 376 394 |
| P10 | 16 | 12 55 69 74 116 158 202 231 245 248 249 263 301 344 365 383 |
| P11 | 16 | 13 23 59 71 151 171 178 219 234 251 311 315 320 323 374 391 |
| P12 | 16 | 14 16 85 86 140 143 188 200 208 236 265 284 322 332 372 380 |
| P13 | 16 | 15 25 82 102 106 115 130 133 135 182 196 206 243 313 369 384 |
| P14 | 16 | 19 48 77 99 168 189 218 237 242 258 259 262 329 340 359 368 |
| P15 | 16 | 20 43 62 93 146 154 159 181 213 216 267 300 328 335 370 382 |
| P16 | 16 | 21 37 100 104 139 161 175 252 274 292 296 303 318 330 360 392 |
| P17 | 16 | 22 42 75 94 108 123 125 172 187 205 266 273 281 297 367 387 |
| P18 | 16 | 26 33 87 88 112 148 166 179 226 246 271 293 304 338 363 371 |
| P19 | 16 | 29 40 70 76 129 131 147 152 156 185 238 295 306 343 373 399 |
| P20 | 16 | 30 49 67 68 110 134 145 165 174 209 220 225 275 326 381 389 |
| P21 | 16 | 32 51 60 78 121 186 191 280 302 319 321 324 341 349 366 385 |
| P22 | 16 | 35 39 84 95 177 199 227 253 254 279 283 290 298 310 377 379 |
| P23 | 16 | 38 52 58 92 136 137 167 180 224 239 261 269 305 348 378 398 |
| P24 | 16 | 47 50 72 103 109 111 149 192 198 285 291 325 333 347 375 393 |

### 2.2 Lines: 31 orbits on all 400; Y0 and free-line restrictions

Full line-orbit size histogram on all 400 lines: **`16:21, 8:7, 4:1, 2:2`** (31 orbits; 21*16+7*8+4+2*2=400). Y0 has **9 orbits** (`16:5, 8:2, 2:2`); free 300 has **22 orbits** (`16:16, 8:5, 4:1`). The two partitions together are the full all-400 partition.

**Y0 line orbits (original line ids):**

| orbit | size | members |
|---|---:|---|
| Y0 | 16 | 0 58 64 128 171 193 198 221 257 293 313 321 326 372 385 397 |
| Y1 | 16 | 7 16 78 108 137 149 154 178 242 263 264 329 334 342 355 374 |
| Y2 | 16 | 8 33 55 132 143 170 179 202 224 283 291 301 309 318 333 380 |
| Y3 | 16 | 26 76 82 87 98 100 116 124 134 168 190 241 267 338 367 391 |
| Y4 | 8 | 38 66 95 166 183 229 232 358 |
| Y5 | 8 | 44 159 188 237 250 276 300 396 |
| Y6 | 16 | 74 90 120 205 211 213 230 247 268 274 282 345 346 363 368 387 |
| Y7 | 2 | 103 117 |
| Y8 | 2 | 146 302 |

**Free-line orbits (local free ids = positions in sorted free list):**

| orbit | size | members |
|---|---:|---|
| F0 | 16 | 0 17 32 55 61 78 98 111 128 175 205 232 247 273 279 283 |
| F1 | 16 | 1 16 22 46 69 147 157 162 163 193 215 246 261 262 282 294 |
| F2 | 16 | 2 12 73 74 105 120 130 158 217 227 245 252 257 269 280 293 |
| F3 | 16 | 3 8 13 28 48 85 135 152 171 182 191 221 237 242 274 288 |
| F4 | 8 | 4 15 79 91 142 179 248 284 |
| F5 | 16 | 5 14 38 59 95 110 122 189 203 210 223 231 244 277 281 299 |
| F6 | 16 | 6 24 34 50 77 80 104 118 132 151 167 173 219 243 260 285 |
| F7 | 8 | 7 26 52 100 153 218 236 289 |
| F8 | 16 | 9 25 53 101 133 143 154 159 170 178 222 235 240 256 265 291 |
| F9 | 16 | 10 18 27 49 68 70 102 108 129 131 155 169 230 234 239 286 |
| F10 | 16 | 11 29 36 51 94 103 123 134 165 168 201 208 220 238 241 287 |
| F11 | 16 | 19 44 65 75 89 117 125 127 136 149 166 183 195 200 224 263 |
| F12 | 16 | 20 47 60 67 84 97 138 141 145 148 180 181 184 192 204 278 |
| F13 | 16 | 21 39 64 72 83 93 107 112 150 185 188 211 228 254 292 297 |
| F14 | 8 | 23 35 37 43 54 146 196 295 |
| F15 | 16 | 30 45 56 81 88 92 113 137 156 176 197 214 229 249 264 270 |
| F16 | 16 | 31 41 57 63 99 109 115 116 198 202 206 253 258 266 275 298 |
| F17 | 16 | 33 40 58 71 106 160 174 187 212 216 250 255 267 271 290 296 |
| F18 | 16 | 42 62 82 87 90 96 121 139 161 194 207 213 226 251 268 276 |
| F19 | 8 | 66 86 140 172 186 190 209 272 |
| F20 | 4 | 76 124 126 225 |
| F21 | 8 | 114 119 144 164 177 199 233 259 |

### 2.3 Special lines 103, 117 and the overlap-3 lines {117,137,302}

* Note: **137 and 302 are also Y0 lines** (Y0 orbit Y1 and Y2 respectively), not free lines; the three lines of the overlap-3 near-cover `{117,137,302}` all belong to Y0.
* **Lines 103 and 117 form one H-orbit of size 2** (`[103,117]`, id 28 in merged Y/free index). Each individual line is fixed setwise by the same subgroup K of order **8**, H-indices `[0,2,3,4,7,8,11,14]`, element orders `{1:1, 2:5, 4:2}` (D8); the other 8 elements of H swap 103 and 117.
* Because H is semiregular on points, K acts regularly on each line's 8 points (one orbit of size 8 on line103 and one on line117); the 16 elements of H transitively permute the 18 points of the two lines.
* Line **137** lies in the regular Y0 orbit Y1 of size 16 and has trivial line stabilizer (only identity fixes it).
* Line **302** lies in the Y0 orbit `[146,302]` of size 2, stabilizer order **8** with element orders `{1:1, 2:1, 4:2, 8:4}` (cyclic C8); lines 146 and 302 are interchanged by the other 8 elements.
* The near-cover overlap set `{117,137,302}` is therefore distributed as: 117 in size-2 orbit `{103,117}`, 137 in regular orbit Y1, 302 in size-2 orbit `{146,302}`; the H-translates produce the 16 distinct overlap-3 images counted in the exhaustive histogram.

## 3. Defect set D, E16 H-closure and new E16 states

* D = the 16 points on original Y0 lines 103 and 117. It is **H-invariant and is exactly one regular point orbit** (point orbit id 12, size16). Every tracked E16 seed has loads 1 on the 8 points of one of lines 103/117 and loads 3 on the 8 points of the other (two orientations).
* **The four tracked E16 masks are not H-invariant.** Each has orbit size **4**, stabilizer order **4** (Klein four V4). H acts on each mask's low/high sets within D; the two V4 subgroups fixing images are `[0,2,3,11]` and `[0,3,4,8]`, conjugate in H.
* Across the four tracked seeds, the 16*4=64 H-images collapse to **8 distinct valid E16 masks** (all recomputed: 100 distinct free lines, E=16, I=408, hist `{1:8,2:384,3:8}`, defects exactly 8+8 supported on D). They form **two orbits A and B of size4**:

  * **Orbit A** = tracked `E16:0`, tracked `E16:2`, and new `N4`, `N5`.
  * **Orbit B** = tracked `E16:1`, tracked `E16:3`, and new `N0`, `N1`.

* All eight masks, grouped by H-orbit (hex bit order = original line id; low orientation = Y0 line whose 8 points have residual load1):

| orbit | label | tracked idx | orientation | low points | hex |
|---|---|---:|---|---|---|
| A | E16:0 | E16:0 | 117_low | [16, 86, 143, 200, 208, 265, 322, 372] | `0520c404219201888821815802053009442c10209808885241050340c025104848840c80864051500930486180351220c822` |
| A | E16:2 | E16:2 | 103_low | [14, 85, 140, 188, 236, 284, 332, 380] | `0c412600340491200d208c110610608a0410a8484888109218812812402508520c08c0c82808485802282306250889122414` |
| A | NEW:N4 | **new** | 103_low | [14, 85, 140, 188, 236, 284, 332, 380] | `410541205102a089049014430214832102206118428209405090a2120285420a1104a00e48024128a0420b4108a1814a4430` |
| A | NEW:N5 | **new** | 117_low | [16, 86, 143, 200, 208, 265, 322, 372] | `4204a10c02a43003110119028a015100c218504092109184890409208215421111084804854842222150602a091c0858280c` |
| B | NEW:N0 | **new** | 117_low | [16, 86, 143, 200, 208, 265, 322, 372] | `02102c8c0611200910189c0604048308c21480600a18158608080a6012301a0038060c03092208230948221b018150526024` |
| B | NEW:N1 | **new** | 117_low | [16, 86, 143, 200, 208, 265, 322, 372] | `03402222521201281180a8580094210a22250061100c51460085016022a2104848242404450920520a60280d412130685012` |
| B | E16:1 | E16:1 | 103_low | [14, 85, 140, 188, 236, 284, 332, 380] | `4404c508411448801981104a0c4042630020d8080a128a014a00a43042086308018c2282600a0158280218442c8900c4a20a` |
| B | E16:3 | E16:3 | 103_low | [14, 85, 140, 188, 236, 284, 332, 380] | `8404620065241110882410d2050242228440aa00c402189488208a01c03050904908448661001150028a89042e0c09282860` |

* **The four new E16 masks** (absent from all 168 pre-existing tracked `w37-y0-*` text/output files searched by exact full hex):

  * `02102c8c0611200910189c0604048308c21480600a18158608080a6012301a0038060c03092208230948221b018150526024` — low orientation 117, low `[16, 86, 143, 200, 208, 265, 322, 372]`, high `[14, 85, 140, 188, 236, 284, 332, 380]`.
  * `03402222521201281180a8580094210a22250061100c51460085016022a2104848242404450920520a60280d412130685012` — low orientation 117, low `[16, 86, 143, 200, 208, 265, 322, 372]`, high `[14, 85, 140, 188, 236, 284, 332, 380]`.
  * `410541205102a089049014430214832102206118428209405090a2120285420a1104a00e48024128a0420b4108a1814a4430` — low orientation 103, low `[14, 85, 140, 188, 236, 284, 332, 380]`, high `[16, 86, 143, 200, 208, 265, 322, 372]`.
  * `4204a10c02a43003110119028a015100c218504092109184890409208215421111084804854842222150602a091c0858280c` — low orientation 117, low `[16, 86, 143, 200, 208, 265, 322, 372]`, high `[14, 85, 140, 188, 236, 284, 332, 380]`.

* The new states are all **E=16**, not E<16 and not E0. They are H-symmetry images of the tracked E16 basin: H preserves energy. The round18/19/21 search had observed only four distinct E16 masks; the symmetry closure supplies four more valid E16 minima. The canonical (lex-min under natural free-line order) representative of orbit A is new mask `N4` (`41054120...`); orbit B's canonical representative is tracked `E16:3` (`84046200...`), and the global lex-min among all eight E16 masks is tracked `E16:3`.

## 4. E24 tracked seeds under H

* Each of the three tracked E24 seeds has **trivial stabilizer** and a free H-orbit of **size 16**; the three orbits are disjoint, so the closure gives **48 distinct valid E24 images** (all recomputed: E=24, I=412, hist `{1:12,2:376,3:12}`). Their defect sets are not contained in D (`low_in_D=False`, `high_in_D=False`).
* **45 images lie outside the three tracked hints.** Of these, 20 already occur verbatim in pre-existing tracked round18/19/21 raw outputs; **25 were not found in those 168 pre-existing tracked text files** and are additional E24 records (still E=24, no improvement).

## 5. Symmetry breaking for the residual Z: exact lex-leader CP-SAT

* Z need not be H-invariant. Since H fixes Y0 setwise, it acts on the set of feasible residual masks by permuting the 300 free-line bits. Any disjoint 2-cover Z has trivial stabilizer in Aut(W) (K3293), hence each H-orbit of solutions has exactly 16 distinct translates. Imposing a lex-min representative is therefore exact and loses no solution.
* `solve_sb.py` uses the tracked round23 compact chord model unchanged: 300 Bool `x_l`, `sum x=100`, 400 loads `L_p=sum_{p in l} x_l`, `I_p=C(L_p,2)` via chords `I_p >= a L_p - a(a+1)/2 (a=1..5)`, `I_p in 0..15`, valid cut `sum I_p>=400`, minimize `I=sum I_p` with `E=2(I-400)`. No lines fixed, no neighborhood restricted.
* Added exact lex-leader for the fixed variable order `0..299`: for each of the 15 nonidentity `g in H`, prefix vars `p_g(0..299)` with `p_0=1`, `p_{t+1} <=> p_t AND (x_t == (g.x)_t)`, and forbidding `p_t=1, x_t=1, (g.x)_t=0` where `(g.x)_t = x_{g(t)}` and `g(t)=free_perms[g][t]`. 4,500 auxiliary Bool variables, 26,940 added linear constraints before presolve (after CP-SAT presolve: 5,508 vars, 15,319 constraints).
* Independent pure-Python audit: forced prefix values satisfy the linear encoding **iff** direct lexicographic comparison over the H-translate holds; 4,912 tests (112 H-images of the seven tracked E16/E24 seeds + 4,800 random-mask translates) agree exactly. On 300 random masks at densities {0.1,0.25,1/3,0.5,0.75}, each full 16-element orbit has exactly one distinct lex-min representative. For the tracked seeds, 19 of 112 translated images satisfy the lex-leader, exactly the expected count: 4 per E16 orbit canonical occurrence (16 total) + 1 per E24 orbit (3).
* **Warm hint:** a canonical E16 representative, namely global lex-min tracked `E16:3` hex `84046200...`; its 4-element E16 orbit has canonical rep `8404...` (the orbit A canonical is the new mask `4105...`). The CP-SAT log reports `The solution hint is complete and is feasible. Its objective value is 408.`
* **Run `sb_full300_w16_s1`** (`sb_full300_w16_s1.json`, `logs/sb_full300_w16_s1.log`): OR-Tools CP-SAT 9.15.6755, 16 workers, seed 1, `max_time_in_seconds=300`, default parameters otherwise. Build 0.90 s; `#Bound 1.20s best:inf next:[400,6000]`; `#1 1.21s best:408 next:[400,407] complete_hint`; search start 1.22 s; wall 300.514 s; final **status FEASIBLE** (time limit), objective **408**, raw best bound **400**.
* **Result:** incumbent is exactly the canonical hint: E=**16**, I=408, Q=8, hist `{1:8,2:384,3:8}`, hex `8404620065241110882410d2050242228440aa00c402189488208a01c03050904908448661001150028a89042e0c09282860`, independently round-tripped through `geom.eval_hex`, verified lex-leader under H, Y0-overlap 0. Raw bound 400 maps to rigorous integer **I>=400, Q>=0, E>=0** only (E even); no nontrivial bound (not even I>=401). No second solution and no bound-improvement line appeared. Aggregated worker table from the log: 34,072,779 branches, 849,902 conflicts, 12,846 restarts, 481,410,690 Boolean propagations, 409,689,341 integer propagations across the 14 rows (two portfolio entries idle at 0). The top-level `num_branches`/`num_conflicts` fields in the JSON are 0 because CP-SAT returned before its final response aggregation; the table totals are the actual work.
* **Honest verdict:** symmetry breaking did not produce an E<16 incumbent or a nontrivial lower bound in this 300 s single-seed run; fixed-Y0 residual remains open. No claim that lex-leader helps or hurts versus unsymmetrized search is made from this one run (round23 unsym ran 1200 s with the same bound400/incumbent408 outcome). No E0 witness, no huge result.

## 6. Limits and reproduction

* `stab_results.json` holds full verified matrices, permutations, orbit partitions, D actions, all 8 E16 masks with per-element images/stabs, E24 orbit details. `results_summary.json` is the compact machine-readable aggregate.
* Exhaustive full-stabilizer conclusion: recompiled tracked `gsp_orbit_hist.c` rerun produced the complete projective PGSp overlap histogram; direct matrix/line checks verify the 16-element subgroup. This is a finite exhaustive computation, not a hand proof of the enumeration itself (the enumeration tool is tracked prior research).
* New E16/E24 findings are same-energy symmetry images; they do not lower E or solve fixed Y0. 'New' for E16 means absent from all pre-existing tracked `w37-y0-*` text outputs; it is a record search, not a claim about unrecorded scratch.
* Reproduce in scratch: `gcc -O3 -march=native -fopenmp -std=c11 -o gsp_orbit_hist.exe <tracked tools/gsp_orbit_hist.c>`; `./gsp_orbit_hist.exe <tracked input/frame_data.txt> gsp_hist_repro.txt`; `python stab.py`; `python solve_sb.py --time 300 --workers 16 --seed 1 --tag sb_full300_w16_s1 --out sb_full300_w16_s1.json`; `python make_report.py`.
* Files: `stab.py`, `stab_results.json`, `gsp_hist_repro.txt`, `gsp_hist_repro.txt.small`, `gsp_hist_repro.log`, `gsp_orbit_hist.exe`, `geom.py` (copy of tracked round23 geometry loader), `tracked_hints.json` (copy), `solve_sb.py`, `sb_full300_w16_s1.json`, `logs/sb_full300_w16_s1.log`, `sb_search_stats.json`, `make_report.py`, `results_summary.json`, `REPORT.md`, `README.md`.

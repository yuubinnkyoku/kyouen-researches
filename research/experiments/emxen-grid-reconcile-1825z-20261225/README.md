# emxen-grid-reconcile: two parallel threads on E_m×E_n, cross-validated (K3297)

Session: 1825z fastlane, 2026-12-25 (task 5, after task 4's gcdnoncyc CLOSE).
Knowledge item: **K3297**.

## What happened

The repo contains TWO parallel, mutually-unaware research threads on the
SAME code family:

- **Thread A** (notation `E_m×E_n`, "emxen" items): K3221-K3225 (basics,
  odd×odd CRT, E_2×E_n boundary, status), then K3253 (GRID-CYC/E_3×E_9),
  K3254 ((4,4)=RM(1,4), (3,6)), K3255 (squares), K3256 (G_6 supergroup),
  K3258 (m odd), K3259/K3260 (full-cycle counting), K3263 (CYC-OBS/DIM-OBS),
  K3265 (dim≤20 sweep), K3273 (Aut(E_4×E_n)), K3274 (both even), K3275
  ((4,odd n) single class), K3276 (THM-GCD-NONCYC assembly).
- **Thread B** (notation `grid(E_m,E_n)`, "grid-gcd" items): K3233 (odd
  2-factor classification), K3234 (**all-parity 2-factor classification:
  cyclic ⟺ gcd(m,n)=1 for all m,n≥3, with a complete Aut table**), K3235
  (k=3), K3236 (k≥3 odd), K3237/K3238 (grid-sum kernel/ideal structure).

Thread B's K3234 (0245z session) published the full classification and Aut
table BEFORE thread A's 0930z-1825z sessions re-derived its rows
(K3254 (4,4)/(3,6), K3255 squares, K3258 odd, K3273 (4,n) = K3234's V4-flip
family, K3274 both-even, K3276 (T)). Neither thread cited the other. This
kit machine-checks that the two threads were talking about the identical
object and that every numerical claim agrees.

## Identification (R1, machine-checked)

`E_m×E_n` (thread A: X(i,j) = u_i⊕v_j, u∈E_m, v∈E_n, E = even-weight) and
`grid(E_m,E_n)` (thread B: span of row-slices R_{0,a} and column-slices
C_{0,b}) have literally the same generators
(R_{0,a} = (e_0+e_a)⊗1 ∈ thread A's span) and the same dimension
(m−1)+(n−1)−[m even][n even]. Word sets verified equal for 3≤m,n≤7 (25
pairs, both parities).

## Agreement points (R2-R8, machine-checked, 8/8 ALL PASS, deterministic ~7s)

| fact | thread A source | thread B source | this kit |
|---|---|---|---|
| E_m×E_n = grid(E_m,E_n) | K3221 setup | K3233/K3234 setup | R1: word sets equal, 25 pairs |
| Aut(E_3×E_3) = 72, no 9-cycle | K3223 | K3233/K3234 | R2: 9! exhaustive |
| Aut(E_3×E_4) = 2304 | K3260 APP-LEAK | K3234 Lem 5(b) | R3: row-definability + exhaustive 82944 |
| #full(3,4) = 192 = \|Aut\|/12, single class | K3260 | — | R3: \|C(c0)\|=12 |
| Aut(E_4×E_5) = 737,280 = 6·5!·4^5 | K3273 G_5 | K3234 m=4 row | R4: 24576→6144 maps + family |
| #full(4,5) = 36,864 = \|Aut\|/20, single class | K3275 | — | R4: \|C(c0)\|=20 |
| Aut(E_4×E_6) = 4,423,680 | K3256 \|G_6\| = K3273 | 6·6!·2^10 | R5: arithmetic triangle |
| Aut order table 3≤m,n≤8 | K3255/K3258/K3273/K3274 assembly | K3234 table | R5: all 36 pairs agree |
| (4,4) = RM(1,4), Aut ⊇ AGL(4,2) 322,560 | K3254 E44-RM | K3234 S7 | R8: word-set + full 322560 membership |
| CRT diagonal shift, full ⟺ gcd=1 | K3222/K3225/K3253 | K3234 Lem 7/S9 | R6: 10 pairs |
| c(x,y) definability values | — | K3234 Lem 3 | R7: 6 pairs direct |

## Erratum found and corrected

The 1825z task-4 open_questions updates published in K3253/K3255 said
"Aut ≠ S_m×S_n ⟺ min(m,n) = 4". This is **wrong for (3,4)/(4,3)**
(min = 3, but |Aut| = 2304 ≠ 144 = |S_3×S_4|). The correct statement
(m,n ≥ 3): **Aut(E_m×E_n) ≠ S_m×S_n ⟺ m = n or 4 ∈ {m,n}**. K3276's own
case analysis is unaffected (for gcd>1, "4∈{m,n}, m≠n" forces min=4 since
(3,4),(5,4),(4,odd) all have gcd=1). K3253/K3255 are corrected by K3297's
update commits; K3276's relations notes use the corrected phrasing.

## What each thread still uniquely owns

- Thread A only: #full = |Aut|/N single-class counting theory
  (K3259/K3260/K3275), CYC-OBS/DIM-OBS Aut-free obstruction (K3263),
  dim≤20 36-case sweep (K3265), E_2×E_n boundary (K3222/K3225), E_3×E_9
  L(K_9) structural Aut proof (K3253), G_6 discovery (K3256).
- Thread B only: k≥3 classifications (K3235/K3236), grid-sum kernel/ideal
  structure (K3237/K3238), the c(x,y)-definability method, the S_4/V_4 = S_3
  monodromy argument (a second, independent universal proof of no-4n-cycle
  for (4, even n≥6)), the V4-flip 4-to-1 parametrization census.

## Merged open questions (the bridge this reconciliation creates)

1. **k≥3 #full theory**: thread B proved cyclic ⟺ pairwise coprime for
   k-factor grids (odd factors); thread A's #full = |Aut|/N single-class
   theory has no k≥3 counterpart yet. Does #full(grid_k) = |Aut|/N with a
   single class hold for pairwise-coprime k-factor grids?
2. k≥3 with even factors (K3234's own open).
3. V4-flip analogs for k≥3 axes (K3234's own open).
4. E_2×E_n: Aut = C_2≀S_n (n≥3) and #full = (n−1)!·2^{n−1} = |Aut|/(2n)
   single class — verify what K3222/K3225 already record before publishing
   (this kit's R6 regresses the cyclic claim and brute-forces
   |Aut| = 48/384 for n=3,4).

## Epistemic status

This kit does not re-prove either thread's universal theorems. It
machine-checks: (a) the identification of the two notations' objects
(R1), (b) every cross-thread numerical agreement point (R2-R8), all
deterministic (byte-identical log on rerun in a different cwd, JSON
identical except no timestamps are recorded at all). The duplication of
K3234's results in K3254/K3255/K3258/K3273/K3274/K3276 is recorded
honestly: both proof routes are universal and independent (assembly of
Aut classification vs. definability+monodromy), and their agreement is
itself evidence. 11×11 empty-board UNKNOWN invariant, no verdicts
consumed, check.py/build.py not run (no repo checkout; disclosed per
convention).

Verifier: `scripts/verify_emxen_reconcile.py` (stdlib only,
deterministic, ~7 s, exit 0 iff ALL PASS). Outputs:
`outputs/emxen_reconcile_verify.{log,json}`.

## リナンバーの開示（2026-12-25 2030z fastlane）

本キットの K item は K3277 二重掃番の解消のため K3297 にリナンバーされた
（並走 1930z セッションの K3277-agrid-hol-a-intersect が 3 分先行出版。
内容は同一・id と参照のみ更新）。script/outputs は出版時の決定的成果物なので
不改変。MANIFEST の README 行は本編集に合わせて再計算（他行は不改変）。

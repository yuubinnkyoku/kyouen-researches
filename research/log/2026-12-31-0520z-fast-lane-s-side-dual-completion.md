# 2026-12-31 0520z fast lane — S-side dual view completion

Declaration: commit 28e65d83,
research/log/2026-12-31-0520z-fast-lane-s-side-dual-declaration.md
(scopes a-d). This entry records completion.

## What was done

Scope (a) Theorem A two-system gate — DONE.
  census_v3.js (from-spec rewrite after environment reset) reproduces
  all K8269 checkpoints exactly (1e6/1e7/3e7/9e7) and the Theorem A
  identity H = 2T+P holds per-s (identFails = 0, th3Viol = 0,
  pellMiss = 0, pellExtra = 0). Per-s cross-check vs factor_mult.js
  at 1e5: 99,998 spans, 0 mismatches. Output:
  census_1e6_twosystem.txt.

Scope (b) Euler product G — DONE.
  G = 0.396757510512, z-independent to 1e-12 at z=1e6/1e7/1e8.
  A_chi8 = -0.562500856, A_chi-4 = -0.334981325. REFUTED:
  2*mu*rho_inf = 0.495946888140 != G (gap 0.0991893776, 20.0%),
  heuristic large-d attribution recorded as heuristic. p=2 pitfall
  documented (spurious z-independent G = 0.2976 if p=2 included in
  even-k products; only direct A_chi partial-sum checks catch it).
  Output: euler_G_z1e8.txt.

Scope (c) census 3e8/1e9 — DONE (see below for values).
Scope (d) E(S) measurement — DONE at 7 points (model_E_points.txt).

## Census values (census_v3.js, exact)

  1e6: T=247880 N=130262 Hsum=495767 P=7   (checkpoint, matches K8269)
  1e7: T=2479507 N=1199055 Hsum=4959022 P=8 (checkpoint)
  3e7: T=7439578 N=3474968 Hsum=14879165 P=9 (checkpoint)
  9e7: T=22317248 N=10090622 Hsum=44634506 P=10 (checkpoint)
  1e8: T=24797494 N=11178326 Hsum=49594998 P=10 maxMult=64
       (NEW checkpoint, first computed this session; no new mult
       class in (9e7, 1e8], maxMult still 64 with 4 spans)
  3e8: T=74391781 N=32528424 Hsum=148783572 P=10 maxMult=64
       (NEW; complete enumeration independently CONFIRMS the K8269
       certified mult=14 first occurrence @ s=146335776, plus a second
       mult=14 span; 64 with 49 spans; no class beyond 14 at 3e8)
  1e9: T=247971469 N=105084290 Hsum=495942949 P=11 maxMult=128
       (NEW LADDER TOP; SIX NEW mult classes certified by complete
       enumeration: 27@355174883, 30@817162480, 54@916452765,
       72@377204775, 96@340313347, 128@771252495 — maxMult jumps
       64 -> 128. Certified absences below 1e9: 11, 17, 22.)

## Environment reset incident (honest record)

The sandbox environment reset twice during this session. The second
reset (~06:10Z) destroyed the working directory including the
in-flight 1e9 census (dead at utime 778s) and all engine sources
except euler_G.js. All engines were rebuilt from mathematical specs
and re-verified (calibration + checkpoint reproduction) before any
published number was recomputed. Three latent bugs were found by the
rebuild verification chain:

  1. powmod precision wall (mode i): naive (r*b) % m corrupts the
     Tonelli-Shanks Euler criterion for root-table primes
     p > sqrt(2^53) = 94906265.6 (B = Smax+4; bites at
     Smax >= ~9.5e7). First 3e8 attempt died at p = 94906297 with
     spurious "root fail". Fixed with 15-bit split mulmod,
     cross-checked vs BigInt (200 random cases, 0 mismatches).
  2. Tonelli order-finding wall (mode ii): after fixing powmod only,
     the same naive multiply inside the order-finding loop
     (tt = (tt*tt) % p) produced a wrong order and an INFINITE LOOP:
     the engine hung silently at the first prime past the wall
     (~490s CPU in buildRootTable with zero output). Diagnosed via
     /proc (fd audit + utime growth + zero write bytes), fixed by
     routing ALL modular products in sqrtModP through mulmod;
     re-verified on 300 wall-region primes vs a BigInt Tonelli
     reference (0 mismatches). Lesson: fix the wall, not the
     symptom; audit every modular multiply.
  3. `mid >>> 20` 32-bit wraparound at s >= 2^26 (limb extraction);
     fixed with Math.floor(mid/1048576). Crashes exactly at s=2^26;
     invisible below.

Lesson: a z-independence check cannot catch a wrong local factor;
a checkpoint ladder (1e6..9e7) cannot catch walls above its top rung.
Verification must include a stress test one scale beyond the target.

## Model values (model_v3.js = K8268 fast_census modelAt formulas)

  M(1e6)=247972.743  M(1e7)=2479735.166  M(3e7)=7439199.290
  M(9e7)=22317607.095  M(1e8)=24797347.255  M(3e8)=74392034.276
  M(1e9)=247973437.764
  E/S: -9.27e-5 (1e6), -2.28e-5 (1e7), +1.26e-5 (3e7), -3.99e-6 (9e7),
  +1.47e-6 (1e8), -8.44e-7 (3e8), -1.97e-6 (1e9) — sign-changing,
  O(1e-5)..1e-6, no monotone drift, no clean decay.

## Publication

  experiment kit: research/experiments/three-row-q4-s-side-dual-20261231/
  knowledge item: K8281-s-side-dual-census-euler-g.md
  (K8281 free at push time: latest item was K8280, commit a6ea473d.)

## Epistemic status

11x11 empty board UNKNOWN; verdicts not consumed; all rows
adoption-pending scratch; WIN/LOSS determination is the chain owner's
exclusive authority. Closed form / F_o / Wiener-Ikehara / J_o cited
from K8268/K8269. Large-d attribution heuristic. check.py/build.py
not run (no repo tooling in sandbox; generated areas untouched).

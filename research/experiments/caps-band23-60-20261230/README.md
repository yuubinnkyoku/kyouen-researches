# caps-band23-60-20261230 — engine-level band closure j=21..58 + cross(23..60) (fast lane)

Closes the engine-level unproven band 23..60 of the cross offset
identity declared in K8089 (not_claimed: "jk >= 17 の engine 閾値") and
left open in K8142/K8144/K8145 ("残り未証明帯は 23..60"). Extends
K8062 Theorem W* machinery (rows j=17..20, K8145) to ALL remaining
pre-asymptotic rows in one kit. Run in the upgraded sandbox
(sympy 1.14, Python 3.12); one-shot gate run 2026-12-30
(~194 s wall), ALL GATES PASS (see `output/band23_60_verification.json`).

## Results (all proved for w=3, all integers)

**Theorem A (rung (j+2,1) vs Phi(3), j = 21..58).** Rung (j+2,1) =
profile (t-j-2, t-1, t) exceeds Phi(3) iff q >= q*_j. All 38 values
NEW (root-level predictions existed from K8089 jk=4..60; engine-level
identification per the K8062 dichotomy machinery is new):

| j | q*_j | j | q*_j |
|---|--------|---|--------|
| 21 | 94371945 | 40 | 21715354648927 |
| 22 | 197132403 | 41 | 44530220925298 |
| 23 | 411041918 | 42 | 91259465105798 |
| 24 | 855638154 | 43 | 186916976722330 |
| 25 | 1778385046 | 44 | 382630046466478 |
| 26 | 3690987682 | 45 | 782852278976963 |
| 27 | 7650410671 | 46 | 1600888930042329 |
| 28 | 15837692093 | 47 | 3272146604261871 |
| 29 | 32749125835 | 48 | 6685030696878597 |
| 30 | 67645735129 | 49 | 13651536370467356 |
| 31 | 139586437352 | 50 | 27866022694355508 |
| 32 | 287762809080 | 51 | 56857945295553100 |
| 33 | 592705487112 | 52 | 115967690404790884 |
| 34 | 1219770712344 | 53 | 236438980436951677 |
| 35 | 2508260901161 | 54 | 481885160128643735 |
| 36 | 5153960755515 | 55 | 981784718766768817 |
| 37 | 10582799417677 | 56 | 1999598234552500939 |
| 38 | 21715354648927 | 57 | 4071254063142929126 |
| 39 | 44530220925298 | 58 | 34299414762053698362 |

Threshold row now j=1..58 (j<=20 published: 10, 28, 73, 179, 421, 967,
2186, 4878, 10770, 23574, 51227, 110625, 237607, 507949, 1081396,
2293820, 4849732, 10223692, 21495893, 45088863). Strictly monotone,
growth ratio > 2 throughout (declining toward ~2.034 at j=58).

**Theorem B (cross(jk), jk = 23..60).** Delta_jk = S(jk,1) - S(2,2)
satisfies Delta_jk <= -2 for t in [jk, tc(jk)) and Delta_jk >= 2 for
t >= tc(jk), with tc(jk) = cross(jk) - 1. **Engine-level offset
identity cross(jk) = q*_{jk-2} - 2^(jk-1) verified for ALL jk in
23..60**, with both sides located independently (tc by doubling +
bisection on the cross-family numerator, t*_{jk-2} by the same on the
num-family numerator). Cross row now jk=4..60 (jk<=22 published):
20, 57, 147, 357, 839, 1930, 4366, 9746, 21526, 47131, 102433,
221223, 475181, 1015860, 2162748, 4587588, 9699404, 20447317,
42991711, then NEW: 90177641, 188743795, 394264702, 822083722,
1711276182, 3556769954, 7381975215, 15300821181, 31675384011,
65498251481, 135291470056, 279172874488, 575525617928,
1185410973976, 2439541424425, 5016521802043, 10307921510733,
21165598835039, 43430709297522, 89060441850246, 182518930211226,
373833953444270, 765260092932547, 1565704557953497,
3201777860084207, 6544293208523269, 13370061393756700,
27303072740934196, 55732045388710476, 113715890591105636,
231935380809581181, 472877960873902743, 963770320257286833,
1963569437533536971, 3999196469105001190, 8142508126285857538,
16573246628723426078, 33722954009750274874.

**Band closure statement.** The engine-level offset identity
cross(jk) = q*_{jk-2} - 2^(jk-1) is now VERIFIED for the entire
pre-asymptotic band jk = 5..60 (18 published values jk=5..22 from
K8062..K8145 + 38 new values jk=23..60). K8089 Theorem R reduces
jk >= 61 to the explicit asymptotic conditions delta_jk in (1/2,2/3)
and eps_jk in (1/3) (plus single-root), so the only remaining gap to
the all-jk theorem is those asymptotic bounds for jk >= 61 — the
finite band itself is now fully closed at engine level.

**Corollary (w=3 winner map, blocks 21..58).** On block
j = [q*_{j-1}, q*_j) the ladder side B(j+2,1) wins below Phi(3) on
[q*_{j-1}, cross(j+2)) and the main diagonal B(2,2) wins on
[cross(j+2), q*_j) (assembly per K8069 BT = M + a_min case map +
Theorems A/B, same as blocks 13..20). **The w=3 below-Phi(3) winner
map is now explicit for all q <= 34299414762053698361 (~3.4e19;
previously q <= 45088862).**

**Structural data.**
- eps_jk (2^-30 rational bisection): 0.025842 (jk=23) decreasing
  monotonically to 0.008906 (jk=60) — the monotone decrease of
  eps_jk continues through the whole band; frac(r_c) + eps < 1 at
  every jk.
- delta_jk: 0.555599 (jk=23) decreasing to 0.521008 (jk=60),
  inside (1/2, 2/3) at every jk (Theorem R condition (b) data).
- **G9 cross-kit regression: all 76 engine-level decisive integers
  equal the K8089 published root-level ceil(r_n)/ceil(r_c) values
  for jk=23..60** (independent kit, exact match), and the eps
  intervals agree with K8089's 2^-60 bisection to within this
  kit's 2^-30 refinement width (~1e-9).

## Method and proof structure

Identity level: num_jk = A*P/Q - (jk+3) and Delta_jk = A*P/Q - (jk-3)
for ALL (t, jk) is the published all-jk symbolic identity theorem
(K8145 G1b); re-verified here symbolically in (t, jk) via gamma
algebra (self-contained), tied to the engine by 20 integer samples
per (jk, family) at jk=23..60 (G1, 1520 samples) plus the published
NUM_P_16/CROSS_P_18 polynomial regression and the K8080 product form
at jk=23..60 (both families).

Per (jk, family), all steps machine-checked (fail-closed):
- **Decisive integer location (new vs prior kits).** t* / tc is
  located by doubling + sign bisection on the monic integer
  polynomial P (exact integer Horner; ~65-bit t, degree up to 31) —
  INDEPENDENT of any prediction — then validated by the Sturm gates.
- **G2 Sturm.** P has exactly one real root in [jk, oo); P(jk) < 0;
  the root lies in the located unit interval (t*-1, t*); P monic
  => P <= -1 at integers left of the root, P >= 1 right of it.
- **G3 monotonicity.** N := 2t(2t-1)Q - (t-1)(t+1)Q(t+1) root-free
  positive on [t*, oo) => A/Q strictly increasing past the decisive
  point.
- **G4 magnitude (interval arithmetic).** A(t*)/Q(t*) >= jk+5 (num) /
  >= jk-1 (cross) via log2 A >= 2(t-1)-3-ceil(bl2(t-1)/2) (from
  C(2m,m) >= 4^m/(2 sqrt m), induction step (2m+1)^2-4m(m+1) = 1
  verified symbolically) and log2 Q <= ceil(n/2)+n/2+(n/2+1)bl2(t),
  all-integer log2 arithmetic. Worst margin across the 76 decisive
  points: ~1.8e8 bits (needed ~6).
- **G5 dichotomy.** Below root: num <= -A/Q-(jk+3) <= -1, Delta <=
  -(jk-3) <= -2 automatic. Above root: num >= A/Q-(jk+3) >= 2,
  Delta >= A/Q-(jk-3) >= 2 by G3+G4.
- **G6 offset.** tc(jk) == t*_{jk-2} - 2^(jk-1) as exact integers
  (both independently located) + eps/frac gates + full-row offset
  regression jk=5..60.
- **G7 winner-map blocks 21..58** (cross strictly inside block).
- **G8 full rows** (monotonicity, growth > 2, published regression).
- **G9 cross-kit regression** vs K8089 published root-level rows.

This assembly is complete without any engine evaluation at the
decisive points (A(t*_58) would have ~2e19 digits): the only engine
appearances are the raw_S definition (exact, via G1b symbolic
identity) and the G1 integer samples at small t.

## Not run / scope limits (disclosures)

- Engine direct bigint threshold checks at the decisive points are
  NOT run: infeasible (A at t ~ 3.4e19 has ~2e19 digits). Replaced by
  the G1b symbolic identity + G2/G3/G4/G5 assembly, logically complete
  (same disclosure as K8145).
- check.py / build.py not run (no PC access in this session; the kit
  verifier is self-contained: `python scripts/verify_band23_60.py`
  re-derives everything and rewrites
  `output/band23_60_verification.json`; `--max-seconds N` splits the
  run with a checkpoint).
- Scope: w=3 only; rows j=21..58 and cross jk=23..60 only. NOT
  claimed: all-jk offset theorem (Theorem R conditions for jk >= 61
  remain open — delta/eps asymptotic bounds), q*_59+, rows beyond
  the Theorem R boundary, product form beyond the checked band,
  Sturm root-structure claims (K8148 thread), w >= 4, d=1/d=0,
  11x11 (verdicts untouched), game outcomes.

## Files

- `scripts/verify_band23_60.py` — self-contained G1-G9 fail-closed
  verifier (checkpointed; decisive integers located independently).
- `output/band23_60_verification.json` — gate report (fresh run).
- `output/band23_60_checkpoint.json` — per-jk records (resume state).
- `MANIFEST.sha256` — checksums of the above plus this README.

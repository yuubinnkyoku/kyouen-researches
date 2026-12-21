Session start: main at 34e10bc6 (the n11 pin-horizon batch-6
verifier commit; the 1650z reaudit self-FINDING commits and the
parabola n=44-50 partial records interleaved).  Scope: s0 fast
lane, THIRD-PARTY xcheck of the newest published kit (no branch/PR,
direct main; 11x11 lane untouched; user's computer unreachable,
scheduled task):

1. parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214
   (K2344, B4T4PROOF_OK checks=228, commit af4d3b52,
   2026-12-14T17:07:34Z): the 4-ray template T(b,e) universal proof
   (3 clean rays + the quasi (2,1) + the FIRST off-lattice
   singleton theorem OL1-OL3 of the series).

Claim (before any measurement/verification work): this session will
independently re-verify the b4t4 kit with the 1645z X0-X9 protocol:
X0 transport sha256 vs the kit MANIFEST, and an INDEPENDENT
re-implementation (zero import of the published kit code: own
push/census BFS/replay/norm from the README protocol description;
family algebra re-derived from the README claim text) checking the
replay grid, the three edge layers (E1/E1b/E3), the cap algebra,
immortality/death/window classification, the census biconditional
(R2/R2b), the off-lattice sweep (R2c) and corner theorem, the
b4-log footprint tie-in (R3), the R4 probe, and the published
output fields.  Results published as one xcheck kit + this log +
an Addendum to the s0 cross-walk log.  FINDINGS will be disclosed
in the xcheck kit itself (1455z precedent).

## Outcome (2026-12-14 ~1720Z)

X0-X9 all PASS: XCHECKB4T4_OK checks=3052 failures=0 findings=2,
two runs byte-identical (stdout/stderr/JSON), ~2.2 s.  Kit
published:
`research/experiments/parabola-ddim-moment-curve-s0-b4t4-xcheck-thirdparty-1715z-20261214/`
(verifier `scripts/xcheck_b4t4.py`).

- X0: 9/9 sha256 pins byte-exact (kit 4 files + 0930z scripts x4 +
  b4-log.json).
- X1: R1 replay grid 2,244 points: G' state, per-step incs
  (prefix = K2341's perstep6 + tail [2m-12-4b-2e] x (e+1)), total
  INC', norm telescope, validity -- all OK.
- X2: edges 66/66/55 + 11 stalls: E1 (3-block, last inc 2e+4, total
  ON law), E1b exit (P state, last inc 8m+2e-4, total
  INC'+6m+4b+4e+8; at (2,1): 258), E3a stalls at word index 2b+e+3
  (x==y==3; m0(b,1)-3 == 2b+8 == K2341's m0(b,1)), E3 final state
  with the E3d total -- all OK.
- X3: cap algebra identity + the e=1 slice (b+3)(b+8); FINDING 1
  (see below): the discriminant 12e^2+12e+1 IS a perfect square on
  the Pell slices e in {0,1,5,20,76,285,1065,3976,...}
  (k^2-3u^2=-2, u=2e+1); Q(b,5)=(b+4)(b+23), Q(b,20)=(b+8)(b+79).
- X4: immortal exactly {(2,1)} gap 100 m-free; death law m* =
  floor(Q/D) exact for all 600 R2 pairs; windows exactly
  {(3,1):17,(3,2):5,(4,1):3}, no 1-point window; D3b(vii) f strictly
  decreasing, P-prefix visible exactly {(2,1)}.
- X5: independent census 26,954 == published census_total; R2
  biconditional 20,200 points, 121 visible / exactly
  {(2,1),(3,1),(3,2),(4,1)}, BFS inc == INC'; R2b: P visible 1/66
  (only (2,1)), E1 hole visible 4/66 (the 4 ray-visible pairs,
  on-law), E3 visible 0/55.
- X6: R2c 2,690 completed / 210 stalls / 0 mismatches; 220 corner
  states byte-equal to OL1/OL2; visible 4-block completions exactly
  {(3,2,1)@17,(4,2,1)@19}; 8 other-block visible points (the
  (3,2,1) 5-block states m in [18,25]); OL3 V == 20*corner-OL2total,
  kills V(5,2,1)=-54 / V(4,3,1)=-16, visible corners exactly the
  two singletons, V strictly decreasing in b,e,f.
- X7: b4-log footprint exactly 6 groups, all byte-equal: rays
  groups[124]/[183]/[200] (canon/inc/mlo==m0/mhi==floor(Q/D)/holes/n
  + first-relation vs my census), quasi groups[55] (mlo==13,
  holes==[14], n_ray==96, anomalous_prefix == P(2,1,13) inc 258,
  replay OK), singletons groups[240]/[234] (OL corner state/total,
  in census, replay OK).
- X8: R4 probe replicated exactly: 348 probed / 264 stalls / 84
  non-family.
- X9: every published output field reproduced (2244; 66/66/55/11;
  20200/121/4; 66/1, 66/4, 55/0; 2690/210/220/2/8; 6 groups
  1 immortal + 3 windowed; 348/264/84; checks=228).

FINDINGS (2, both DOC-NOTE, zero machine-check/census impact):

1. D3 prose overclaim: "discriminant 12e^2+12e+1, not a square" is
   false as an integer statement on the Pell slices (e=5: 361=19^2,
   Q(b,5)=(b+4)(b+23); e=20: 5041=71^2, Q(b,20)=(b+8)(b+79);
   infinitely many). The machine check is polynomial-level ("not a
   square in Q[e]", a^2=12) and correct; the prose and the
   "first template non-factored in general yet factored on the
   census-relevant slice" narrative overstate. Positive add: the
   xcheck classifies the factored slices EXACTLY (Pell
   k^2-3u^2=-2, u=2e+1: e = 0,1,5,20,76,285,1065,3976,...). No
   census impact (all e>=5 wedge pairs dead: Gfun<0).
2. README typo: P(2,1,13) block-2 is (5,51), not the (3,51) written
   in the kit README; the verifier's want_state, the published
   b4-log record, and my replay all carry (5,51) inc 258.

Epistemic note: independent finite-oracle verification, not a new
proof; K2344 remains universal by its own proof machine, now
cross-checked end-to-end (the 4th xcheck of the series, after
1455z/1645z and the pin-horizon batches).


## Outcome 2 (1730z): cap-slice Pell audit of the B4T series published

Follow-up to Outcome 1 / Finding 1: classified every published cap
intercept of the eight-family B4T template series by INTEGER-SLICE
factorization type.
Kit: research/experiments/parabola-ddim-moment-curve-s0-cap-slice-pell-audit-1730z-20261214/
Verifier: scripts/cap_pell_audit.py -- PELLAUDIT_OK checks=9744
failures=0; two runs byte-identical (stderr empty); < 0.1 s; zero
import (same independent protocol core as the 1455z/1645z/1715z
xchecks); 8 dependency READMEs hash-pinned in MANIFEST-sha256.

Results (all machine-checked):
- Type A (factored, re-verified): K2340/K2341/K2342-F3/K2343-F1;
  Type A' (semi-factored bracket): K2338.
- Type B (slice-irreducible, NEGATIVE-discriminant certificates):
  K2337 (disc_b = -3e(e+4) < 0, disc_e = -3b^2-6b+1 < 0) and
  K2339 (disc_b = -8f^2-40f+4 < 0, disc_e = -8b^2-16b+1 < 0). A
  negative discriminant forbids rational-root factorization on
  EVERY integer slice: no Pell phenomenon is possible, and the
  published "non-factored" prose of both kits is slice-tight.
- Type C (Pell-slice-factored, unique in the series): K2344. Both
  discriminants reduce to k^2-3u^2 = -2 (u = 2e+1 resp. u = 2b+5);
  the positive solution orbit (1,1)(2+sqrt3)^n gives factored
  slices in BOTH directions:
  - e-slices e = 0,1,5,20,76,285,1065,3976,...:
    Q4(b,5) = (b+4)(b+23), Q4(b,20) = (b+8)(b+79);
  - b-slices b = 3,18,74,283,1063,3974,14838,...:
    Q4(3,e) = (e+2)(e+21), Q4(18,e) = (e+6)(e+77),
    Q4(74,e) = (e+21)(e+286).
  The b-direction is NEW (the 1715z finding covered only e).
- Census relevance is total: all 4 census-visible K2344 pairs sit
  on factored slices ((2,1),(3,1),(4,1) on e=1; (3,1),(3,2) on
  b=3); every other Pell slice is universally dead (Gfun < 0).
  Census impact: none.
- Guard rule for future kits: "non-factored over Q[params]" does
  NOT imply non-factored integer slices; slice-tight certificates
  need negative discriminants (or an explicit Pell-orbit exclusion).

Epistemic note: algebraic audit of published cap claims
(machine-checked finite grids + discriminant identities + Pell
orbit verified on u <= 20001; classical orbit completeness
disclosed, not re-proved). No new universal game-theoretic claim.
K2339 (b4t9-universal-1445z) remains the only B4T family without
a full third-party xcheck (next fast-lane candidate).


## Outcome 3 (1735z): K2339 (b4t9) third-party xcheck published - XCHECKB4T9_OK, FINDINGS none

The Outcome-2 next candidate is done. Full third-party xcheck of
K2339 (b4t9-universal-1445z, B4T9PROOF_OK checks=2603): every
published B4T template family (K2334-K2344) now carries a
third-party verification layer.
Kit: research/experiments/parabola-ddim-moment-curve-s0-b4t9-xcheck-thirdparty-1735z-20261214/
Verifier: scripts/xcheck_b4t9.py -- XCHECKB4T9_OK checks=3814
failures=0 findings=0; two runs byte-identical (stderr empty);
~1.7 s; zero import (the same independent protocol core as the
1455z/1645z/1715z xchecks).

Verified (all published counts reproduce exactly):
- X0 transport 9/9 pins + kit MANIFEST internal consistency.
- X1 R1 replay 1,666 pts: F state, per-step incs incl. the first
  t-dependent loop inc 2m-8b-4t-20 (t = 0..f-1, the 0-indexed
  loop variable of Q(t)->Q(t+1)), total, norm telescope, every
  step inc >= 4.
- X2 edges: m0-1 completes to the 3-block state, last inc 4,
  total ON the closed form; m0-2 STALL exactly at the final
  (2,2) push (x==y==f+4, completed 4b+f+4); E2 hi-lo identity
  m-4b-2f-11, F valid iff m >= m0.
- X3 cap algebra + Type-B irreducibility (both discriminants
  negative on [1,100]; slope non-divisor Q(b,5-4b)=6b^2-34b+90>0;
  the 1730z Pell-audit convention applied).
- X4: immortal == {(1,1)} (constant gap 124), death law
  floor(Q/D) 575/575 windowed pairs with m0<=110, 567 empty
  windows, window classification G: exactly 8 windowed pairs,
  lengths 60/28/16/10/6/3 + 6/3, NO one-point window, G(3,f)
  kill, D<=0 only at the immortal (1,1).
- X5: census 26,954 == published; R2 biconditional 19,000 pts
  (576 pairs, b<=24, f<=47), 226 visible states over exactly the
  9 pairs (1 immortal + 8 windowed).
- X6 R3: exactly 9 T9 canon groups in b4-log (sweep [1,12]^2 --
  0 singletons, 0 extras), all kind ray, mlo==m0 9/9, mhi==
  predicted, inc==closed form, schema==affine F, first-relation
  contiguous; the deg2-loo anomaly member (1,1) covered by the
  same universal formula (a plain ray at mlo=17).
- X7 R4 off-lattice: 234 grammars at m=100 AND m=87: 213
  stalled / 21 completed outside / 0 reached F (robust in m).
- X8 output/lemma-table/stdout comparison: all fields
  reproduce (16 lemma keys, every inc string, L10 corner
  4b+2(f-1)+13 == m0 TIGHT).

FINDINGS: none (contrast: the 1715z B4T4 xcheck carried 2
DOC-NOTEs; the K2339 README's per-step description, window
tables, the 19,000-point R2 extent and the 575/567 death-sweep
split are all exactly right).

Epistemic note: independent finite-oracle verification, not a new
proof; K2339 remains universal by its own proof machine, now
cross-checked end-to-end. 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention).

# Theorem G: the companion ladder G_s behind the zero-constant quadratic chains (s0, 2259z4)

Kit date: 2026-12-13 late session (fast lane, s0 parabola moment
curve), continuation of the 2259z3 Theorem R/T session (K2298).
Main at session start: b79c3513 (this session's K2298 push); the
n11 lane pushed ca42dbbb/85bd39be addenda in between.

## What this kit closes

K2297 residual task 2 (off-ladder m^2/2-class families): the four
longest zero-constant quadratic chains of the K2297 census --
(lin, const) = (3,0) len 14 m 8..34, (5,0) len 11 m 10..30,
(7,0) len 8 m 12..26, (9,0) len 5 m 14..22 -- are four rungs of
ONE family, the companion ladder, and its reachability is proved
universally with the same method as Theorem R (K2298).  The fifth
zero-constant chain (11,0) len 5 m 10..18 turns out to be a
DISTINCT state with the same inc form (an iso-inc companion of
G_5; see below).

1. **The companion ladder G_s (Theorem G, proved, universal)**.
   For s >= 1 and even m >= 2s+6 (h = m/2, tail T = h-s-3 >= 0):

       G_s(m) = [-s-1, -s] u [1, m/2-s-2] u [m/2-s+1, 4m],

   with the explicit chain (the analogue of Theorem R's C_k):

       D_s(m) = (0,0), (0,1) x s, (1,1), (1,2) x s, (1,1),
                (2,2) x (h-s-3)          (h+s steps)

   which is a legal unit-exchange path W(m) -> G_s(m) whose every
   step has inc >= 4 > 0 and whose cumulative increment telescopes
   to exactly m^2/2 + (2s+1)m.  Hence

       r(G_s(m)) = inc(G_s(m)) = m^2/2 + (2s+1)m

   for ALL s >= 1, even m >= 2s+6, and for EVERY cap C:

       G_s(m) in reachable(m, C)  <=>  C >= m^2/2 + (2s+1)m.

   Proof method: the same Poly3 symbolic machinery as Theorem R,
   parametrized by (T, s, u) with T = h-s-3 (the tail length) so
   that every state is affine and every merge/emptiness decision is
   (T, s, u)-uniform on its exact domain; 9 lemma instances
   (G1 base, G2 (0,1)-steps, G3 bridge1, G4 (1,2)-steps, G5 the
   single merge, G6 bridge2 split T>=1/T=0, G7 (2,2)-steps, G8
   final consumption) stitch by induction; telescopes asserted as
   polynomial identities in (T, s) for T >= 1 and T = 0.
2. **Corollary G1 (cap c*m presence region, proved)**.  For
   integer c >= 1: G_s(m) in reachable(m, cm) iff
   1 <= s <= smax(c) := floor((c-4)/3) and 2s+6 <= m <= 2(c-1-2s)
   (m even).  c = 20: s <= 5, intervals [8,34], [10,30], [12,26],
   [14,22], [16,18] -- the presence side of the four census chains
   upgrades from computed to PROVED, and the absence of a (13,0)
   companion (s = 6) is explained: smax(20) = 5.  c = 24: smax = 6,
   and G_6 exists on [18,22] where the L-ladder has no rung.
3. **Corollary G2 (iso-inc relation)**.  inc(G_s) = inc(L_{2s}) -
   2s(s+1): the companion rung sits exactly 2s(s+1) below the
   ladder rung with the same leading and linear coefficients.
   Together with Theorem R, the even-m zero/low-constant quadratic
   spectrum at cap 20m is now fully proved: m^2/2+m (L_0),
   m^2/2+(2s+1)m (G_s, s = 1..5).
4. **Iso-inc discovery (observation, machine-checked)**.  The
   K2297 census chain (11,0) on [10,18] is NOT G_5: it is a
   distinct state ([0,-2],[0,0],[0,2],[1/2,-3],[1/2,0],[4,-1],
   [4,1],[4,1] endpoint forms) with the SAME inc form
   m^2/2+11m.  At m = 16, 18 BOTH states are present at cap 20m
   with the same r-value (asserted via BFS).  G_5 itself exists
   on [16,18] (chain len 2, below the census len>=3 threshold),
   so the value m^2/2+11m has (at least) two distinct achieving
   states at those m -- the first observed iso-inc pair in the
   boundary inventory.
5. **Canon consistency**: s = 1, 2 canonical parent chains equal
   D_s (asserted at 6 m-values); s = 3, 4 agree 6/6 (observation).

## Epistemic status

Theorem G (a),(b) and Corollary G1: PROVED (symbolic polynomial
verification over exact step domains, induction stitching,
telescope identities).  Concrete cross-check: 1148 chains
(s = 1..8, all even m in [2s+6, 300]) replayed with the published
byte-exact q20_extract.sym_apply, endpoint and cumulative-inc
asserted on every chain; spots at m = 100, 500, 1000.  Part C
s >= 3 canon agreement and the iso-inc observation: computed
observations.  K2297's census and K2298's Theorem R/T are
unaffected (the census chain claims were presence observations;
four of the five zero-constant chains are now proved-present as
G_1..G_4).  11x11 empty board: UNKNOWN, untouched; verdicts not
consumed; n11 lane not touched; generated regions not touched;
check.py/build.py not run (no repo checkout, fast-lane convention,
disclosed); user's computer unreachable (scheduled task).

## Files

- scripts/companion_reachability.py -- the verifier (parts S/B/C/
  D/E).  Depends on the published q20 2035z machinery (byte-exact:
  q20_extract, q20_theorem, q20_boundary, q20_smallm) and
  cap_threshold_curve.py (K2296 kit), with q20-patterns.json
  pinned as in the K2296 kit.
- output/companion-reachability.json -- symbolic lemma inventory,
  concrete chain counts and spots, cap-region tables (c = 20, 24,
  smax scan c = 0..40), census bridge data, iso-inc checks.
- output/companion-reachability-run1.log, run2.log -- two runs,
  byte-identical (sha256 in MANIFEST), THEOREM_G_OK.

## Reproduce

python3 companion_reachability.py  (in a directory containing the
q20 2035z scripts, cap_threshold_curve.py, and q20-patterns.json
pinned as in the K2296 kit).  Deterministic; two runs must be
byte-identical and end with THEOREM_G_OK.

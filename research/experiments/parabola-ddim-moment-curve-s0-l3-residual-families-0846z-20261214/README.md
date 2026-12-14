
Session 0846z (2026-12-14), fast lane (s0).  Third family-ization
pass of the 173 leftover states (K2315: the R3 residue after the
K2313 ladders and Theorem PP).  Two results: (A) the L3 pass
itself -- eight two-step-grammar families proved universally plus
the F3 diagonal slice computed, covering 106/173; (B) THEOREM STK,
which unifies the two earlier "staircase" slices ST(a)/ST3(a) into
ONE two-parameter family with a uniform grammar, proved
universally, and adds 15 new leftover states.  Plus the structural
analysis of the remaining 67 (l3_resid.py).

## Theorem L3-8F (PROVED, universal): eight families

For each family: state form, domain, explicit monotone grammar,
inc closed form.  All proved by the published template (lemma
validity + apply-exactness on affine endpoints, inc >= 4, VIS
(K2310) consumption, window = {inc <= 20m}); l3_prove.py, 68
checks.

    F0(m)    {-m} u [2,4m-1] u {4m+1}            m >= 2
             (0,0),(0,1)^(m-1);                   inc 2m^2+8m
             window m <= 6
    F1a(m,u) {-(m-3-u)} u {-u} u [3,4m]          u >= 1, m >= 2u+5
             (0,0),(0,1)^(m-4-u),(1,1),(1,2)^u
             inc m^2+(m-3-u)^2+u^2-5
    F1a0(m)  {-(m-3)} u {0} u [3,4m]             m >= 5
             (0,0),(0,1)^(m-4),(1,1);            inc 2m^2-6m+4
             window m <= 12
    F1b(m,u) [-(u+2),-(u+1)] u [3,4m-1] u {4m+1}
             m = 2u+5 ONLY (diagonal; see erratum 2 below)
             (0,0),(0,1)^(u+1),(1,1),(1,2)^(u+1)
             inc 6u^2+42u+66;                    window u <= 2
    Godd(m,r) [-1,r] u [r+3,4m-1] u {4m+1}       m = 2r+3, r >= 1
             (0,0),(1,1)^r,(1,2);                inc 2r^2+22r+30
             window r <= 10
    Geven(m,r) [-1,r+1] u [r+4,4m-2] u [4m,4m+1] m = 2r+4, r >= 1
             (0,0),(1,1)^r,(1,2),(1,2);          inc 2r^2+38r+68
             window r <= 3
    F2(m,u)  {-(m-7-2u)} u [-u-1,-u] u [4,4m]    u >= 0, m >= 3u+10
             (0,0),(0,1)^(m-8-2u),(1,1),(1,2)^(u+1),
             (2,2),(2,3)^(u+1)
             inc m^2+(m-7-2u)^2+(u+1)^2+u^2-14
    F2p(m,c) [-(c+1),-c] u {0} u [4,4m]          m = 2c+7, c >= 2
             (0,0),(0,1)^c,(1,1),(1,2)^c,(1,1),(1,2)
             inc 6c^2+30c+36;                    window c <= 5

F3(m,c) = {-(m+3c-7)} u [c,c+2] u [5,4m], c <= -1, m >= -4c+10,
grammar (0,0),(0,1)^(m+3c-8),(1,1),(1,2)^(-c),[(2,2),(2,3)^(-c)]x2,
inc m^2+(m+3c-7)^2+c^2+(c+1)^2+(c+2)^2-30: COMPUTED only (concrete
diagonal replay at m = -4c+10, c in {-1,-2,-3}; census
biconditional on [1,110]); NOT proved universal.  7 visible
members, m in 14..19.

### Errata fixed by this pass (both caught by machine checks)

1. ST3 mis-fit (previous session's computed slice): the k=3 column
   of the staircase family was fitted with j = (m-8a-6)/2, an
   artifact of the a=1 ladder.  The correct form is
   j = (m-4a-10)/2 (a=1: (m-14)/2, a=2: (m-18)/2).  Fixed in
   l3_prove.py (st3_form/g_ST3/point grid m = 4a+12+2t); all 68
   checks pass with the corrected form.
2. F1b off-diagonal states are UNREACHABLE: g_F1b generated
   states for m > 2u+5, but the census biconditional fails there
   (vis=True, in_c=False at m=6,7,8) -- merge condition; F1b is
   DIAGONAL ONLY (m = 2u+5).  g_F1b restricted; biconditional
   failures 0.

## THEOREM STK (PROVED, universal)

The two earlier staircase slices are columns of ONE family:

    STK(a,k)(m) = [-(a+1), k-a-1] u [k, k+j] u [k+j+3, 4m],
    j = (m - (k+1)a - 2k - 4)/2,  a >= 1, k >= 2, j >= 1,
    m = 2j + (k+1)a + 2k + 4 (diagonal),  m >= (k+1)a + 2k + 6.

Grammar (uniform; every step legal, every intermediate a valid
state, every step inc = 2(y-x)+2 >= 4):

    seed    (0,0), (0,1)^a            W(m) -> B_1
    cycle   [(1,1), (1,2)^a]^k        B_c -> B_{c+1}   (c = 1..k)
    final   (1,1), (2,2)^j            B_{k+1} -> STK(a,k)(m)

State forms (symbolic; the last (2,2) collapses F(j-1)'s 2-point
middle block [k+1+j, k+j+2] exactly on the diagonal):

    B_c    = [-(a+1), c-a-2] | [c, m-1-(a+1)c] | [m+1-(a+1)c, 4m]
    I(c,b) = [-(a+1), c-a-2] | {c-1-b} | [c+1, m-2-(a+1)c-b]
             | [m-(a+1)c-b, 4m]                (b = 0..a-1)
    F(t)   = [-(a+1), k-a-1] | [k, k+t]
             | [k+2+t, m-2-(a+1)(k+1)-t]
             | [m-(a+1)(k+1)-t, 4m]             (t = 0..j-1)

    inc(STK) = m^2 + G3(k-a-1) - G3(-a-2) + G3(k+j) - G3(k-1)
               - G3(k+j+2)          (exact 4-variable polynomial
    identity, G3 = Faulhaber; on the diagonal a pure polynomial in
    (a,k,j)).  Every step inc >= 4, so Theorem VIS (K2310) applies.

Proof: l3_stk.py mirrors the published sym_apply on multivariate
polynomial endpoints (the pair_push_family.py machinery: MP/Dom/
Oracle/corner substitution, ProofFail abort).  Eight step lemmas
(S0/Smid/C11/C12mid/C12end/F1/F2mid/F2last) + seam + global
implications G1-G5 (counter shifts c := k-c', b := a-2-b',
t := j-2-t' mapping to the nonnegative orthant).  21 checks, two
runs byte-identical.  T5 census biconditional: 4,197 (a,k,m)
points on [1,110], 0 failures.  T4 concrete replay: 86 points
(grid + all 41 census members), 0 bad.  ST(a) = STK(a,2) and
ST3(a) = STK(a,3) exactly (state and inc forms).

Coverage: STK covers 41/173 leftover states -- the 26 formerly
ST/ST3 plus 15 NEW: (k=3,a=2) x3, (k=4,a=1) x6, (k=5,a=1) x4,
(k=6,a=1) x2.

## L3 coverage (COMPUTED on [1,110], cap 20m)

coverage: 106/173 = F0:5, F1a:21, F1a0:0, F1b:3, F2:12, F2p:4,
F3:7, Geven:3, Godd:10, STK:41 (l3_cover.py; 10,353 family points
generated, census biconditional failures 0; the 8 family members
outside the leftover are all classified L_k ladder states, no
contradiction).

## Residue structure (COMPUTED; l3_resid.py)

The 67 uncovered leftover states:

- R1: 16 sporadic with m <= 4; 51 with m >= 5, ALL with m in
  [6,26]; ZERO uncovered leftover states in [27,110].
- R2: NOT family intermediates: replaying every proved grammar
  (F0..F3, Godd, Geven, F2p, STK) over the full parameter domains
  at every m in [1,110] gives 10,568 replays, 240,778 distinct
  intermediates, 0 step errors -- and 0 of the 67 uncovered states
  among them.  The "uncovered = intermediate" explanation is
  falsified; they are off-path states.
- R3: inc/cap ratios of the 51: min 0.455, max 1.000; 44/51
  >= 0.70; 3 states exactly at cap (m = 20, 21, 24).  Cap-edge
  profile.
- R4: 45/51 are Type A (b3 = [*, 4m]); 6 are Type B (b3 ends at
  4m+1 or 4m+2).
- R6 (the structural finding): the multi-instance Type A fits all
  collapse into ONE 3-parameter schema

      DX(w,A,t): b1 = (A, A+w-1), b2 = (w-2, t), b3 = (t+4, 4m),
                 m = 3t - w*A + 9 - 2w      (E = 4 automatic)

  plus the 1-parameter sliding family

      Ds(t): b1 = (-2, t-2), b2 = (t, t), b3 = (t+3, 4m),
             m = 3t + 5.

  Census biconditional over the FULL grid (w in 1..8, A in
  -12..-1, t in -10..44; m in [1,110]): DX 1,881 valid members,
  50 visible, 0 failures; Ds 34 valid, 6 visible, 0 failures.
  Every visible DX/Ds member is in the census (BFS reachability
  witness) and vice versa.  Classification of the 56 visible
  members: 22 already covered by the proved families, 34 are
  residue states.  DX+Ds explain 34/51 of the residue; remaining
  17 (11 Type A singles + 6 Type B) unclassified.

  STATUS: computed observation.  Universal reachability of DX/Ds
  (grammar + symbolic proof) is the posed next task; the census
  biconditional passing at 0 failures over the whole grid is the
  evidence that DX/Ds are real constructions, not coincidences.

## Machine checks

- l3_prove.py: 68 checks (T1-T5: lemma validity/apply-exactness/
  inc >= 4 per family, Faulhaber inc identities, closed-form
  windows, concrete replays for all 11 grammars incl. the
  corrected ST3 column).  Two runs byte-identical.
- l3_stk.py: 21 checks (T1-T6; see THEOREM STK above).  Two runs
  byte-identical; writes stk-log.json.
- l3_cover.py: coverage + per-family census biconditional
  (10,353 points, 0 failures) + uncovered list with canon paths.
- l3_trace.py: canon-path traces of the 51 (m >= 5) uncovered
  states, RLE clustering; writes uncovered-traces.json.
- l3_resid.py: R1-R6 residue structure (above).
- l3_grammars.py: diagnostic only (canon-path RLE signatures of
  family members; BFS-artifact paths, FIT-FAIL rows expected).

Reproduce: python3 scripts/l3_prove.py (68 checks passed);
python3 scripts/l3_stk.py (STK_OK checks=21); python3
scripts/l3_cover.py; python3 scripts/l3_trace.py; python3
scripts/l3_resid.py.  All deterministic; stk-run1.log ==
stk-run2.log and l3-prove-run1.log == l3-prove-run2.log
byte-identical.

Pins: q20_extract.py (de8329e2...), pair_push_family.py
(f2cee9c7...), anchor_ladders.py (1ade95ab...),
family_visibility.py (7dd6ffac...) -- byte-exact against the
published K2306/K2310/K2313/K2315 kit MANIFESTs.

## Epistemic status

Theorem L3-8F (8 families: forms, grammars, reachability, inc
forms, windows) and THEOREM STK (unified form, grammar,
intermediate forms, inc identity, monotonicity, VIS consumption):
PROVED universal (symbolic, exact arithmetic).  F3: COMPUTED
(diagonal replay + census biconditional), no universal claim.
Coverage 106/173 and the residue structure R1-R6: COMPUTED on
[1,110] (cap 20m); DX/Ds are computed observations with a posed
universal-proof next task.  The 11x11 empty board: UNKNOWN,
untouched.  Verdicts: not consumed.  check.py/build.py not run
(no repo checkout, fast-lane convention, disclosed); user's
computer unreachable (scheduled task).

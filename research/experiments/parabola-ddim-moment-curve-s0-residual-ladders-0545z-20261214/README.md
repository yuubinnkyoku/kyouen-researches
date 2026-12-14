# THEOREM: six two-parameter residual ladder families -- four beyond
the anchor-push web -- and the complete two-step stratum, which
independently reproduces the K2313 shell line by line (s0, 0545z)

Second family-ization pass of the K2310 four-block residual dump
(12,978 census states on [1,110]), after K2312's one-step line X(m)
and K2313's anchor-push web.  Six two-parameter infinite families
of census-reachable states, each with an EXPLICIT monotone grammar
(fixed entry steps, a repeated unit exchange, optional fixed exit
step), proved UNIVERSALLY by mirroring the published sym_apply on
affine endpoints (exact Fractions; LP sign oracle over the domain
box; any indefinite comparison aborts):

    X_K  (K>=1, m>=2):   {-K} u [1,m-1] u [m+1,4m-1] u {4m+K}
        grammar (0,1),(0,3)^(K-1);        inc = 8Km+2K^2.
    A_k  (k>=0, m>=k+3): {-(k+2)} u [1,m-k-2] u [m-k,4m-1] u {4m+1}
        grammar (0,0),(0,1)^k,(0,2);      inc = (2k+10)m+2k+4.
    B_k  (k>=0, m>=2k+4): [-1,k] u [k+2,m-k-2] u [m-k,4m-1] u {4m+1}
        grammar (0,0),(1,1)^k,(1,2);      inc = (2k+10)m-2k^2-4k.
    C_k  (k>=0, m>=2, 3m>=2k+2):
        {-1} u [1,m+k-1] u [m+k+1,4m-k-1] u [4m-k+1,4m+1]
        grammar (0,1),(2,2)^k;            inc = (6k+8)m-2k^2+2.
    D_k  (k>=1, m>=k+5): {-(k+1)} u {0} u [2,m-k-3] u [m-k-1,4m]
        grammar (0,0),(0,1)^k,(1,1);      inc = (2k+4)(m-1).
    E_j  (j>=2, m>=2, 3m>=2j+2):
        [0,m+j] u [m+j+2,4m-j] u [4m-j+2,4m] u {4m+2}
        grammar (1,1)^j,(1,2);            inc = (6j+6)m-2j^2+2.

Every family grammar is MONOTONE (each step inc >= 4 on its box),
so by the published VIS argument (K2310: definitional minimax r,
last prefix, monotone grammar) r = inc on every family state for
ALL m and ALL caps: a member is visible at cap c*m  <=>  inc <=
c*m.  At cap 20m the visible rungs are: X_K K<=2; A_k k<=4;
B_k k<=10; C_k k<=2; D_k k<=8; E_j j=2 (whole line) and j=3.

WINDOWED rungs (finite visibility windows, the first windowed
families in the four-block dump -- cf. the windowed V lines of the
0610z R3 survey): B_k for k=6..10 has inc slope 2k+10 > 20, so the
visible set is the bounded interval m <= (k^2+2k)/(k-5)
(k=6: [16,48], k=7: [18,31], k=8: [20,26], k=9: [22,24],
k=10: {24}); E_3 is visible only at m in [3,4].

## Correspondence with K2313 (recorded cross-validation, not a new
claim)

The first two families are slices of the K2313 anchor-push web
S(a,b), and two further rungs coincide with K2313 3-block-side
ladder rungs:

    X_K  = S(K-1,K-1)  (the both-anchor diagonal; K2313 notes this)
    A_k  = S(k+1,0)    (the L-ladder row: A_0..A_4 = L_1..L_5)
    B_0  = TR_0 ;  C_1 = BL_0 ;  C_0 = X_1 = X(m) (K2312).

The inc closed forms agree EXACTLY with the K2313 web formula
inc = (2a+6b+8)m+2ab+2a+2b+2 on the slices (e.g. a=b=K-1 gives
8Km+2K^2; a=k+1,b=0 gives (2k+10)m+2k+4).  This kit's proof
machinery (canon-path grammars, affine forms, LP oracle) is
independent of K2313's push-lemma chaining, so the agreement is a
genuine cross-validation of both.

NEW beyond the K2313 systems (web + TL/TR/BJ/BJp/BL): B_k (k>=1),
C_k (k>=2), D_k (all k>=1), E_j (all j>=2).  Structurally, each
breaks a web invariant: B_k has an INTERVAL first block [-1,k];
C_k an INTERVAL last block [4m-k+1,4m+1]; D_k a singleton {0}
second block; E_j a LONG first block [0,m+j].  None of these
states is an S(a,b) point or a rung of the five K2313 3-block-side
ladders.

## Theorem L2: the complete two-step stratum (and independent
reproduction of the K2313 shell)

Every state reachable from W(m) by an admitted sequence of at most
two unit exchanges is, on its validity domain, one of a
mechanically enumerated finite table of affine forms: 38 grammars
total, 12 always-skipped (the (1,0) identity x = m+1 = y+2, plus 11
permanent collisions), 26 with symbolic forms valid from their m0.
Concrete replay on [2,110] gives 1,740 distinct in-census states,
all verified against the published BFS census (inc matching
exactly); 976 four-block ones lie in the published residual dump
(the rest match published family templates or are W-adjacent
structured states; recorded, not re-proved).

T7 (new in this kit): the distinct <=2-step replay states equal,
SET-FOR-SET on every m in [5,110], the 16 published K2313 shell
lines (W; S(0,0), S(1,0), S(0,1), S(1,1); TR_0, TR_1; BL_0, BL_1;
Y; TL_0; BJ_0, BJ_1, BJp_1; the T_t members T_0 and Tt).  At m in
[2,4] every valid shell line is reached and the 7 replay extras are
below-m0 merge degenerates of the shell grammars (recorded with
their grammars in the output JSON).  This is an independent,
form-by-form reproduction of the K2313 H1 classification: no stray
lines on either side.

## Machine checks (20,620 checks, two runs byte-identical, ~40 s)

  T1  per family: entry / loop / exit lemmas -- the published
      sym_apply mirrored verbatim on affine endpoints; LP sign
      oracle over the box m>=M0, k>=kmin (plus the family's own
      domain slacks); indefinite => abort.  Universal: no m or cap
      is sampled in the reachability proof.
  T2  per family: per-step inc forms; Faulhaber telescope in (m,k)
      == norm difference == the closed form (bivariate exact
      polynomial identities).
  T3  per family: closed-form cap-20m visibility region; on the
      window [2,110] the predicted members are ALL in the published
      BFS census with inc matching exactly, the biconditional
      holds, and the per-k member m-set equals the BFS canon-group
      m-set of the family grammar (canon agreement 218/218, 530/530,
      670/670, 327/327, 812/812, 111/111 -- 100%).
  T4  per family: every window member is in the published K2310
      four-block residual dump (2,559 of the 12,978 dump states;
      19.7%).
  T5  L2: complete enumeration (symbolic per sequence from m0 plus
      concrete replay on [2,110]); census biconditional; dump
      membership; symbolic forms reproduce the replays (2,817
      checks).
  T6  coverage: the six families contribute 2,559 distinct dump
      states; 1,595 of them are NEW beyond the K2313 4-block ladder
      coverage (964 overlap: the S-diagonal, the L-row, TR_0, BL_0);
      union 3,097/12,978 = 23.9%.  Leftover survey: 10,419 dump
      states not yet family-ized, in 255 canon groups; the top
      groups are 3-step grammar paths -- ([0,1],[0,2]) n=109,
      ([0,1],[1,2]) n=109, ([0,1],[2,3]) n=109, ([0,1],[1,3])
      n=108, ([0,0],[0,2],[0,2]) n=107, ([0,0],[1,2],[1,3]) n=106,
      ([0,0],[0,1],[1,2],[1,3]) n=106, ([0,0],[1,2],[1,2]) n=106 --
      the direct input for the next family-ization pass (L3).
  T7  L2 vs the K2313 shell, as described above.

Coverage remark: the K2313 4-block ladder points recomputed from
the published closed forms on [2,110] give 1,502 in-dump points
(K2313's P7 reports 1,500; the 2-point difference is at domain
edges and was not resolved here -- it affects no claim of either
kit; the union number uses the recomputed set).

## Reproduction

    python3 scripts/residual_ladders.py

(prints LADDERS_OK checks=20620; writes
output/residual-ladders-log.json; run twice, byte-identical output
verified -- run1.log/run2.log in output/).  Requires q20_extract.py
(published pin, sha256 de8329e2..., byte-exact from the K2306 kit
MANIFEST).  T4/T6 additionally read the sibling K2310 kit's
output/family-visibility-log.json if present (without it the run
passes and skips the dump cross-checks, per the K2312 Q5
convention).  No repo checkout needed (fast-lane convention).

## Epistemic status summary

- Family reachability (every domain point, explicit grammar):
  PROVED (T1 entry/loop/exit lemmas chained; universal on the
  stated domains).
- inc closed forms: PROVED (T2 exact polynomial identities).
- Monotonicity, hence r = inc and the closed-form visible regions
  for all six families: PROVED (T2 per-step inc >= 4 + Theorem VIS,
  K2310).
- L2 stratum completeness: a finite complete enumeration by
  construction (all <=2-step grammars; 12 permanent skips proved
  at the lemma level); the symbolic forms are proved from m0 and
  replayed on [2,110] (T5).
- T7 shell reproduction: COMPUTED set-for-set on [5,110], with the
  7 small-m merge degenerates recorded; it confirms K2313's H1 but
  is a finite window check, not a new universal claim.
- T3/T4/T6 census, dump, and coverage numbers: COMPUTED (finite,
  on the stated window; the census itself is the published K2310
  BFS census).
- The B_k k=6..10 and E_3 visibility windows are PROVED closed
  forms (inc <= 20m solved exactly), verified against the census
  on the window (T3).
- 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
- check.py/build.py: not run (no repo checkout; fast-lane
  convention, disclosed); user's computer unreachable (scheduled
  task).

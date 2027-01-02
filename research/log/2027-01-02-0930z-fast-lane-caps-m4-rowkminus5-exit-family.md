# 2027-01-02 0930z fast lane: caps m4 row k-5 exit law + top-threshold family law (K8518 proved, K8519 computed) - t5 closed form, B0inc5 chain, exit==N5* 50/50, count-7 dips {31,35,44,51,59}, five-row staircase, family law j=1..8 + staircase-gap family

Deliverable of this fast-lane execution (after K8515 e327ee78 /
922c3326 and K8516 84c688f8 on the same lane; K8517 was taken by
the misere swap lane 789a19c5).  With the K8507/K8508 stage-1+2
chain for rows k-1..k-4 in place, this closes the row k-5 stage-2
kit and, riding the same engine bridge, the top-threshold family
law for rows k-j (j = 1..8).

## Headline results

1. **F1 t5 closed form (machine-derived)**:
   t_{k-5,5} = 7(k-5)(k-1)^{k-1} / (k^{k-4} A5(k)),
   A5 = 7k^4+2k^3+2k^2+2k+2, base-free, verified k = 9..60 at
   three bases per k against the blob-pinned T35-EXACT engine
   (exact rational fit of u5 = 7k(k-5)/A5 on 52 points; the
   Lemma-E hand derivation stays open).  A5 = D_5 of the family
   law (F8).
2. **F2 B0inc5 chain table**: t_0 < ... < t_5 from B0inc5(k)
   upward, k = 12..60 (verified to B = 200).  Table: 161 (k=12),
   79, 56, 42, 29, 22, 20 (k=18 minimum), then exactly k+2 on
   the table through k=60 (62).  k = 9..11 have NO chain base
   among the recorded bases: t_5 < t_4 throughout (one row
   deeper than the K8507 D3' window).
3. **F3 dominance shift law**: t_j > t_{j-1} from k = 12 (j=5),
   14 (j=6), 17 (j=7) on the k = 9..60 frame, two-base sign
   consistency at every k.  With K8505/K8507 the table reads
   6, 9, 12, 14, 17 - the j=6 step is +2, not +3.
4. **F4 no-tie D4'' (hand proof, new and simpler than the
   originally sketched route)**: k^{N+k-5} A5(k) =
   7(k-5)(k-1)^{N+k-1} has NO integer solutions for k >= 9,
   N >= 1.  Proof: gcd(k, k-1) = 1 forces k^{N+k-5} | 7(k-5),
   but k^{N+k-5} >= k^2 > 7(k-5) since k^2-7k+35 > 0 -
   contradiction.  (The earlier plan of "two size bounds +
   2^a 3^b endgame" is superseded by this three-line argument;
   machine echo: zero ties on k=9..60 x N=1..300.)
5. **F5 exit law (hand proof under the chain)**: row k-5 fails
   exactly on N < N5*(k) = min{N: k^{N+k-5} A5(k) > 7(k-5)
   (k-1)^{N+k-1}} (base-free; support + chain + monotone ratio
   + D4'').  Canonical bases: exit == N5* for ALL k = 11..60
   (50/50; k=16..60 theorem instances, k=11..15 model facts;
   at k=11 the row max is t_0 and r(N5*) jumps the whole band).
   k = 9, 10: exit = N5*+1 (band-crossing structure
   machine-checked).
6. **F6 count-7 census**: count exactly 7 on the failing range
   for all k = 12..60 EXCEPT single last-step dips at N5*-1:
   k=31 (69, count 4), 35 (83, 3), 44 (116, 4), 51 (143, 3),
   59 (175, 4); count 4 ⟺ r in (t_1,t_2), count 3 ⟺ r in
   (t_2,t_3).  Failure set differs from row k-4's {24,28}.
7. **F7 segments + five-row staircase**: on [N5*, N4*) the
   failing set is {k-1:3, k-2:4, k-3:5, k-4:6} for k = 12..60
   except the row k-4 dip points N = N4*-1 at k = 24, 28
   (published K8508 dips) and k = 52, 58 (NEW isomorphic
   instances, r(N4*-1) in (t_2,t_3) of row k-4).  Staircase
   N5* <= N4* <= N3 <= N2 <= NEXP at every k.  The new step
   t_5 < t_4 is hand-proved for ALL k >= 1:
   Delta_5 = 20k^4+10k^3+10k^2+17k-24 >= Delta_5(1) = 33 > 0.
8. **F8 top-threshold family law (K8519)**:
   t_{k-j,j} = c_j(k-j)(k-1)^{k-1}/(k^{k-j+1} D_j),
   D_j = c_j k^{j-1} + e_j(k^{j-2}+...+1), c_j = j+2 (odd j>=3)
   / (j+2)/2 (even), e_j = 2 (odd) / 1 (even); j=1 anchor
   c=1, e=0 gives mu_k.  j=2..5 reproduce the published forms
   (K8501/K8505/K8507/K8518-F1) exactly; j=6,7,8 were
   OUT-OF-SAMPLE predictions, verified on the full slot domain
   k = j+1..60 (three bases per k for k >= 9, sub-9 scan).
   The staircase polynomials Delta_j equal the staircase-gap
   family [j(j+3)/2]k^{j-1} + 2j(k^{j-2}+...+k^2) + (3j+2)k -
   (j^2-1) (j=2: 3k-1) as exact polynomial identities per
   j = 2..8, positive on k = j+1..200, and hand-positive for
   ALL k >= 2.  So given the formula, the deepest eight rows'
   top thresholds form a strict staircase t_{k-8,8} < ... <
   t_{k-1,1} = mu_k for every k >= 9.  j >= 9 (c_9 = 11,
   e_9 = 2) is a prediction only.
9. **F9 published-data cross-check**: published k58/59/60 prelim
   row k-5 exits equal N5* (k=58,60) and N5*-1 (k=59, where the
   published rows_k_minus last-count-7 convention lands exactly
   on the F6 dip point {175:4}; the anatomy convention gives
   N5* at all three k).  Independent path.

## Verification

Kit `caps-m4row-rowkminus5-exit-20270102`: P0 (blob-pinned T35
engine 3f36104f) + X1 extended-Newton bridge (96 points, both
directions; the published M.newton_eval breaks for negative w,
the extension reproduces the direct engine P/S rows below the
family anchor) + G1..G8, 190,453 checks ALL PASS, ~37 s,
byte-identical rerun, tamper 6/6.  Report in
output/rowkminus5_exit_report.json, MANIFEST.sha256 alongside.

## Environment notes

- The sandbox was reset between sessions: /home/user/work was
  rebuilt from GitHub (t35 kit scripts re-fetched and blob-pin
  re-verified, prelim k58-60 outputs re-fetched) before the
  kit run.
- The G4 no-tie proof in the kit docstring was corrected to the
  D4'' divisibility argument before the final runs (the
  "two size bounds + 2^a 3^b endgame" sketch from the earlier
  round is superseded; the two integer bound echoes were removed
  as vestigial, check count 190,506 -> 190,453).

## Not claimed

- Lemma-E hand derivation of t5 (machine fit + verification
  only); B0inc5(k) closed form beyond the table.
- Base-free hand proof of the dominance windows (two-base sign
  consistency only); count-7 domain threshold B5(k) (quintic
  single-crossing, open).
- Exit law outside the chain domain (k = 9..11 canonical exits
  are model facts).
- Family law beyond k = 60 or for j >= 9 (prediction only).
- 11x11 status UNKNOWN; verdicts not consumed.  check.py /
  build.py not run (PC unreachable this session).

## Next candidates (fast lane)

- Row k-6 exit law: t6 closed form already follows from the
  family law (D_6 = 4k^5+k^4+k^3+k^2+k+1); B0inc6 chain,
  no-tie (the same divisibility argument should adapt: need
  k^{N+k-6} | 4(k-6) vs k^2 > 4(k-6)), count-8 census and
  segments are not yet run.
- j = 9 family verification (c_9 = 11, e_9 = 2) on the slot
  domain k = 10..60.
- xcheck lanes for K8501/K8503/K8505/K8506/K8507 (third-party
  re-verification of the published closed forms against the
  family law).
- Cross-order dichotomy hand proof (K8516 census is machine
  only).

## Session context

0930z fast-lane run.  HEAD at push time re-checked (60369341);
K8518/K8519 confirmed free on latest main before push (K8517
taken by 789a19c5).

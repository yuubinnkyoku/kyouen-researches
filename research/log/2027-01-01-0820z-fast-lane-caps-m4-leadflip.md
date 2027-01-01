# 2027-01-01 0820z fast lane (continued 4, second result):
# Lemma NUML-LEAD + Theorem THRESH-FLIP (K8422)

## Context

Immediately after publishing K8420 (Theorem T7-EXACT, commit
124e4c6a), whose structural notes recorded the threshold break
(a0(7) = 13 = 2k-1, not 2k-2) and asked whether 2k-1 is the new
stable law or the threshold drifts.  The fastest way to answer
is the M87 sign scan planned as the next datum; the answer turned
out to be far stronger than expected: the whole threshold
function a0(k) has an exact closed form.

## What was done

1. M87 = NumL(8) - 8NumL(7) scan (a in [9,40], v in [band7+1,
   400]): clean from a=16 on; a=15 (= 2k-1) has negatives from
   v=27.  So a0(8) = 16 = 2k, and 2k-1 dies immediately.
2. Extended scan k in {5,6,9,10}: a0 = 8, 10, 19, 22 - the
   3k-8 law (exact on k in [6,10]) predicts 19 and 22 correctly.
3. v-lead coefficient scan: the sign of [v^(a-1)]M(k) flips
   negative -> positive exactly at a = a0(k) for every k in
   [5,10] checked.  This suggested the lead coefficient is the
   right invariant.
4. Interpolated the lead coefficient LC(k,a) as a polynomial in
   a: degree 14, ugly.  Then the hand derivation: coefficient
   bookkeeping on the six summands gives the clean closed form
   [v^(a-1)]NumL(t) = 3(a-5)t^a (the degree-a parts cancel
   4-2-2=0; the t^(a-1) parts telescope to zero via
   S4 = a(a-1)/2 - 6).  Hence
   LC(M(k)) = 3(a-5)k[k^(a-1) - (k-1)^a].
   Cross-checked against the earlier scan values: 566505 at
   (5,8), -14565 at (5,6), 28086390 at (6,10) - all exact.
5. Theorem THRESH-FLIP: sign(LC(M(k))) = sign(a - a0(k)) with
   a0(k) = min{a >= 2: k^(a-1) > (k-1)^a} = floor(ln k /
   ln(k/(k-1))) + 1 (coprimality of k, k-1 forbids equality, so
   the flip is strict and a* is never an integer).  Verified
   against exact integer search for k in [2,40] (and the kit
   runs [2,60]): table 2,3,5,8,10,13,16,19,22,26,29,33,36 for
   k=2..14.
6. The 3k-8 empirical law broke as soon as it was tested beyond
   its fit range: a0(11) = 26 != 25 (found in the lead-flip
   extension scan k in [5,14]).  This is a clean lesson: the law
   was fit on k in [6,10] and died at k=11; the closed form
   a0(k) ~ k ln k explains all of it (first differences
   2,3,3,3,3,4,3,4,3 = the slow growth of ln k).
7. Asymptotics: a0(k) = (k-1)ln k + (ln k)/2 + O(ln k/k);
   certificate constant c(k) = k((k-1)/k)^(a0(k)-k) -> e
   (numeric observation; c(5)=2.56, c(6)=2.894, c(7)=2.778,
   c(8)=2.739, ...).
8. Obstruction consequence: for a < a0(k), M(k) < 0 for all
   large v, so the G-k-POS route cannot exist below a0(k); the
   published bases 8/10/13 are exactly a0(5/6/7); T8 needs base
   16 + 7 explicit slices {9..15}; T9 base 19 + 9 slices.  The
   K8419 induction skeleton (base 2k-2) is corrected.
9. Census k in [11,14]: regime-clean threshold equals a0(k)
   at cap 1000, with a cap artifact found and pinned: (k=13,
   a=32) is clean to v=400 but its first negative is at v=952
   (lead negative, tail far out) - demonstrates why the
   lead-flip law, not a fixed-v census, is the invariant.
10. Kit caps-m4row-leadflip-20270101: 7 gates ALL PASS, 9,292
    checks, ~1.4 s, deterministic md5
    eaff66ab1fcef11c46306711ef5f9bdd, tamper 8/8.  Bring-up
    fixes: G2 range must start at a >= 4 (the identity's
    domain; at a=3 the empty P4 product changes the degree
    structure), the 2k-2 comparison law has a0 < 2k-2 at
    k in {3,4}, an LC pin typo (280086390 -> 28086390), and
    the band tamper initially passed undetected until a
    band-definition pin against the published K8406 band_t
    was added to G4 (tamper-design lesson: regime-boundary
    tampers need their own definition pins, since the
    mathematical claims can be insensitive to small shifts
    of a clean scan range).

## Publish

K8422-caps-m4row-leadflip.md + kit (4 files) + this log, pushed
to main after re-fetching latest (K8422 free, no path
collisions).  Fetch-back string-identity check on all 6 files.

## Open next

- T8-EXACT assembly: base 16 (constant 8(7/8)^8, exact at
  a=16), B8 = 28d6+112d5+280d4+336d3+210d2+56d1 (K8419
  formula), explicit small-a closure a in {9..15} (7 slices -
  the largest load so far; a=15 is the first slice where the
  old 2k-2 pattern would have placed the base).
- Prove M(k) > 0 on the whole regime v >= band+1 for all
  a >= a0(k) (G-k-POS generalization; k <= 7 done, k in [8,14]
  census-only).
- a=k+1 exception-row law for k in {8,9} (cheap census).
- LC(W_t) = t^(a-t) direct proof (currently derived via
  K8417 Q-LEAD consistency).

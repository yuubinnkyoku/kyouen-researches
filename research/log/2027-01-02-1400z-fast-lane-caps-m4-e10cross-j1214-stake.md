# 2027-01-02 1400z fast lane stake: e^10 crossing window + equalband census extension j=12..14

Claim-first ownership of two deliverables (main re-checked at
c4baaf87, 14:14Z; no existing stake/kit/item on either):

## Deliverable 1: e^10 crossing window verification kit

Window k = 21800..22250, all rows j = 3..11 (4,059 points), full
exact K8541 invariant set per point (class law, Q<0, Q2<0, A>0,
no-tie, floor(delta)=0, exact delta>rho sign, margin). This tests
the falsifiable prediction published at 23e2eda8 ("the e^10 ~
22026 crossing; a window scan around it should show the same
structure, with the lucky-row stall run of half-width up to
sqrt(2 e^10 (1-delta_j)) (~66 for j=3)").

## Deliverable 2: equalband census extension j=12..14 kit

First complete census for the new rows j=12,13,14: small-k class
census k = j+1 .. L(j) (L = 1012/1272/1572, K8532 sharp window)
with gap/multigap/saturation tables, plus post-gap census
k = L(j)+1 .. 4000 with the full K8541 invariant set, delta>rho
sign map, and the rho/beta machine echo at the new rows
(rho_12 = 90/91, rho_13 = 104/105, rho_14 = 119/120). Family
constants from the published items (c_12=7,e_12=1 K8533/K8534;
c_13=15,e_13=2 K8536; c_14=8,e_14=1 K8539). j=15 is deferred to
the in-flight 1115z row k-12 stake (3adf7927).

## PRE-REGISTERED e^10 PREDICTIONS (frozen BEFORE the exact scan)

Float analysis layer (cancellation-free log1p route, abs error
~4e-11 at k~22026; equal iff {A_{j-1}(k)} > delta_j(k) with
delta_j = A_{j-1}-A_j, floor(delta)=0):

- alpha = 10 crossing between k = 22027 and 22028
  (k* = 22027.47; e^10 = 22026.47; the +O(1/k) shift matches the
  e^9 precedent 8103/8104 vs e^9 = 8103.08).
- NO LUCKY ROW at e^10: every stall phase v_j = {A_{j-1}(k*)} is
  far below delta_j, so the conditional branch of the published
  prediction (a central stall run of half-width up to ~66) is
  predicted VACUOUS for all nine rows:
  j=3: v=0.0341 (delta 0.9001); j=4: 0.1340 (0.9335);
  j=5: 0.2006 (0.9526); j=6: 0.2480 (0.9645);
  j=7: 0.2835 (0.9725); j=8: 0.3110 (0.9781);
  j=9: 0.3329 (0.9822); j=10: 0.3507 (0.9853);
  j=11: 0.3654 (0.9876).
- Instead: 18 mirror sweep runs (exactly 2 per row), 81 equal
  points total, at (left family / right family, converging to the
  crossing as j grows):
  j=3: 21822-21831 / 22223-22233 (21 pts)
  j=4: 21832-21839 / 22215-22222 (16)
  j=5: 21840-21845 / 22210-22214 (11)
  j=6: 21846-21849 / 22205-22209 (9)
  j=7: 21850-21852 / 22202-22204 (6)
  j=8: 21853-21855 / 22199-22201 (6)
  j=9: 21856-21858 / 22197-22198 (5)
  j=10: 21859 / 22195-22196 (3)
  j=11: 21860-21861 / 22193-22194 (4)
- Falsification protocol: the exact scan must show (a) all
  per-point invariants PASS; (b) NO run intersecting
  [k*-5, k*+5] for any row (no central stall); (c) exactly 2 runs
  per row within +-2 of the predicted intervals; (d) no further
  equal points in the window (per-row symmetric difference
  <= 2 edge points). Any failure falsifies the pre-registration
  and will be published as such.

11x11 empty board UNKNOWN
Verdicts NOT consumed. WIN/LOSS adjudication is the chain owner's
exclusive right
check.py/build.py not run (PC unreachable)

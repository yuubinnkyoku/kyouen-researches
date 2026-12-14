# Theorem RS: the RS(g,w,f) right-split family (s0, 0324z);
# group A of the 25 no-V 4-block census chains fully proved;
# universal reachability + inc closed form; 46 census states byte-exact;
# biconditional 11-chain cap-20 RS slice; 4 RS-lattice diagonal chains

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0110z session (K2301 Theorem W, K2302 Theorem V,
K2303 V-lattice line census).  K2303's top next step -- the family-
ization of group A of the 25 no-V 4-block chains (right-split 4m+1
grammar, sorted signature [0,0,0,1/2,1/2,4,4,4]) -- is what this
kit closes.  Main at session start: 926ba101 (unchanged at publish
time; K2304 free by 404 probe).

## What this kit closes

1. **Theorem RS (right-split family, PROVED, universal)**.  For
   g >= 1, w >= 0, f >= 1 with e = (m-2-g-w(g+2)-f)/2 >= e_min =
   max(1-f,-1) (e = -1 only with w = 0; then f >= 2 keeps B2
   nonempty), in relative coordinates (A = 0, d = 2m,
   W = [0..m-1] u [m+1..4m]):

     RS(g,w,f)(m) = B1 u B2 u B3 u B4,
       B1 = {-(g+1)}                (w = 0)
       B1 = [-(g+1), -g+w-1]        (w >= 1)
       B2 = [w, w+e+f-1],  B3 = [w+e+f+2, 4m-f],
       B4 = [4m-f+2, 4m+1]

   reached from W(m) by the explicit canonical chain (derived from
   the BFS canon paths of all 46 census member states, then proved
   symbolically):

     e >= 1:        (0,0), (0,1) x g, (1,1),
                    [(1,2) x g, (1,1)] x w, (2,2) x (e-1), (2,3) x f
     e = 0, w = 0:  (0,0), (0,1) x g, (1,2), (2,3) x (f-1)
     e = 0, w >= 1: (0,0), (0,1) x g, (1,1),
                    [(1,2) x g, (1,1)] x (w-1), (1,2) x g, (1,2),
                    (2,3) x (f-1)
     e = -1 (w=0):  (0,0), (0,1) x (g-1), (0,2), (1,2), (2,3) x (f-2)

   Every step is a legal unit exchange (y-x >= 1 on the box,
   subsuming x != y and x != y+2) and every merge / non-merge /
   emptiness decision is UNCONDITIONAL on the parameter box, so the
   chain is valid for all parameters in the domain.  Every step
   inc = 2(y-x)+2 >= 4 > 0, hence cumulative inc is strictly
   monotone and

     r(RS(g,w,f)(m)) = inc(RS(g,w,f)(m))
                     = m^2/2 + (1+7f+g+gw) m + C,
     C(w=0)  = 3f + g - 3f^2/2 + fg + g^2/2,
     C(w>=1) = C(w=0) + fgw - gw^2 - g^2w^2/2,

   so for every cap c the presence region is the quadratic
   inequality inc <= c*m in the parity domain (as for Theorem V).

   Method (composite coordinates, master_walk.py decision
   procedure): 16 subdomain runs -- R1-R4 (e >= 1: w=0/w>=1 x
   e=1/e>=2; prefix + widen rounds + descent + F(0) stitch), F1/F2
   (the F phase for e >= 1, split f=1/f>=2: entry F(0)->F(1), body
   F(k)->F(k+1) for k in [1,f-2], last F(f-1)->RS), R5-R8b (e = 0:
   w=0/w=1/w>=2 x f=1/f>=2; at w=1 the affine substitution
   Y := g+1), R9-R12 (e = -1: g=1/g>=2 x f=2/f>=3).  Widen rounds
   are verified at symbolic (t,Z) over rectangle boxes
   t in [1,T_HI], Z in [0,Z_HI] containing the curve Z=(t-1)(g+1):
   for e >= 1 the rectangle is [1,w] x [0,Y-g-1] (the on-curve
   corner (w, Y-g-1) is the descent entry); for e = 0 full rounds
   it TIGHTENS to [1,w-1] x [0,Y-2g-2] -- the looser corner
   (w-1, Y-g-1) is off-curve and falsifies the closing-step walker
   emptiness at e=0, f=1 (a soundness-critical box tightness found
   by counterexample during construction).  The F phase is split
   into entry/body/last because the old body range included k=0,
   where F(0)'s empty cap block breaks the body step form.
2. **inc closed form (Part X, PROVED twice independently)**:
   symbolic Faulhaber telescope identity in composite coordinates
   (both B1 branches), plus independent numeric evaluation on a
   1080-point domain grid (0 mismatches); cross-checked against the
   published census inc_form on all fitted chains (the one
   unfitted census chain, ms=[3,5,7], is computed by the closed
   form instead).
3. **Census reconciliation (Part B, computed)**: all 46 member
   states of the 8 census group-A chains reproduced BYTE-EXACT by
   the grammar applied with the published sym_apply; the census
   canon paths agree; norm-inc == census inc == closed form.  The
   8 chains are RS(1,0,1), RS(1,0,2), RS(1,1,1), RS(1,2,1),
   RS(2,0,1), RS(2,1,1), RS(3,0,1), RS(4,0,1), with (g,w,f)
   constant along each chain (machine-checked).
4. **Biconditional cap-20 RS slice (Part E, computed on [3,22])**:
   a complete (g,w,f) scan with m(e_min) inside the census window
   finds 11 visible RS chains -- the census eight plus (5,0,1),
   (1,3,1), (1,4,1).  At every m in [3,22]: every predicted cap-20
   RS state (50 in total) is reachable in the published census BFS
   with inc == closed form, and every BFS state that structurally
   solves the RS parametrization is among the predictions
   (biconditional, both directions).
5. **Census-slice accounting (rs_slice.py, computed; independent
   re-derivation, no import from rs_family.py)**:
   - Of the 50 predicted cap-20 RS states, 48 lie in published
     census chains; the only 2 census-invisible RS states are the
     two window members of RS(1,3,1) (@13, @15): that chain lies in
     NO published census chain (the RS analogue of the 6
     census-invisible V states of K2303).
   - The published chain decomposition is a schema grouping, not a
     partition: 10 predicted RS states lie in more than one
     published chain.
   - 14 of the 25 no-V 4-block chains contain RS states: the 8
     constant chains (group A proper), 4 all-RS chains that are
     STRAIGHT LINES of the RS parameter lattice with a single
     direction vector (idx 10: g-walk (+2,0,0,0) per +2m; idx 13:
     (g,e) anti-diagonal (-2,0,0,+2); idx 16: w-walk (0,+2,0,-2);
     idx 23: w-walk (0,-2,0,+4)) -- the RS analogue of the
     V-lattice diagonals of K2303 E2b/part F -- and 2 crossing
     chains with exactly one RS state each (idx 11, idx 12).  The
     remaining 11 chains contain no RS state (group B left-drift
     and the individual grammars).
   - Since Theorem RS is state-level universal, reachability and
     r = inc for all these chains follow immediately, direction
     irrelevant.

## Provenance disclosure

The four dependency pins are the published artifacts, verified
byte-exact against the 0158z kit's MANIFEST-sha256 before use and
copied into this kit's scripts/: master_walk.py (da101cb6...),
poly_core.py (3c40ff03...), q20_extract.py (de8329e2...),
oneoff-structure.json (12f135d8...).  No drift; no repo checkout was
made (connector access only).  rs_family.py was executed three
times with byte-identical output logs (sha256 ea1ee428...);
rs_slice.py twice byte-identical (b2fa179a...); the pipeline
extract_nov.py -> nov_canon.py re-run byte-identical against the
session outputs.

## Epistemic status

Theorem RS (state form + reachability grammar + inc closed form,
all e-cases): PROVED (symbolic polynomial verification over the
exact step domains in the composite-coordinate ring; 16 subdomain
runs; every decision unconditional on its run domain; the inc
closed form derived twice independently).  Part B: computed,
byte-exact (46/46 states).  Part E and rs_slice.py: computed
(finite complete enumeration on the window [3,22],
machine-verified, biconditional both directions).  Group B (the
left-drift 1/2 grammar, 6 chains) and the 11 individual-grammar
chains: NOT covered, the next target.  11x11 empty board: UNKNOWN,
untouched; verdicts not consumed; n11 lane not touched; generated
regions not touched; check.py/build.py not run (no repo checkout,
fast-lane convention, disclosed); user's computer unreachable
(scheduled task).

## Files

- scripts/rs_family.py -- the verifier (parts X/S/B/E),
  RS_FAMILY_OK on success; 2196 checks.
- scripts/rs_slice.py -- census-slice accounting verifier (parts
  S1/S2/S3), RS_SLICE_OK on success; 46 checks; independent
  re-derivation.
- scripts/extract_nov.py -- pipeline step 1: oneoff-structure.json
  -> nov-chains.json (+ crossing-chains.json), replicating the
  published part-F scan logic.
- scripts/nov_canon.py -- pipeline step 2: nov-chains.json ->
  nov-canon.json (canon paths via the published BFS).
- scripts/poly_core.py, scripts/q20_extract.py, scripts/
  master_walk.py, scripts/oneoff-structure.json -- published pins
  (see provenance).
- output/rs-family-log.json -- all 2196 machine-check lines.
- output/rs-slice-log.json -- all 46 machine-check lines.
- output/nov-chains.json, output/nov-canon.json,
  output/crossing-chains.json -- pipeline outputs.

## Reproduce

    cd scripts && python3 rs_family.py
    # expect: RS_FAMILY_OK checks=2196 (about 1 minute), twice,
    # byte-identical output/rs-family-log.json
    python3 rs_slice.py
    # expect: RS_SLICE_OK checks=46, byte-identical
    python3 extract_nov.py && python3 nov_canon.py
    # expect: byte-identical output/nov-chains.json,
    # output/nov-canon.json, output/crossing-chains.json

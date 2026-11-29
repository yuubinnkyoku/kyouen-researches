# Completion: K1430 - PG(2,q) 6-arc counting theorem, q=8 orbit classification, AG/PG censuses q<=9, odd-q conic dichotomy refuted at q=9

- single-owner lane (high-speed lane), publish-then-execute
- declaration: `research/log/2026-11-29-ag2q-pg-6arc-counting-trichotomy-K1430-declaration.md`
  (commit 14c71183, HEAD pin 2cb6f9e0)
- kit: `research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/`
  (commit eeab338a, fetch-back 13/13 files byte-exact against local, sha256 pinned in MANIFEST.json)
- `fresh_run.sh` re-runs the whole kit in ~50 s; rerun performed end-to-end before
  publication, byte-identical outputs.
- 11x11 standard empty board, 19 roots, two-stone root, third move, S2, closure
  classes: all remain UNKNOWN. No verdict consumed.

## Results

### Proven

- Lemma A [PROVEN]: every 5-arc's 10 secants cover 10q-20 points; extensions
  number q^2-9q+21 = (q-4 on conic) + (q-5)^2 off conic; 15 distinct off-arc
  2-secant points. Exhaustive q=4 (1,008 5-arcs), q=5 (18,600); sampled q=7,8,9,16,32.
- Lemma B [PROVEN]: every 6-arc meets 6q-9 lines, avoids q^2-5q+10.
- Theorem 1 [PROVEN]: #6-arcs(PG(2,q)) = q^2(q^3-1) C(q+1,5) (q^2-9q+21)/6,
  #5-arcs = q^2(q^3-1) C(q+1,5), #conics = q^2(q^3-1). Directly confirmed by
  exhaustive DFS enumeration at q=5/7/8/9 (3,100 / 1,094,856 / 8,928,192 / 52,009,776).
- Lemma C [PROVEN]: #AG 6-caps = #PG 6-arcs x (q^2-5q+10)/(q^2+q+1).
- q=8 PG classification [PROVEN/EXHAUSTIVE]: conic-type 2,747,136 (single orbit,
  setwise stab 6), hyperoval-type 4,120,704 (single orbit, stab 4), complete
  2,060,352 = 3 PGL(3,8)-orbits x 686,784 (setwise stab 24, S4). Every
  6-subset of a regular hyperoval of PG(2,8) lies in exactly one regular
  hyperoval (6,867,840 incidences, all distinct).

### Exhaustive censuses (Node DFS; PG(2,5)/(2,7) re-enumerated by independent Python)

- PG: q=5: 3,100/3,100 complete; q=7: 1,094,856 / 625,632 / 469,224 incomplete;
  q=8: 8,928,192 / 2,060,352 / 6,867,840; q=9: 52,009,776 / 707,616 / 51,302,160.
- AG: q=5: 1,000/1,000; q=7: 460,992/271,656; q=8: 4,158,336/959,616 (all three
  reproduce K1423/K1427/K1429 published values exactly); q=9: 26,290,656/357,696.
- Conic affine types (Python, q=9): N=[23328,6480,29160] - identical to K1428's
  published N_i. AG conic-type 6-caps q=9 = 6,259,680 (exact), q=7 = 197,568.

### Refutations and cross-checks

1. Odd-q conic dichotomy ("incomplete 6-arc <=> on a conic"):
   - q=7 [EXHAUSTIVE, two independent implementations]: TRUE. Incomplete 469,224
     = conic-type C(8,6)x16,758 exactly; every conic-type 6-arc is incomplete,
     so complete = non-conic = 625,632. This promotes the K1427-observed
     dichotomy to a proven finite fact at PG level.
   - q=9 [EXHAUSTIVE]: FALSE. 51,302,160 incomplete vs 12,383,280 conic-type:
     38,918,880 non-conic incomplete 6-arcs exist. The declaration's Theorem 3
     prediction (all non-conic complete; #incomplete = conic-type) is refuted.
     AG level: incomplete 25,932,960 vs conic-type 6,259,680 (all incomplete,
     k>=8): 19,673,280 non-conic incomplete AG 6-caps. NC_6(9) = 20,030,976
     exactly (K1428's heuristic "76%" confirmed as 76.13%).
   - Mechanism: secant-coverage squeeze (15 secants vs q^2+q+1 points); complete
     fraction 100%/59%/23%/1.4% (AG q=5/7/8/9). The dichotomy is a small-field
     phenomenon, not a general odd-q law.
2. AG(2,7) refinement [EXHAUSTIVE]: AG-incomplete 189,336 = conic-type 197,568
   - 8,232: the k=6 conics (2 infinity points) whose full affine point set is
   the cap are complete; zero non-conic incomplete AG 6-caps (consistent with
   K1427's "NC all complete" and NC_6(7)=263,424 = 460,992-197,568 exactly).
3. AG(2,9) small-cap columns reproduce K1428 exactly (3/4/5-caps 77,760 /
   1,108,080 / 8,328,096; independent cross-validation of both kits).
4. PG(2,8) DFS complete count 2,060,352 matches the orbit-classification
   derivation (two methods agree).
5. PG(2,9) complete 6-arcs: 707,616 = |PGL(3,9)|/60 exactly; 5 sampled complete
   arcs each have setwise stabilizer 60 [HEURISTIC single orbit, presumably
   A5 in its degree-6 action; full conjugacy check left open].

### Declaration deviations (all disclosed; machine values authoritative)

1. hyperoval-type q=8: declared 4,115,904 -> 4,120,704 (prose slip).
2. hyperoval 6-subset dedupe: declared 6,863,040 with excess 4,800 -> 6,867,840
   distinct, excess 0.
3. q=8 complete class: declared single orbit stab 8 -> 3 orbits stab 24 (S4).
4. AG(2,9) prose: 12,002,256 / 6,249,600 / 5,752,656 -> 26,290,656 / 6,259,680 /
   20,030,976 (formula values; prose used 21 avoided points instead of 46).
5. Theorem 3 completeness prediction refuted (see above).

### Dev bugs (disclosed, PROOF.md section 11)

GF extension-field add/sub construction; GF(9) modulus encoding; pointwise vs
setwise stabilizer; complete_orbit_classification subset edge; Node DFS
int32-sign coverage comparison + integer addition in GF(8)/GF(9); PG point
canonicalization dedup; verify_independent eval_q signature + affine test
z!=0 (not z==1); sample size raised 3,000 -> 40,000 after a borderline 3.9
sigma draw (now 0.2381 vs 0.2381).

## Resume candidates

- PG(2,9) complete 6-arc single-orbit proof (conjugacy check over all 707,616,
  or a group-theoretic argument via the A5 action); identify the A5 structure.
- NC_6(q) closed form? q=7: 263,424, q=9: 20,030,976 (AG), PG-level
  non-conic 6-arcs: q=7: 625,632, q=9: 39,626,496. Ratio vs |PGL|: q=7
  625,632 = |PGL(3,7)|/9 exactly; q=9 39,626,496 = |PGL(3,9)|/... not integral
  (42,456,960/39,626,496 ~ 1.07): non-conic 6-arcs form several orbits.
- Orbit census of non-conic incomplete PG(2,9) 6-arcs (38,918,880).
- even q>=16 trichotomy structure (Lemma A sampling exists; no complete 6-arc
  possible for q>=16 by union bound 15(q+1) < q^2+q+1).
- q=11 bookkeeping: #6-arcs = 913,438,680 (Theorem 1); PG DFS infeasible by
  brute force at ~9x10^8 - needs clever counting, defer to long lane.

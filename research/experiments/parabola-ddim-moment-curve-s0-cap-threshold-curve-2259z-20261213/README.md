# Per-cap sharp thresholds + pure-value-filter structure (Theorems U3/U4, families Q/Q~)

Kit date: 2026-12-13 22:59Z session (fast lane, s0 parabola moment curve).
Closes K2295's open item ("per-cap tight thresholds", cap 16m included),
uncovers the complete structure behind them (pure value filter at every
m, boundary entry spectrum rho, two quadratic families), and extends
the K2295 identifications S41/S54 down to the full Theorem Q/Q' ranges.

## Setting

Same register as the q20 / capfilter kits: d = 2m, W = ((0, m-1),
(m+1, 4m)) in relative coordinates (absolute = relative - 2m), single
hole at m, 4m stones. Unit exchange = block bottom x -> x-1 paired
with block top y -> y+1 (sum-preserving); inc is a state function
(step adds 2(y-x)+2, cumulative inc telescopes to inc(X)); states kept
while cumulative inc <= cap. S20 = the 207-pattern closed form of
Theorem Q20 (K2288, proved for m >= 111, tight).

## Theorem U3 (per-cap sharp threshold curve)

For a cap form C(m), M(C) = the smallest M such that

    reachable(m, C(m)) == S20(m) ∩ {inc <= C(m)}

for every m >= M with 0 <= C(m) <= 20m.  Determined exactly for all
23 cap forms (m >= 111 side: Theorem U2 of K2295, proved; the
[M, 111) band: finite complete enumeration, BFS ground truth;
sharpness: explicit binding witness at M-1):

    cap        M(C)   binding witness at M-1
    0m, 1m        1   (none: equality at every m)
    k*m for k in [2, 13]:   M = 2k - 1
        binding at m = 2k-2: the quadratic family Q (even m) with
        inc = m(m+2)/2 = k*m exactly (one-off in the published
        decomposition; at k=13 also B415 with 22m-220 = 308 <= 312)
    k*m for k in [14, 20]:  M = floor(220/(22-k)) + 1
        binding at m = floor(220/(22-k)): the affine family
        B415 (inc 22m-220, the K2288 [33,111) inventory's B119)
    14m - 70     19   binding at m=18: Q(18), inc 180 <= 182
    14m - 14     26   binding at m=25: B415 (330) and B417 (336)

Corollary (K2295 U1 extended): since M(14m-70) = 19 <= 22 and
M(14m-14) = 26 <= 50, combining with Theorem Q / Q' gives

    S41(m) == S20(m) ∩ {inc <= 14m-70}   for ALL m >= 22
    S54(m) == S20(m) ∩ {inc <= 14m-14}   for ALL m >= 50

(the identifications hold on the full Theorem Q / Q' ranges, not just
m >= 111).

## Theorem U4 (pure value filter at EVERY m >= 1)

r(X) := the minimal cap at which X is reachable (minimax path value;
computed by Dijkstra on the cap-20m state graph with relaxation
r[v] = min(r[v], max(r[u], inc[v]))).  Machine result over ALL m in
[1, 110] and ALL states of reachable(m, 20m):

    r(X) == inc(X)      (0 exceptions; S20 and boundary states alike)

Hence, for every m in [1, 110] and EVERY cap 0 <= C <= 20m at once
(not just the 23 forms):

    reachable(m, C) == {X in reachable(m, 20m): inc(X) <= C}

and for m >= 111 the same holds by U2 (where the inventory is S20
itself).  So the cap NEVER restructures the reachable set at any m:
it is a pure value filter on the full inventory at every m >= 1, and
the U2 threshold 111 is explained entirely by the death of boundary
states (B(m) = reachable(m,20m) \ S20(m) is empty for m >= 111), not
by any change of filter behaviour.  In particular the inclusion side
S20(m) ∩ {inc <= C} ⊆ reachable(m, C) never fails (0 missing states
over the whole scan), even at m where the canonical chains are invalid
or non-monotone.

## Rho: the boundary entry spectrum (closed form)

rho(m) := min inc over B(m)  (== min r by U4).  Complete closed form
on [1, 110], with unique achievers identified and asserted:

    rho(1)  = 10                     sporadic state ((-1,-1),(2,3),(5,5))
    rho(m)  = m(m+2)/2       even m in [2, 22]   (family Q, unique)
    rho(m)  = (m+1)(m+3)/2   odd  m in [3, 21]   (family Q~, unique)
    rho(m)  = 22m - 220      m in [23, 110]      (family B415, unique)
    rho(m)  = +infinity      m >= 111             (no boundary states)

and the whole curve is reproduced by

    M(C) = 1 + max{ m in [1, 110] : C(m) >= rho(m) }

(asserted for all 23 cap forms; this is the closed-form master
equation of the threshold curve).

## Families Q and Q~ (first NON-AFFINE state families)

The rho achievers on [2, 22] are two quadratic-inc families that are
invisible to the published affine pair-fit (they live on one parity
each, so no lockstep pair (m, m+1) ever sees a member twice; they
appear among the 833 one-offs of K2288 §3b):

    Q(m)  = {-1} ∪ [0, m/2-2] ∪ [m/2+1, 4m]      (even m)
      inc = m(m+2)/2  (algebra: inc = 1 + m^2 - (h-1)^2 - h^2 with
      h = m/2, machine-checked exactly at every m of the domain)
      canonical chain: (0,0) then (1,1) x (m/2 - 1)   (uniform)
      present + boundary at EVERY even m in [2, 38]; a one-off in
      the published decomposition at every such m; absent for even
      m >= 40 (proved: inc = m(m+2)/2 > 20m and inc is a state
      function; corroborated by BFS at m in {40, 42, 60, 110})
    Q~(m) = {-2} ∪ [0, (m-5)/2] ∪ [(m+1)/2, 4m]  (odd m)
      inc = (m+1)(m+3)/2 (algebra: inc = 4 + (2h+1)^2 - (h-1)^2 - h^2
      with h = (m-1)/2, machine-checked exactly)
      canonical chain: (0,0), (0,1), (1,1), then (2,2) x (h-2)
      present + boundary at EVERY odd m in [3, 35]; one-off; absent
      for odd m >= 37 (proved + corroborated)

So 19 (Q) + 17 (Q~) = 36 of the 833 published one-offs are members of
these two quadratic families — the one-off pool is not all sporadic.

## Lemma M (monotone chains; G1/G2 reproduction)

The 207 canonical parent chains (published q20 machinery, re-verified
symbolically here) carry 1,409 step inc forms; all are non-negative
for m >= 18 (m_mono; min step value at m=111 is 186, reproducing the
K2295 G1 check); the telescope identity per pattern is asserted (G2).
Concrete scan of all chains at every m in [1, 112]: every chain is
valid AND monotone from m >= 21 (bad chains only at m <= 20; e.g.
205 bad at m=1, 85 at m=12).  Hence for m >= 21 no S20 state with
inc <= C can be unreachable at any cap C.  (The U4 scan shows the
stronger fact: the inclusion holds from m = 1.)

## Machine checks (cap_threshold_curve.py, all PASS, 2 runs byte-identical)

- S1: 1,409 step forms, m_mono = 18, min-at-111 = 186, concrete
  chain scan [1, 112], Lemma M bound 21.
- S2: boundary decomposition regenerated verbatim (q20_smallm.fit(1)):
  426 families + 833 one-off states, 0 phantoms, per-m exact on
  [1, 111) (reproduces K2288 §3b).
- S3: threshold curve, 23 cap forms x m in [1, 112]: BFS vs filtered
  S20; U2 corroboration at m = 111, 112 for every cap form; every
  extra attributed to a family or a one-off; every missing state
  (none occur) would have to sit at an m where its own pattern's
  chain is invalid/non-monotone (asserted per state).
- S4: M(20m) = 111 reproduces the Q20 tight threshold; S41/S54
  extension corollary; 0 missing states anywhere.
- S5: minimax r(X) == inc(X) for all states, all m in [1, 110]
  (0 exceptions); spot set-equality reachable(m,C) == {X: r(X) <= C}
  for 8 sample m x 23 caps (Dijkstra vs BFS, two algorithms);
  rho closed form asserted on the whole [1, 110]; curve reproduced
  from rho for all 23 forms.
- S6: Q (even [2, 38]) and Q~ (odd [3, 35]): presence, boundary
  status, exact inc (algebra-checked), uniform canonical chain,
  one-off status, proved absence beyond death; unique rho achiever
  identity on [2, 22]; B415 = ((-1,9),(11,m-12),(m-10,4m)) with
  interval [23, 110] as the unique achiever on [23, 110]; closed
  forms M(k*m) = 2k-1 (k in [2, 13]) and floor(220/(22-k))+1
  (k in [14, 20]) asserted.

## Reproduction

Inputs (pinned, NOT republished): q20-patterns.json — sha256
1900c3ea318ee35998e1620e86870333ff06d9b25235aeea96eb3acb5a4fe58f
(== q20 2035z kit output/q20-patterns.json).  Fetch it, copy to the
scripts directory as q20_patterns.json (q20_theorem.load() opens the
underscore name), then run `python3 cap_threshold_curve.py` twice and
diff the logs (byte-identical: run1 == run2, sha256
9644977b61d865db25eb79c371725939934217c13c3b597288c3057da3b62923).
Runtime ~7 s per run.  The script also writes
cap_threshold_curve.json (the run here copies it to
output/cap-threshold-curve.json; sha256
e9f797e473a9476a646dd121423847ff0c6bdaeab9c2281e7f1ca655b6ca82dc).

Dependencies: q20_extract.py / q20_theorem.py / q20_boundary.py /
q20_smallm.py are byte-identical to the q20 2035z kit scripts
(sha256 pins in that kit's MANIFEST-sha256; q20_boundary and
q20_smallm are needed because cap_threshold_curve.py reuses
presence_interval and the verbatim family fit).

## Epistemic status and limits

- m >= 111 parts of every M(C): proved (Theorem U2, K2295).
- [M(C), 111) bands and sharpness: computed (finite complete
  enumeration with byte-exact published machinery; complete because
  the band is finite and every m is checked).
- U4 (r == inc): computed on [1, 110] (complete enumeration over all
  states; covers ALL caps at once per m); m >= 111 by U2 (proved).
- Q/Q~ inc formulas: proved by algebra (sum-of-squares telescopes;
  machine-checked exactly at every m of the finite domains); presence
  domains computed-complete with proved absence beyond (inc > cap).
- B415 dominance on [23, 110]: computed (unique-achiever assertion
  at every m).
- Lemma M: proved modulo the published symbolic chain verification
  (re-run here) + form-constancy beyond M_forms = 26, corroborated
  concretely on [1, 112].
- 11x11 empty board remains UNKNOWN; this kit does not touch
  verdicts, the n11 lane, or generated regions; check.py/build.py
  not run (no repo checkout, fast-lane convention); user's computer
  unreachable (scheduled task).

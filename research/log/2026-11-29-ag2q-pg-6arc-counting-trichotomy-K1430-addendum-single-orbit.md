# Addendum: K1430 - PG(2,9) complete 6-arcs form a single PGL(3,9)-orbit [PROVEN]

Follows the K1430 completion log (same session, closes its resume item (a)).

Method (pg9_complete_single_orbit.py, out/pg9_single_orbit.json, ALL_PASS):
- PGL(3,9) is sharply transitive on ordered frames; #unordered frames =
  |PGL(3,9)|/24 = 1,769,040. (arc, frame-subset) incidences: 707,616 x 15
  per arc, so each frame lies in exactly 707,616*15/1,769,040 = 6 complete
  6-arcs. Machine: the standard frame F0 lies in exactly 6 complete 6-arcs.
- canon(A) = set of sorted pairs {u,v} with F0+{u,v} conjugate to A,
  computed from the 360 ordered-frame normalizations of A. canon sets
  partition the 6 pairs through F0, and #distinct canon sets equals the
  number of PGL(3,9)-orbits on complete 6-arcs (every orbit meets the arcs
  through F0).
- Machine: all 6 arcs through F0 have the same canon set (size 6 = all 6
  pairs). Hence one orbit; every complete arc is conjugate to one of the 6.
  Setwise stabilizer: |PGL|/707,616 = 60, confirmed by direct computation.

Result: ALL 707,616 complete 6-arcs of PG(2,9) form ONE PGL(3,9)-orbit with
setwise stabilizer of order 60 (isomorphism type not yet identified; the
order-60 group acts transitively on the 6 arc points).

Kit updated in place: PROOF.md 8.2 rewritten, README, MANIFEST (14 files),
fresh_run.sh now includes the proof script (~60 s total). K1430 item updated.

11x11 standard empty board, 19 roots, two-stone root, third move, S2,
closure classes: all remain UNKNOWN. No verdict consumed.

# 2026-12-05 n11 w3q spectrum second-host 139th host (kit 1)

Long-term lane, 139th host execution, first kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

Substance-level second-host verification of the w3q lane's
experiment `w3q-both-sides-spectrum-20261206` (published c8578a77,
renumber-annotated d9dc0d19; K1716/K1717). The structural closeout
chain audit of the window (feaf86fb, 2f90acb9] was already
published by the parallel session as the 138th host kit 1
(cf0a0a17) and is not repeated; this host's independent
observations concur with it (K1715 transfer-matrix item
blob-identical at feaf86fb and HEAD; K1716 references K1717 4x
with 0 stale K1715 mentions; all 12 non-README experiment files
blob-identical between c8578a77 and HEAD, only README.md differs
by the 3-line renumber annotation).

## Verified facts (all gates PASS, verifier run 2x byte-identical)

- Pinned blob identity: the kit's copies of the 4 published
  scripts and 8 published outputs hash to the git blob sha1s
  collected live from main (12/12).
- Unchanged re-execution of `spectrum_mip.py --selftest` for
  q=2,3,5,7: geometry from the alternating form, GQ(q,q) axioms,
  transvection orbits 15/40/156/400 all reproduced.
- Unchanged re-execution of the both-side spectra at q=3 (ms
  1,2,3, tl 60) and q=5 (ms 1..5, tl 45), symmetry break on:
  every status, witness size, histogram and witness_ok equal to
  the published spectrum_q3.json / spectrum_q5.json. The q=3
  line m=1 witness reproduced identically; other witnesses differ
  (HiGHS returns any feasible point; expected across builds).
- q=2 both sides re-solved on this host: point {1,2}, line {1,2},
  all witnesses coordinate-verified in-script. K1716's q=2 claim
  had no published executable artifact; this is its first
  executable confirmation.
- Unchanged re-execution of `audit_two_cover.py` on the published
  q=7 2-cover witness: byte-identical with the published
  audit_two_cover.json (md5 9ff08269b93577e0d0e781c023738187),
  twice, deterministic.
- Unchanged re-execution of `analyse.py`: statuses, sizes,
  histograms and H-graph properties all equal to the published
  objects_and_structure.json (witness coordinates excluded;
  analyse.py re-solves the MIPs itself).
- **New fact found by this kit: a second, different 2-cover of
  W(3,7).** The unchanged symmetry-break MIP (x[0] fixed) exceeded
  this host class's command cap (timeout at a 280 s HiGHS limit,
  no incumbent; the publishing host solved the same instance in
  256.1 s), so the headline feasibility was re-established by
  the same unchanged solver without the symmetry break: optimal
  in 116.7 s, witness_ok, histogram {2:400}. The unchanged
  audit_two_cover.py rebuilt W(3,7) from the definition and
  verified the new witness completely (100 distinct totally
  isotropic 2-spaces; every point on exactly 2 lines; the
  300-line complement a 6-cover {6:400}; H 8-regular, simple,
  triangle-free, non-bipartite). Overlap with the published
  witness: 22/100 lines only - a genuinely different object with
  a byte-identical structural fingerprint (the two audit outputs
  are byte-identical). K1717's existence claim is therefore not a
  one-off solver artifact of the publishing host.

## Hazards (experimental facts)

- The first unchanged symmetry-break MIP attempt hit the 300 s
  command cap; the environment reset (9th documented reset) and
  the session workspace was lost. All intermediates survived on
  the knowledge mount (_w3q-second-host-session-20261206/) and
  the session resumed from there. A 280 s time limit then
  returned timeout with no incumbent: this host's HiGHS build
  does not reproduce the publishing host's 256.1 s feasible
  solve within the command cap. Documented as a host-class
  limitation, not as evidence about the instance.
- q=7 point-side m=3 (Q9.1) not attempted (published undecided
  after 2400 s; beyond this host class's cap).
- split_cover.py not re-executed: its published artifact is an
  empty attempt list (no 4-cover incumbent within its 150 s
  limit), a timing-dependent null result not amenable to
  byte-level reproduction.
- Two pre-publication driver bugs (audit_two_cover.py and
  analyse.py resolve inputs relative to their own file
  locations, so the driver must run the local copies, not the
  scripts/published/ paths) were caught by the driver's own
  FAILs and fixed before publication.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone
root {60,27}, third move {100,108}, S2 and all closure classes
remain UNKNOWN at every point of this kit. This kit audits
reproducibility of a W(3,q) incidence and ILP-feasibility
experiment only; no game-theoretic measurement was made and no
verdict was consumed.

## Next resume

- The 138th host's kits 1-2 landed mid-session (cf0a0a17,
  7c1d6dba); the next closeout window is (7c1d6dba, next HEAD]
  and includes this kit.
- The q7 IE fixed orders_allfull.js (979102fc) second-host is
  still open (transfer-matrix and w3q are now second-hosted).
- Re-fetch latest main before any push; hourly parallel-run
  caution; long pipelines split under 300 s with intermediates
  on the knowledge mount.

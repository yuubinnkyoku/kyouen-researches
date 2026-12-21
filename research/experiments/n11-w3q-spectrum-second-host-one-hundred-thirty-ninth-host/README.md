# n11 139th host kit 1 (audit-only): second-host verification of w3q-both-sides-spectrum-20261206 (K1716/K1717)

Experiment date: 2026-12-05. Long-term lane, 139th host execution, first kit
of the session. Audit-only profile identical to hosts 104-138 (no compiler
toolchain, no git binary, direct network 403, node + python3 only, GitHub via
the connector API; scipy/HiGHS via the bundled data-analysis environment).
No game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

Substance-level second-host verification of the w3q lane's experiment
`research/experiments/w3q-both-sides-spectrum-20261206` (published at
c8578a77, renumber-annotated at d9dc0d19; knowledge items K1716 and K1717).
The structural closeout chain audit of the window (feaf86fb, 2f90acb9] was
published by the parallel session as the 138th host kit 1 (cf0a0a17); this
kit does not repeat it. Independent observations on this host concur with
it: the K1715 transfer-matrix item blob is identical at feaf86fb and HEAD,
K1716 references K1717 (4 mentions, 0 stale K1715 mentions), and all 12
non-README experiment files are blob-identical between c8578a77 and HEAD
(only README.md differs, by the 3-line renumber annotation).

## What was re-executed unchanged, and results

1. `spectrum_mip.py --selftest` for q=2,3,5,7: geometry rebuilt from the
   alternating form, GQ(q,q) axioms asserted, transvection orbits
   15/40/156/400 (transitive on points and lines). All reproduced.
2. Both-side spectra re-solved with the published parameters
   (q=3: ms 1,2,3, tl 60; q=5: ms 1..5, tl 45; symmetry break on):
   every status, witness size, histogram and witness_ok equal to the
   published spectrum_q3.json / spectrum_q5.json. Witnesses themselves may
   differ across hosts (HiGHS returns any feasible point); one q=3 cell
   (line m=1) did reproduce the identical witness, the others differ.
3. q=2 both sides re-solved: point {1,2}, line {1,2}, all witnesses
   coordinate-verified. K1716's q=2 claim had no published executable
   artifact; this is its first executable confirmation.
4. `audit_two_cover.py` unchanged re-execution on the published q=7 2-cover
   witness: output byte-identical with the published audit_two_cover.json
   (md5 9ff08269b93577e0d0e781c023738187), run twice, byte-identical
   (deterministic).
5. `analyse.py` unchanged re-execution: all statuses, sizes, histograms and
   H-graph properties equal to the published objects_and_structure.json.
   Witness coordinates differ as expected (analyse.py re-solves the MIPs
   itself); the published file is the publishing host's witnesses.
6. **New result of this kit: a second, different 2-cover of W(3,7) found on
   this host.** The unchanged re-execution of the q=7 line m=2 MIP with the
   published symmetry break (x[0] fixed) exceeded this host class's 280 s
   command cap without an incumbent (the publishing host solved it in
   256.1 s); without the symmetry break the same unchanged solver found a
   feasible 2-cover in 116.7 s (status optimal, witness_ok, histogram
   {2:400}). The unchanged audit_two_cover.py rebuilt W(3,7) from the
   definition and verified the new witness completely: 100 distinct totally
   isotropic 2-spaces, every point on exactly 2 lines, the 300-line
   complement a 6-cover ({6:400}), the derived graph H 8-regular, simple,
   triangle-free and non-bipartite. The new witness overlaps the published
   one in only 22/100 lines, so it is a genuinely different object with the
   same structural fingerprint (the two audit outputs are byte-identical).
   This strengthens K1717: the 2-cover existence is not a one-off solver
   artifact of the publishing host.

## Hazards (recorded as experimental facts)

- The first attempt at the unchanged q=7 symmetry-break MIP hit the 300 s
  command cap; the environment reset (the 9th documented reset) and the
  session workspace was lost. All intermediates survived on the knowledge
  mount; the run was resumed from there. A 280 s HiGHS time limit then
  returned timeout with no incumbent: this host's HiGHS build does not
  reproduce the 256.1 s feasible solve of the publishing host within the
  command cap. The no-symmetry-break variant (documented here as a variant,
  not as the published configuration) reached a verified witness in
  116.7 s.
- The q=7 point-side m=3 run (Q9.1) was not attempted (published as
  undecided after 2400 s; far beyond this host class's command cap).
- split_cover.py was not re-executed: its published artifact records an
  empty attempt list (no 4-cover incumbent within its 150 s limit), a
  timing-dependent null result not amenable to byte-level reproduction.

## Files

| Path | Role |
|---|---|
| `scripts/verify-w3q-spectrum-second-host-one-hundred-thirty-ninth-host.py` | offline verification driver (checks [0]-[8], negative controls) |
| `scripts/published/` | byte-identical copies of the 4 published experiment scripts (git blob sha1 pinned in the driver) |
| `output/published/` | the 8 published output artifacts (git blob sha1 pinned in the driver) |
| `output/rerun/` | this host's re-execution artifacts (logs, spectra, the new witness, its audit, the timeout record) |
| `output/second-host-verification.txt` | the driver's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
. /home/user/skills/data-analysis/python/library/activate.sh && \
  python3 scripts/verify-w3q-spectrum-second-host-one-hundred-thirty-ninth-host.py
```

The driver re-executes the light unchanged pipeline (selftests, q=2,3,5
spectra, both 2-cover audits, analyse.py) in under a minute and re-checks
every recorded artifact; the two heavy MIP runs are evidenced by their
recorded logs and witnesses, both of which the driver re-verifies from
coordinates.

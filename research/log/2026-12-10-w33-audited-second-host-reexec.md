# w33 audited-state second-host re-execution (0410z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/w33-maxcap-homology-manifold-audited-second-host-reexec-0410z-20261210/`.

## What was re-executed

The **audited state** (commit 6e418141) of the w33 max-cap
homology-manifold kit `w33-maxcap-homology-manifold-20261210`
(K2033/K2034): the gate-document correction 940 -> 1,030 failing
faces (the 940 was a true subset plus 90 purity-violation facets, i.e.
the full downward closure of the 90 trapped maximal 4-caps), the added
TestLinksArtifact (which re-derives the whole payload and fails on file
or digest drift; the audit recorded that a corrupted links.json
previously passed 32/32), the size-resolved link f-vector tables, and
the recomputed artifact.

## How

Second host (sandbox host 2, non-mount, python 3.12.14).
Zero-transcription staging: 15/15 files match the published git blob
SHA-1 (5 kit + 9-module import chain + round-66 Betti-gate artifact).
Disclosures: the sandbox restarted mid-session (503 on the remote
runner) and wiped earlier local staging; everything for this re-exec
was fetched fresh after the restart. The first test run was 31/32 with
one FileNotFoundError (round-66 artifact not yet staged); after
staging the artifact (git blob MATCH) the suite ran 32/32 x2. No
checker or test modified.

## Result

- run.py x1 and run.py --write x2: exit 0, ~20 s each, stderr empty;
  stdout byte-identical between the --write runs.
- written links.json run1 == run2 == published, byte-identical
  (sha256 8ba562fa...).
- test_links x2: 32/32 OK, byte-identical except the wall-clock line;
  TestLinksArtifact green on this host.
- Reproduced: M(W(3,3)) 39,964 links all spheres (closed orientable
  mod 2 homology 6-manifold, cohomology of CP^3); delta 40,054 faces
  with 1,030 failing links = downward closure of the 90 trapped
  maximal 4-caps (40/540/360/90 by size); M = delta minus the 90 caps;
  pd(M)=True only for W(3,3); Betti gate vs round-66 artifact OK on
  all eight complexes.

## Epistemic status

No claims changed. This kit supersedes the pre-audit re-exec (60339263)
as the current second-host verification of the w33 kit; the earlier kit
remains a valid record of the state it pinned. **11x11 remains
UNKNOWN**; verdicts not consumed. check.py/build.py not run (no repo
checkout on this host; mount unreachable; disclosed per convention).

## Lane context

s11 e-series second-host re-exec backlog complete as of 03:56Z
(e3-e12). The 11426 reclaim completion kit (b735ab3f lane) had not
landed on main as of 04:06Z; the cross-read protocol R1-R9 instruments
will be re-staged from the published ADDENDUM kit when it lands (the
local pre-staging was wiped by the environment restart; all pins are
published on main).

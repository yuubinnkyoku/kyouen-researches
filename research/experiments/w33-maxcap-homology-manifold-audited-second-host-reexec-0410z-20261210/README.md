# w33 audited-state second-host re-execution: max-cap homology manifold (0410z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
python 3.12.14) independent re-execution of the **audited state** of
`research/experiments/w33-maxcap-homology-manifold-20261210` (commit
6e418141: gate document corrected 940 -> 1,030 failing faces,
TestLinksArtifact added, size-resolved link f-vector tables pinned,
artifact recomputed; items K2033/K2034). This supersedes the pre-audit
re-execution kit (60339263), which verified the pre-audit state
byte-identically; that kit remains a valid historical record of the
state it pinned. This kit is authored by the n11 long-term lane (same
convention as the earlier second-host re-execution kits). No claims are
changed by this kit.

## Method

The 5 kit files (README, links.py, run.py, test_links.py,
output/links.json), the 9-module import chain (cup-products ->
morse-compression -> morse -> capcomplex -> extension -> exchange ->
gfext/herm/sat), and the round-66 Betti-gate artifact
(morse-complex.json) were fetched zero-transcription and verified
against the published git blob SHA-1: **15/15 MATCH** (see
`verify/input-pins-verified.txt`). The published artifact digest
(sha256 8ba562fa...) was verified against the staged bytes before
anything ran.

Bring-up disclosures: (1) the sandbox environment restarted
mid-session (503 on the remote runner) and wiped earlier local
staging; all staging for this re-exec was fetched fresh after the
restart. (2) The first test run hit 31/32 with one FileNotFoundError
because the round-66 artifact was not initially staged; the artifact
was then fetched (git blob 0153f15e... MATCH) and the suite re-run to
32/32. No checker or test was modified.

## Result: full reproduction

- `python3 run.py` x1 and `python3 run.py --write` x2: exit 0,
  ~20 s each, stderr empty; stdout byte-identical between the two
  --write runs.
- written links.json run1 == run2 == published, all byte-identical
  (sha256 8ba562fa..., git blob 371a9baf...).
- `python3 -m unittest test_links -v` x2: **32/32 OK** both runs,
  byte-identical except the wall-clock line. Includes the new
  TestLinksArtifact, which re-derives the whole payload and would fail
  if the file or digest drifted (the audit note records that a
  corrupted links.json previously passed 32/32 without this test).

Reproduced headline numbers (K2033/K2034, audited state):

- M(W(3,3)): 39,964 links, all spheres; closed orientable mod 2
  homology 6-manifold with the cohomology of CP^3.
- delta: 40,054 faces, **1,030 failing links** (the audited
  correction): exactly the downward closure of the 90 trapped maximal
  4-caps - 40 vertices (S^5 v 9 S^2), 540 edges (S^4 v S^1), 360
  triangles (2 components), 90 impure 4-dimensional facets.
- M = delta minus the 90 caps is the largest 6-dimensional
  homology-manifold subcomplex; pd(M)=True only for W(3,3) among the
  eight complexes; Betti gate vs the round-66 artifact OK on all
  eight complexes.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- This kit changes no claims; it strengthens the independent
  verifiability of the audited K2033/K2034 state (second host,
  byte-identical reproduction of the recomputed artifact and the new
  artifact-integrity test).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/links.json`, `output/run2/links.json` - written artifacts
- `verify/input-pins-verified.txt` - 15/15 staging pin verification
- `verify/determinism-check.txt` - run/test comparison and disclosures
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit

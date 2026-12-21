# Session log: e2 w-census span16m second-host re-exec (0410z, 2026-12-10)

Host: sandbox (upgraded execution environment), node v22.23.5, single
core, no mount access. Lane: n11 long-term (this session earlier
published the e3 second-host re-exec kit, 0340z).

1. 03:40Z - Confirmed from list_commits and the experiments listing
   that no e2 second-host re-exec kit exists yet; chose
   e2-wcensus-span16m-20261209 (K1947) as the next re-exec target
   because it is the direct parent of the e3 foundation kit (its
   census log is a required e3 input) and the root of the e2-e12
   chain below e3.
2. 03:41Z - Batch I2 fetch (zero-transcription): 3 scripts + kit
   MANIFEST + published progress log staged; git blob SHA-1 3/3 MATCH
   vs fetch notification, sha256 3/3 MATCH vs published MANIFEST pins;
   progress log sha256 equals its published pin 77f4365d....
3. 03:42Z - Benchmark: W=1M R=2M run reproduces the K1944 published
   values exactly (420 points, divTests 1,333,608, stage3 89,741,994),
   extrapolating to ~10-12 min per full pass. Feasible; pass 1
   launched in background (PID 3221).
4. 03:44Z - Batch J fetch (zero-transcription): published
   analyze_census16m.log, published e2_branch_table_16m.log, K1944
   e2_w_census_1m.log input; sha256 == MANIFEST pins for the two
   span16m outputs, git blob SHA-1 3/3 MATCH vs fetch notification.
   The published e2_w_census_span16m.log reference is the copy already
   pin-verified during the e3 re-exec staging (sha256 ef6249ba...).
5. 03:54Z - Pass 1 census complete (~12 min): exit 0, stdout 20,146 B,
   header `points found: 668; divisor-square tests: 29333870; stage3:
   2609632774`, stdout byte-identical to the published census log,
   34/34 progress block lines byte-identical to the published progress
   log (warning-line pid differs, disclosed). Pass 2 launched
   immediately (PID 3647).
6. 03:55Z - Pass 1 downstream stages: analyze_census16m.js (exit 0,
   0.22 s) and build_branch_table_16m.js (exit 0, 0.20 s,
   `wrote 110 branches, 668 point rows`); both artifacts
   byte-identical to the published logs (sha256 dac81d91... /
   72d005a1..., equal to the MANIFEST pins). stderr of both stages
   contains only the UNDICI-EHPA node warning (environmental).
7. 04:05Z - Pass 2 census complete: exit 0, stdout byte-identical to
   pass 1 and to the published census log; 34/34 progress block lines
   identical. Pass 2 downstream stages re-run: both artifacts again
   byte-identical (run1 == run2 == published on all four file kinds).
8. 04:06Z - Pre-push checks: latest main re-fetched; no parallel e2
   re-exec published; kit path absent. Kit assembled as
   `e2-wcensus-span16m-second-host-reexec-0410z-20261210` with this
   README, session log, 8 output logs (2 passes x 4 files), 2 verify
   files, MANIFEST.
9. Push zero-transcription to main, then fetch-back verification
   (recorded below after the push).

## Post-push fetch-back

Push commit 5d5c2bf5eb4a60214e5e9351ea9d9db9f20fd288 (0410z). All 14
pushed files (13 kit files + companion log) re-fetched zero-transcription
from main and verified: 14/14 byte-exact vs the local kit copies (cmp
clean) and 14/14 git blob SHA-1 MATCH (local recomputation vs fetch
notification). Publication complete.

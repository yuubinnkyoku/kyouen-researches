# 2026-12-05 n11 120th host kit 4: second-host verification of the 118th kit 6 (RNG-algorithm robustness)

120th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements.

## What was done

Second-host verification of the 118th host's kit 6 (namespace
n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host,
commit d993d032), which gave the 117th kit 6 publication its
second-host treatment.

- Input integrity: the 118th kit 6's five published files plus
  the 46 git blob sha1 entries its script embeds are
  git-blob-sha1-exact at the repo root (51/51 pins; 43 unique
  blobs among the 46); the published script md5 21ab265a... (919
  lines) and output md5 616bac18... (49 lines) recount exactly.
- Unchanged re-execution: the published script re-run twice,
  launched as concurrent read-only subprocesses, exits 0 both
  times; both runs byte-identical to the published output and to
  each other. Each run internally re-executes the 117th kit-6
  script twice (cascade: 116th x4, 115th x8, 114th x16, 113th
  x32, 112th kit-1 x64 per run, all byte-identical). The 118th
  kit 6 script thereby re-executed on a second host, the 117th
  on a third, the 116th on a fourth, the 115th on a fifth, the
  114th on a sixth, the 113th on a seventh, the 112th kit-1 on
  an eighth and the 111th estimator on a ninth host.
- Prose-vs-data: 46 blob entries / 43 unique, CAP 15000000, all
  13 chain md5 claims (6 full 32-char constants for the
  117th/116th/115th script+output, 7 8-char prefixes for the
  114th/113th/111st script+output and the 112th output) match
  this host's recomputation; the 40-line claim on the 117th
  output is exact; all audited prose phrases are found in its
  published bytes.
- Published-text cross-claims: every md5 prefix the 118th's
  published output asserts about the chain files (13 prefixes in
  its [0] line) matches this host's recomputation, the full
  117th-output md5 appears in its [1] line, and the 46/46 exact
  / 43 unique blobs / FAILURES: 0 / 49-line shape all recount
  from its published bytes.
- Negative controls A-E all fire (tampered pin blob, tampered
  output byte, tampered BLOBS entry, tampered chain md5
  constant); no-op replace guards.

FAILURES: 0; two consecutive runs byte-identical.
Script md5 cb5ee23b5f427c2a29626af9f65e7cce (338 lines), output
md5 9258e15dd0421236e35c9243814898b9 (63 lines).

## Operational notes

Full workspace reset mid-session (mirror, templates and one
already-completed run lost). The mirror was rebuilt byte-exact
from the connector (64 files; 46/46 embedded blob sha1s
re-verified) and the kit script reconstructed byte-identical;
the pre-reset run and two post-reset runs are all byte-identical
(md5 9258e15d...), so determinism holds across the reset. An
earlier foreground attempt hit the 300 s bash cap and its
timeout kill left the two 118th re-execution subprocesses
running as orphans (timeout kills only the direct child),
distorting later timings until they finished. On this 1-core
profile, long re-executions must be launched detached and
polled, and orphan processes checked before any timing claim.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits published arithmetic and
verification-chain integrity only; no measurement was made.

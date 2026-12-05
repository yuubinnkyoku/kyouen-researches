# n11 120th host (audit-only), kit 4: second-host verification of the 118th kit 6 (RNG-algorithm robustness second-host verification)

Experiment date: 2026-12-05. Long-term lane, 120th host execution,
fourth kit of the session. Profile identical to hosts 104-119:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

Independent second-host verification of the 118th host's kit 6
(namespace
`n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host`,
commit d993d032), which gave the 117th kit 6 publication its
second-host treatment (46 blob pins, unchanged re-execution x2, a
sixteenth structural variant re-deriving every deterministic
number, eleven published-text controls and three new exact
layers). This kit re-verifies that kit's published bytes, its
re-execution determinism, its embedded self-claims, and audits
its published prose against its own machine layer.

## Layers

- **[0] Input integrity**: the 118th kit 6's five published files
  (script, output, audit-logs, README, session log) and the 46
  git blob sha1 entries its script embeds are
  git-blob-sha1-exact at the repo root (51/51 pins, fetched
  byte-exact via the connector; the 46 entries carry 43 unique
  blobs); the published script md5 `21ab265a...` (919 lines) and
  output md5 `616bac18...` (49 lines) also recount exactly.
- **[1] Unchanged re-execution**: the published 118th kit 6
  script re-run twice, launched as concurrent read-only
  subprocesses (every cascade script is read-only; outputs are
  captured via pipes, so determinism is unaffected), exits 0
  both times; both runs are byte-identical to the published
  output and to each other. Each run internally re-executes the
  117th kit-6 script twice, so the cascade re-runs the 116th
  kit-6 4 more times, the 115th 8 more, the 114th 16 more, the
  113th 32 more and the 112th kit-1 64 more per run, all
  byte-identical. The 118th kit 6 script thereby re-executed on
  a second host, the 117th on a third, the 116th on a fourth,
  the 115th on a fifth, the 114th on a sixth, the 113th on a
  seventh, the 112th kit-1 on an eighth and the 111th estimator
  on a ninth host.
- **[2] Prose-vs-data**: the 118th kit 6's embedded self-claims
  recount exactly from its published script bytes: 46 blob
  entries / 43 unique, CAP 15000000, and all 13 chain md5 claims
  (full 32-char constants for the 117th/116th/115th
  script+output, 8-char prefixes for the 114th/113th/111st
  script+output and the 112th output) match this host's
  recomputation, with the 40-line claim on the 117th output
  exact; all audited prose phrases are found in its published
  bytes.
- **[3] Published-text cross-claims**: every md5 prefix the
  118th's published output asserts about the chain files (13
  prefixes in its [0] line) matches this host's recomputation,
  the full 117th-output md5 appears in its [1] line, and the
  46/46 exact / 43 unique blobs / FAILURES: 0 / 49-line shape
  all recount from its published bytes.
- **[4] Negative controls**: a tampered pin blob, a tampered
  published-output byte, a tampered BLOBS entry and a tampered
  chain md5 constant are all detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~6.5 min per run on this host, dominated by the two unchanged
118th re-executions; the sandbox CPU quota is 1 core, so the
concurrent pair costs ~2 x 162 s of CPU).

## Provenance note

This host's execution environment suffered a full workspace
reset mid-session (the repo mirror, kit templates and one
already-completed run were lost). The mirror was rebuilt
byte-exact from the connector (64 files; all 46 embedded blob
sha1s re-verified 46/46) and the kit script was reconstructed
byte-identical (md5 `cb5ee23b...`). The completed pre-reset run
and two post-reset runs are all byte-identical (output md5
`9258e15d...`), so determinism holds across the reset. An
earlier foreground attempt hit the 300 s bash cap; `timeout`
kills only the direct child, so its two 118th re-execution
subprocesses kept running as orphans and distorted later
timings until they finished. Long re-executions on this profile
must be launched detached and polled, and orphan processes
checked before any timing claim.

## Verdict-neutral statement

This kit verifies published arithmetic and verification-chain
integrity only; the RNG-robustness results verified here qualify
the published planning predictions (battery q95, total CI) and
are not evidence about any verdict. No measurement was made. The
11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `9258e15dd0421236e35c9243814898b9`, 63 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The closeout window containing this kit remains unaudited until
the next closeout chain audit. The 8-char-prefix chain constants
for the 114th/113th/111st/112th files are weaker pins than full
md5s (collision risk is negligible for accident, non-zero for
adversarial tampering of exactly those files; the deeper chain is
additionally protected by the cascade re-execution, which is
byte-identical only if the underlying bytes are unchanged). The
1-core CPU quota and the 300 s bash cap make any future
re-execution of this kit's script require detached execution;
the orphan-process lesson above must be applied.

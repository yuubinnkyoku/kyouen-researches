# Session log: round-64 dual second-host re-execution (0330z, 2026-12-10)

- Session: n11 long-term lane repo-side hourly run, sandbox host
  (distinct from the round-64 author host and from the hosts of the
  e10/e11/e12/cup-products/morse re-executions). Mount unreachable;
  no repo checkout (check.py/build.py not run, disclosed per
  convention).
- 03:16Z re-orientation: latest main 586a84e5 (the parallel session's
  e12 second-host re-exec, published 03:20:16Z while THIS session was
  mid-way through its own independent e12 re-execution - run1/run2
  had just completed byte-identically to the published e12 logs on
  this host as well). Per the non-duplicate protocol the concurrent
  e12 reproduction was NOT published as a kit; the round-64 dual kit
  was selected instead from the standing cap-complex re-exec backlog
  (remaining items after round-66/67/68: round-64 dual, round-65
  morse).
- 03:2xZ staging: dependency closure determined by import-line
  inspection (dual -> capchar -> {algebra -> {exchange ->
  gfext/herm/sat, unitary}, capcomplex -> extension -> exchange});
  15 files fetched zero-transcription (pad-forced tool-result save,
  jq byte-exact extraction, git blob SHA-1 gate), 15/15 MATCH.
  One fetch batch below the 100 KB auto-save threshold was discarded
  and re-fetched with a larger pad rather than transcribed through
  context (zero-transcription discipline).
- `python3 dualrun.py` pass 1: exit 0, 43.5 s, stderr empty, artifact
  sha256 a84a5f39... == published pin, stdout == published run.log.
  Pass 2: exit 0, 44.0 s, byte-identical artifact and stdout.
- `python3 -m unittest test_dual` x2: 14/14 OK, exit 0, only the
  wall-clock summary line differs.
- Findings against the source kit: none. The artifact, the stdout
  transcript, all in-run gates and all 14 tests reproduce exactly.
- Publication: kit assembled, MANIFEST-sha256 computed from the exact
  bytes pushed, latest main re-fetched before push (path availability +
  duplicate check), push via file read -> push_files (zero
  transcription), post-push fetch-back verification.
- 11x11 UNKNOWN; verdicts not consumed; WIN/LOSS rulings remain with
  the chain owner only.

# Session log: round-65 morse second-host re-execution (0335z, 2026-12-10)

- Session: n11 long-term lane repo-side hourly run, sandbox host
  (distinct from the round-65 author host and from the hosts of the
  e10/e11/e12/cup-products/morse-compression/dual re-executions).
  Mount unreachable; no repo checkout (check.py/build.py not run,
  disclosed per convention).
- 03:26Z: this session published the round-64 dual second-host re-exec
  (7d28adef). With round-66 (morse-compression, 8716bd81), round-67
  (cup-products, ab2b096b), round-68 (max-cap homology-manifold,
  60339263) and round-64 all re-executed, round-65 morse was the last
  item of the standing cap-complex re-exec backlog.
- 03:29Z re-orientation: main HEAD still 7d28adef; no parallel session
  had published a morse re-exec (path availability + duplicate check via
  list_commits and the experiment directory listing).
- 03:29Z staging: dependency closure determined by import-line
  inspection (morse -> capcomplex -> extension -> exchange ->
  gfext/herm/sat); 5 kit files fetched zero-transcription (pad-forced
  tool-result save, jq byte-exact extraction, git blob SHA-1 gate),
  5/5 MATCH; the 6 dependency files were already staged and pinned in
  the same sibling layout by this session's dual re-exec earlier in the
  hour and were re-verified from disk (6/6 MATCH, same SHAs).
- `python3 run.py --write` pass 1: exit 0, ~16.5 s, stderr empty,
  artifact sha256 cb8d8787... == published pin. Pass 2: exit 0,
  ~16.8 s, byte-identical artifact and stdout. morse.py seeds every
  random.Random explicitly, so cross-host byte-identity is expected.
- `python3 -m unittest test_morse` x2: 31/31 OK, exit 0, only the
  wall-clock summary line differs.
- Findings against the source kit: none. The artifact, the stdout
  transcript, all in-run gates (validate/acyclic/Morse inequalities/
  Euler/wedge_condition) and all 31 tests reproduce exactly.
- Publication: kit assembled, MANIFEST-sha256 computed from the exact
  bytes pushed, latest main re-fetched before push (path availability +
  duplicate check), push via file read -> push_files (zero
  transcription), post-push fetch-back verification.
- 11x11 UNKNOWN; verdicts not consumed; WIN/LOSS rulings remain with
  the chain owner only.

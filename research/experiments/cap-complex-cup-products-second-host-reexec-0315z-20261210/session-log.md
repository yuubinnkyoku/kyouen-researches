# Session log: round-67 cup-products second-host re-execution (0315z, 2026-12-10)

- Same session as the w33 (round-68) second-host re-execution (kit
  published as 60339263). After that kit's publication, the same staged
  dependency chain (rounds 61-66) was reused to re-execute the round-67
  kit itself, in its final audited state at main b735ab3f (last
  kit-affecting commit 4225fb79, 00:54Z).
- 03:1xZ staging: 5 additional files fetched zero-transcription
  (run.py, bockstein.py, test_cohomology.py, both published artifacts),
  plus the round-67 README fetched afterwards for the pin record;
  16/16 git blob SHA-1 MATCH (verify/staging-pins.txt).
- `python3 run.py --write` pass 1: exit 0, 70.0 s, all in-run gates
  pass, artifact sha256 fceafe14... == published pin. Pass 2: exit 0,
  same artifact byte-identically; stdout differs only in the wall-clock
  figure on the H(3,4)/delta line.
- `python3 bockstein.py --write` x2: exit 0, written bockstein.json
  byte-identical to published (sha256 464a855a...); stdout differs only
  in the "done in 6s/5s" line.
- `python3 -m unittest test_cohomology` x2 + 1 verbose: 36/36 OK,
  exit 0, only the wall-clock summary line differs between passes.
- Findings against the source kit: none. Both artifacts, all gates and
  all 36 tests reproduce exactly in the post-audit state.
- Publication: kit assembled, MANIFEST-sha256 computed from the exact
  bytes pushed, latest main re-fetched before push (path availability +
  duplicate check), push via file read -> push_files (zero
  transcription), post-push fetch-back sha256 verification.
- Environment: sandbox host 2, python 3.12.14, no repo checkout
  (check.py/build.py not run, disclosed per convention), mount
  unreachable. 11x11 UNKNOWN; verdicts not consumed.

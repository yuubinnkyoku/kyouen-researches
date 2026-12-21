# session log — audit-18 (209th host), 2026-12-07

- 17:16Z: session start; latest main fetched (71dae0bd HEAD at the
  time), AGENTS.md / knowledge README re-read, lanes checked.
- 17:18-17:32Z: class-11641 and class-16686 lane relaunches after
  platform reset waves (recorded in the lane READMEs, not here).
- ~17:3xZ: audit-18 window fixed at (2a6e821a, 71dae0bd], 59 commits.
  Phase A: 59 get_commit captures (stats + per-file lists) saved
  resume-safe, oldest-first; missing stats normalized to 0
  (0 raw-null in this window).
- Census prep: 672-entry worklist (622 added + 44 modified +
  6 removed; the removed 6 fetched at in-window adding commit
  312de169 with `removed-at-<sha8>` notes), 84 batches of 8.
- JS SHA-1 self-test: pure-JS SHA-1 + UTF-8 byte counter +
  python-splitlines-compatible lineCount, 8/8 python-hashlib test
  vectors PASS (2 bugs fixed: unsigned w[t], ROTLEFT order in round
  fn). Banner SHA confirmed = git blob sha1 via directory-listing
  cross-check.
- Census: 84 batches fetched with commit-sha pinning, ~4 s/batch,
  16 MiB memory limit enforced 3 batches per run_typescript call;
  one call lost to a typo'd placeholder (ReferenceError, no side
  effects, rerun clean). All 84 batches problems=0.
- 18:0xZ: aggregation — 672/672 worklist cross-check mismatches 0,
  census sha exact 672/672, added lines==additions 622/622,
  bytes total 3,421,904, addsSum 59,899 / delsSum 732, per-commit
  sums 59/59.
- Driver: 33 gates; first run caught a coverage-gate design gap
  (removed paths fetched at the adding commit do not key-match the
  removing commit's file list) — gate 7.1 rewritten to match removed
  paths via the `removed-at` note; clean run 33/33 PASS rc=0.
- Tamper controls T1-T5 all rc=1 with expected gate sets.
- ~18:10Z: kit assembled; ordinal re-checked against live main
  immediately before push (see log entry).

Epistemic state at every point: 11x11 empty board and all roots
UNKNOWN; no verdict consumed; no measurement made.

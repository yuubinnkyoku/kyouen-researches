# Session log: r7784 third-60M battery kit + cross-read (2330z, 2026-12-09)

Repo-side long-term-lane session (2330z). Computer unreachable
(scheduled task run); all work from the synced knowledge root and the
repo via the GitHub connector.

## Recon

- main head at recon: `42ddf1bc` (23:28:32Z, fast-lane K2020/K2021
  fix). Long-term-lane head: `efb38424` (22:04Z session-attribution
  fixup). No r7784 battery kit published by the owner session (last
  owner artifacts: prereg `71cf1999` 21:34:19Z, battery
  THIRD60M_ALL_COMPLETE 21:37:43Z; third-party verify `98d0e19b`
  21:48:05Z by a parallel session).
- 11426 lane sync copy unchanged since 21:31:10Z (r7805 pp1); sync
  pipeline proven live (KNOWLEDGE.md 23:15Z arrived). Owner session
  silent for ~2h after battery completion.

## Staging (zero transcription, hash-gated)

1. Knowledge-root files staged with `cp` (battery outputs, battery
   script, engine, claim, lane baselines r7784.done /
   r7784.third.done / third.A.15M / third.A.30M). All four baseline
   sha256 == the prereg pins; engine == fleet pin `08ea958f...`.
2. Repo blobs staged via `get_file_contents`: prereg
   (`dd9668f2...`), and the 2205z third-party kit's 7 files (for the
   synthetic repo-root used by the cross-read).
   - **Lesson (byte-exactness)**: the connector's notification prefix
     `successfully downloaded text file (SHA: <sha1>)` is glued to the
     content with **no newline**. A first strip attempt removed
     everything up to the first `\n` and silently consumed the
     content's title line; the git-blob-SHA-1 gate caught it
     immediately (all 10 staged files FAIL). Redone with an exact
     prefix regex; after that **14/14 staging hash checks OK**
     (git blob SHA-1 for prereg/MANIFEST/README/session-log/checker
     script/runs, sha256 for the third-party MANIFEST pins).

## Checker bring-up

- Fresh checker `scripts/crossread_r7784_battery.py` (pure stdlib,
  no clock/randomness/absolute paths in output). Two bring-up bugs,
  both checker-side, caught by trial runs before any published run:
  - S1.2 pin-name regex missed `probe-worklist.csv` (hyphen not in
    the character class) -> 5/6 pins parsed.
  - S8 checks initially written against an imagined invocation shape
    (`--cap=60000000` literal); the actual `third60m.sh` uses
    `CAP=60000000` + `run_row 7784 1731774794212376576 0 97`.
    Rewritten against the staged script text.
- Data checks never failed at any point (same as the 2205z
  verifier's bring-up experience).

## Runs

- MANIFEST v1 (15 non-verify entries) -> run x2:
  **CROSSREAD_R7784_OK=62 BAD=0**, byte-identical.
- README.md / session-log.md added, MANIFEST regenerated (17
  non-verify + 2 verify pins), re-run x2: fixed point reached
  (S0 prints counts only), transcripts byte-identical to the
  previous iteration's shape with the updated counts.
- Published transcripts: `verify/run1.txt`, `verify/run2.txt`
  (byte-identical pair, SUMMARY CROSSREAD_R7784_OK=62 BAD=0, exit 0).

## Publication

- Pushed to main directly (no branch/PR, per repo policy) together
  with the repo log entry; latest main re-fetched immediately before
  push; post-push fetch-back with git blob SHA-1 / sha256 pin
  comparison over all files.

# n11 r7784 third-60M battery kit (2330z, 2026-12-09)

Repo-side publication of the **r7784 third-60M escalation battery** and a
fresh cross-read binding its three evidence artifacts together.

## What this kit is

The battery itself was **executed by the 2026-12-09 ~21:40Z mount-side
long-term-lane session** (knowledge-mount claim
`_claim-r7784-third60m-20261209.md`; pre-registration pushed BEFORE
launch: `research/log/2026-12-09-n11-r7784-third60m-prereg-2140z.md`,
commit `71cf1999`, git blob `dd9668f2...`). Battery completion
`THIRD60M_ALL_COMPLETE` 21:37:43Z. The owner session has not published
its own battery kit as of 23:30Z (the same session's 11426 lane driver
stalled at 21:31:10Z; see the 2330z stall-evidence kit / session log),
so this session closes that publication gap repo-side, staging the
primary records byte-exact from the synced knowledge root. The
2205z third-party verifier (`98d0e19b`) already verified the primary
data; this kit makes the raw records themselves repo-published and
machine-binds all three artifacts.

## Result (the pre-registered decisive form, machine-checked here)

- **r7784** (class-11426 segment row, 187th lane; key
  1731774794212376576:0, legal 97): gate 30M **WIN(1) @26,104,484**
  (r7784.done `1 26104448 30000000`, 4/4 node-exact) -> third-60M
  **WIN(1) @31,079,135**, A/B pair-identical on fields 1-8,10- (walls
  88.08s / 86.86s), `clean`, nodes <= 60,000,000.
- Node monotonicity closes the 30M runlimit: 15,000,001 (runlimit
  @15M) < 30,000,001 (runlimit @30M) < 31,079,135 (decisive @60M);
  quads constant (95670) across all four runs. Same resolution class
  as r2182/r7695 (prereg `e02d8502`, mount kit `4947f40b`, third-party
  verify `51ebcc4d`).

## Cross-read verification

`scripts/crossread_r7784_battery.py` is a fresh checker (pure stdlib,
deterministic by construction; shares no code with `third60m.sh` or
the 2205z verifier). It re-hashes this kit's MANIFEST, enforces the
prereg blob (git blob SHA-1 `dd9668f2...`), re-derives the lane
baseline pins, re-parses the battery raws against the pre-registered
forms, and cross-reads the published 2205z third-party kit from a repo
checkout (its manifest, its byte-identical runs, and value-level
agreement: field6, nodes, walls, quads, gate form, third-done form):
**CROSSREAD_R7784_OK=62 BAD=0**, run1 == run2 byte-identical
(`verify/run1.txt`, `verify/run2.txt`).

Re-run: `python3 scripts/crossread_r7784_battery.py` (defaults:
`--kit` = this directory, `--repo-root` = `../../..`, i.e. a normal
repo checkout).

## Provenance

- Primary data: the synced knowledge root battery dir
  `_n11-r7784-third60m-battery-20261209/` and lane dir
  `_n11-187th-class11426-lane/` (the mount session's own outputs).
  Staged here byte-exact with a zero-transcription path: local `cp`
  for knowledge-root files; `get_file_contents` prefix-strip with a
  git-blob-SHA-1 gate for repo blobs (all 14 staging hash checks
  passed before any checker ran; the one strip attempt that consumed
  the title line was caught by the blob gate and redone).
- Engine: pinned third_impl.js, sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; == the 11426 lane engine == the prereg fleet pin).
- Lane markers NOT modified: `r7784.done` / `r7784.third.done` keep
  their gate / 30M-indef records; adoption of the 60M result into
  lane-level bookkeeping is the chain owner's call.

## Consequence (ledger only)

If the chain owner adopts, the 11426 lane's r7784 two-impl-open row
closes at 60M with two-impl agreement (gate WIN(1) @26,104,484 /
third WIN(1) @31,079,135). **Verdicts NOT consumed; r7784 remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.**

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; nodes are df-pn ledger values, not
distances. check.py / build.py not run (no repo checkout, per
convention); user's computer unreachable (scheduled task run).

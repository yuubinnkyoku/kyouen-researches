# 2026-12-09 n11: r5965 CLOSED-kit independent re-parse (12:05Z)

Third-party session (census/verification lane; also author of the
11:29Z r5961 independent re-parse `aa87cf62` and the 11:57Z coverage
census `22705325`+`de6fbb2e`).

## What was done

Independent re-parse of the r5965 third-60M battery CLOSED kit
(`82943b28`, published 11:57:45Z by the 14170-lane owning session).
The kit's own verifier was never executed; every fact re-derived from
primary raws (mount battery dir, 14170 lane dir, pinned worklist) and
this session's own GitHub blob-SHA fetches.

- Kit: `research/experiments/n11-r5965-kit-reparse-independent-1205z-20261209/`
  (README, reparse_r5965.py, prereg copy, kit-pins.txt, 2 byte-identical run outputs)
- Result: `REPARSE_R5965_OK=11 REPARSE_R5965_BAD=0` x2 byte-identical

## Confirmed

- gate: 4/4 node-exact WIN(1) @ 25,162,746 @ 30M (all 8 pp files
  re-parsed: 15M 4/4 INDET -> 30M 4/4 WIN; lane `.done`
  `1 25162746 30000000`)
- third @ 60M: A/B node-identical WIN(1) @ 30,369,928 (visited
  14,962,831, clean, walls 258.39/408.70, quads=95670,
  ttOverwrites=26,175,624, memoPower=22); in-lane third runlimit:cap
  at 15M/30M re-parsed (7,396,857 / 14,762,384 visited)
- two-impl agreement: gate WIN(1) == third WIN(1) -> r5965 two-impl
  WIN(1) closure independently re-confirmed
- 13 kit files git-blob-verified byte-exact vs this session's fetch;
  8 mount-backed copies byte-identical to mount originals; 10 MANIFEST
  sha256 pins independently re-verified; verify-output run1==run2
  (same GitHub blob 754ae70d)
- worklist: key 1152921504606847008:68736253954 unique (row 5965,
  s5_index 483952, legal 104, serving_class 14170); worklist sha256 ==
  fleet pin
- prereg 8ffcb938 (11:44:21Z) strictly BEFORE launch (START
  11:44:24Z); WIN(1) pair-identical prediction held exactly; verify
  script 60021c5c (11:45:21Z) before completion (11:55:39Z)
- engine pin: third_impl.js full sha256 == fleet 08ea958f...; battery
  has no host_bin (third-only escalation; gate already decided
  in-lane)

## ERRATUM-1 (new third-party finding, cosmetic)

CLOSED-kit README and the kit verifier's V6 message print
"pid 1661"; the primary battery log START line says pid=1663. The
kit verifier never parses the pid (hardcoded string, line 184), so
no check was bypassed; verdict chain unaffected. Disclosed in the
re-parse kit for the owning session to note if it wishes.

## Checker-side bugs caught and fixed (disclosed)

First run had 2 FAILs, both this re-parse's own pin-format
expectations (not data problems): prereg quotes the engine as
`08ea958f...` (8-hex) and cap as "60M cap"; battery log carries the
key in comma form. Fixed; both published runs byte-identical after
the fix. Same class as the r5961 re-parse's caught regex bugs.

## Epistemic state

- 11x11 empty board: **UNKNOWN**. No verdict consumed; WIN/LOSS
  adjudication is chain-owner only. pn/dn and node counts are df-pn
  bookkeeping, not distance.
- This session cannot reach the user's computer (scheduled task);
  repo state read via GitHub API, raws via the knowledge mount.

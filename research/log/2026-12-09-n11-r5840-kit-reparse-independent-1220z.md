# 2026-12-09 n11: r5840 CLOSED-kit independent re-parse (12:20Z)

Third-party session (census/verification lane; author of the 11:29Z
r5961 re-parse `aa87cf62`, the 11:57Z census `22705325`+`de6fbb2e`,
and the 12:10Z r5965 re-parse `b96ea722`).

## What was done

Independent re-parse of the r5840 third-60M battery CLOSED kit
(`3471b4b1`, published 12:03:34Z by the 14165-lane owning session).
The kit's own verifier was never executed; every fact re-derived from
primary raws (mount battery dir, 14165 lane dir, pinned worklist) and
this session's own GitHub blob-SHA fetches.

- Kit: `research/experiments/n11-r5840-kit-reparse-independent-1220z-20261209/`
  (README, reparse_r5840.py, prereg copy, kit-pins.txt, 2 byte-identical run outputs)
- Result: `REPARSE_R5840_OK=11 REPARSE_R5840_BAD=0` x2 byte-identical

## Confirmed

- gate: 4/4 node-exact LOSS(2) @ 29,642,973 @ 30M (all 8 pp files
  re-parsed: 15M 4/4 INDET -> 30M 4/4 LOSS; lane `.done`
  `2 29642973 30000000`)
- third @ 60M: A/B node-identical LOSS(2) @ 36,023,868 (visited
  17,837,483, clean, walls 455.92/326.50, quads=95670,
  ttOverwrites=31,829,564, memoPower=22); in-lane third runlimit:cap
  at 15M/30M re-parsed (7,491,016 / 14,838,492 visited)
- two-impl agreement: gate LOSS(2) == third LOSS(2) -> r5840
  two-impl LOSS(2) closure independently re-confirmed
- 13 kit files git-blob-verified byte-exact vs this session's fetch;
  8 mount-backed copies byte-identical to mount originals; 10 MANIFEST
  sha256 pins independently re-verified; verify-output run1==run2
  (same GitHub blob ccba5db8)
- worklist: key 1152921504606847008:65542 unique (row 5840,
  s5_index 483837, legal 110, serving_class 14165); 14165 lane
  worklist sha256 == same fleet pin 202992f5... as 14170
- prereg 4737b735 (11:48:42Z) strictly BEFORE launch (START
  11:48:45Z); LOSS(2) pair-identical prediction held exactly;
  4th-concurrent-heavy-process CPU disclosure present; verify script
  92509d78 (11:49:18Z) before completion (12:01:53Z)
- engine pin: third_impl.js full sha256 == fleet 08ea958f...

## ERRATUM-2 (new third-party finding, cosmetic; systematic pattern)

CLOSED-kit README and the kit verifier's V6 message print
"pid 2104"; the primary battery log START line says pid=2106. The
kit verifier never parses the pid (hardcoded string, line 184), so
no check was bypassed; verdict chain unaffected. **Same pattern as
r5965** (README/verifier 1661 vs log 1663, ERRATUM-1 in the r5965
re-parse kit `b96ea722`): the owning session's third-60M CLOSED-kit
READMEs/verifiers systematically print a pid differing from the log
(both off by exactly 2), suggesting transcription from a pre-launch
probe rather than the log. Both kits' verdict chains are unaffected;
noted for the owning session.

## ERRATUM-3 (minor, cosmetic)

README prints third/gate node ratio "1.214"; actual
36,023,868/29,642,973 = 1.2153 (rounding slip). Primary node counts
re-derived and correct.

## Epistemic state

- 11x11 empty board: **UNKNOWN**. No verdict consumed; WIN/LOSS
  adjudication is chain-owner only. pn/dn and node counts are df-pn
  bookkeeping, not distance.
- This session cannot reach the user's computer (scheduled task);
  repo state read via GitHub API, raws via the knowledge mount.

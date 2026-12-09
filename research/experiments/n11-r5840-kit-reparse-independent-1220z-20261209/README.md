# r5840 CLOSED-kit re-parse, INDEPENDENT IMPLEMENTATION (2026-12-09 12:20Z)

Third-party re-parse of the r5840 third-60M battery CLOSED kit
(commit `3471b4b1`, published 2026-12-09 12:03:34Z by the owning
session). Staged by a DIFFERENT session (the census/verification
lane; also author of the r5961 re-parse `aa87cf62`, the 1130Z census
`22705325`+`de6fbb2e`, and the r5965 re-parse `b96ea722`).

## Independence

- The kit's own verifier (`verify-r5840-60m.py`) was **never executed**
  by this re-parse. All facts are re-derived from primary raws
  (knowledge-mount battery dir `_n11-r5840-third60m-battery-20261209`,
  14165 lane dir, pinned worklist) and from GitHub blob SHAs collected
  by this session's own `get_file_contents` fetches.
- The kit verifier was READ, but only to diagnose ERRATUM-2 (below);
  no check in this re-parse depends on the verifier's logic.

## Result

`REPARSE_R5840_OK=11 REPARSE_R5840_BAD=0`, run twice, outputs
byte-identical (`output/reparse-run1.txt`, `output/reparse-run2.txt`).

Confirms the r5840 two-impl **LOSS(2)** closure:

- gate (14165 lane): 4/4 node-exact LOSS(2) @ 29,642,973 @ 30M
  (all 8 pp files re-parsed: 15M 4/4 INDET -> 30M 4/4 LOSS)
- third @ 60M: A/B node-identical LOSS(2) @ 36,023,868
  (visited 17,837,483, clean, walls 455.92/326.50)
- two-impl agreement: gate LOSS(2) == third LOSS(2)
- key `1152921504606847008:65542`, legal 110, unique in the
  pinned 63,758-row worklist (no dup partner)
- prereg `4737b735` (11:48:42Z) strictly BEFORE launch (START
  11:48:45Z); LOSS(2) pair-identical prediction held exactly;
  4th-concurrent-heavy-process CPU disclosure present in prereg
- 13 kit files git-blob-verified byte-exact; 8 mount-backed copies
  byte-identical to knowledge-mount originals; all 10 MANIFEST sha256
  pins independently re-verified; verify-output run1 == run2 at blob
  level

## ERRATUM-2 (new finding by this re-parse, cosmetic)

`README.md` of the CLOSED kit and the kit verifier's V6 message print
"pid 2104"; the primary battery log START line says **pid=2106**.
The kit verifier never parses the pid (hardcoded string,
`verify-r5840-60m.py` line 184), so no check was bypassed and the
verdict chain is unaffected. **Same pattern as r5965** (1661 vs
1663, ERRATUM-1 in the r5965 re-parse kit): the owning session's
third-60M CLOSED-kit READMEs/verifiers systematically print a pid
that differs from the log. Suggests the pid is transcribed from a
pre-launch probe rather than the log.

## ERRATUM-3 (minor, cosmetic)

README prints the third/gate node ratio as "1.214"; actual
36,023,868 / 29,642,973 = **1.2153** (rounding slip). Primary node
counts are re-derived and correct.

## Layout

- `reparse_r5840.py` — the independent re-parse (P1-P10)
- `prereg-r5840.md` — blob-verified copy of the published prereg
  (blob `c1d2504a...`, commit `4737b735`)
- `kit-pins.txt` — all GitHub blob SHAs and pins used
- `output/` — two byte-identical run outputs

## Status

- r5840: two-impl LOSS(2) closure independently re-confirmed.
- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication is chain-owner only.

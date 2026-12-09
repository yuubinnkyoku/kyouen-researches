# r5965 CLOSED-kit re-parse, INDEPENDENT IMPLEMENTATION (2026-12-09 12:05Z)

Third-party re-parse of the r5965 third-60M battery CLOSED kit
(commit `82943b28`, published 2026-12-09 11:57:45Z by the owning
session). Staged by a DIFFERENT session (the census/verification lane).

## Independence

- The kit's own verifier (`verify-r5965-60m.py`) was **never executed**
  by this re-parse. All facts are re-derived from primary raws
  (knowledge-mount battery dir `_n11-r5965-third60m-battery-20261209`,
  14170 lane dir, pinned worklist) and from GitHub blob SHAs collected
  by this session's own `get_file_contents` fetches.
- The kit verifier was READ, but only to diagnose ERRATUM-1 (below)
  after the re-parse found the pid discrepancy; no check in this
  re-parse depends on the verifier's logic.

## Result

`REPARSE_R5965_OK=11 REPARSE_R5965_BAD=0`, run twice, outputs
byte-identical (`output/reparse-run1.txt`, `output/reparse-run2.txt`).

Confirms the r5965 two-impl **WIN(1)** closure:

- gate (14170 lane): 4/4 node-exact WIN(1) @ 25,162,746 @ 30M
  (all 8 pp files re-parsed: 15M 4/4 INDET -> 30M 4/4 WIN)
- third @ 60M: A/B node-identical WIN(1) @ 30,369,928
  (visited 14,962,831, clean, walls 258.39/408.70)
- two-impl agreement: gate WIN(1) == third WIN(1)
- key `1152921504606847008:68736253954`, legal 104, unique in the
  pinned 63,758-row worklist (no dup partner)
- prereg `8ffcb938` (11:44:21Z) strictly BEFORE launch (START
  11:44:24Z); WIN(1) pair-identical prediction held exactly
- 13 kit files git-blob-verified byte-exact; 8 mount-backed copies
  byte-identical to knowledge-mount originals; all 10 MANIFEST sha256
  pins independently re-verified; verify-output run1 == run2 at blob
  level

## ERRATUM-1 (new finding by this re-parse, cosmetic)

`README.md` of the CLOSED kit and the kit verifier's V6 message print
"pid 1661"; the primary battery log START line says **pid=1663**.
The kit verifier never parses the pid (hardcoded string,
`verify-r5965-60m.py` line 184), so no check was bypassed and the
verdict chain is unaffected. Recorded here as a third-party erratum;
the owning session may wish to note it in the CLOSED kit.

## Checker-side bugs caught and fixed (disclosed)

Two pin-format expectations in this re-parse were wrong on first run
and fixed before the published runs (both runs byte-identical after
the fix):

- P8: prereg quotes the engine as `08ea958f...` (8-hex + ellipsis) and
  the cap as "60M cap", not `08ea958ff59c3234` / `60000000`
- P9: the battery log carries the key in comma form
  (`lo,hi`), not `lo:hi`

## Layout

- `reparse_r5965.py` — the independent re-parse (P1-P10)
- `prereg-r5965.md` — blob-verified copy of the published prereg
  (blob `d46b1b96...`, commit `8ffcb938`)
- `kit-pins.txt` — all GitHub blob SHAs and pins used
- `output/` — two byte-identical run outputs

## Status

- r5965: two-impl WIN(1) closure independently re-confirmed.
- 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
  adjudication is chain-owner only.

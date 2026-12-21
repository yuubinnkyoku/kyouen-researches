# n11 225th-kit (r1764 100M battery) independent re-parse — ALL PASS (2026-12-08 ~10:03Z, 09:50Z session)

Independent second-session verification of the published 225th-host kit
`research/experiments/n11-indef100m-battery-class6040-r1764-two-hundred-twenty-fifth-host/`
(commits dcb49c44 / 0ccfead0, published by the 08:47Z session with
fetch-back 19/19). Method identical to the 6040-closeout census kit
re-parse (commit 68689353) and the 222nd-kit re-parse (25b6f77d):
download every published file from main, verify transport integrity,
re-run the pinned verifier and manifest generator in a clean dir.

## Checks and results (all from this kit's files alone)

1. **Fetch-back transport (git blob sha1): 19/19 OK.** Every
   downloaded file's locally computed `blob <size>\0<content>` sha1
   equals the GitHub banner SHA returned by get_file_contents
   (see `output/fetchback-blob-sha1.txt`). Byte-exact transport,
   no trailing-newline loss.
2. **Published MANIFEST pins (sha256): 18/18 OK.** Every kit file
   matches its `MANIFEST-sha256` entry.
3. **Pinned verifier re-run: V1-V8 ALL PASS, exit 0**
   (`output/verify-transcript.txt`): k18cal gate/third exact,
   gate 4/4 node-exact `96,0,100000000,2,32167265`, third A/B
   node-identical result=2 @38,728,057 clean, two-implementation
   agreement, input CSVs well-formed, both-generation driver log
   consistent (04:46Z gate / 08:51Z third pair, SKIP-line handoff),
   lane 15M/30M INDET reference records present.
4. **gen_manifest.py determinism: byte-identical.** Clean-dir re-run
   regenerates `MANIFEST-sha256` with sha256
   `10947e9cde0635abcb4155e4d1fc936e89b16d6f68d623b355fe29bf0e4c5d85` — see
   `output/manifest-regen.txt` for the exact value and cmp result.

## Interpretation

The 225th kit is independently reproducible from published blobs
alone: r1764 (class-6040 gate-indef-30m row) resolves result=2 at the
100M budget with two-implementation agreement. This is a measurement
record only. Verdicts are NOT consumed; the row stays adoption-pending
scratch; WIN/LOSS adjudication remains with the chain owner. The
standard 11x11 empty board and all closure classes remain UNKNOWN.

## Files

- `input/published-MANIFEST-sha256` — pinned copy of the published
  kit manifest (sha256 10947e9cde0635abcb4155e4d1fc936e89b16d6f68d623b355fe29bf0e4c5d85).
- `input/verify-battery100m-r1764.py` — pinned verifier
  (git blob sha1 7cb05bbb75c5878bfc1d046fbfb3909a05f8fcdb, byte-exact
  copy of the published script).
- `input/gen_manifest.py` — pinned manifest generator
  (git blob sha1 95fd9d11c92a7206ad175a913bcb6500bbf44c38).
- `output/fetchback-blob-sha1.txt` — 19/19 transport verification.
- `output/verify-transcript.txt` — V1-V8 ALL PASS transcript.
- `output/manifest-regen.txt` — regeneration determinism check.

Work dir (not published): `_225kit-reparse-20261208/` on the
knowledge mount holds the full 19-file downloaded copy.

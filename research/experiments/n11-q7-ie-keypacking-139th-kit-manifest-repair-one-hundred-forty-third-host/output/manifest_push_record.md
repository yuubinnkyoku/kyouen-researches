# Manifest push record (R1/R2) — 143rd host kit 3

## R1: pre-push byte verification (2026-12-06, ~01:58-02:00Z)

- All 17 payload files of
  `research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/`
  were fetched fresh from main (get_file_contents, full text, no
  truncation; largest file 11,875 bytes).
- sha256 recomputed per file and compared with the 141st kit's shipped
  `output/driver-rerun/reconstructed-MANIFEST-sha256`: 17/17 MATCH,
  0 mismatches, no extra files in the directory (README.md + 12 output
  + 4 scripts = 17; MANIFEST-sha256 and
  output/second-host-verification.txt both absent pre-push).
- Dry run: temp copy of the fetched dir + injected manifest, 139th
  driver -> `summary: ALL GATES PASS`, md5
  `5bb0b5d743e395b9e9e823398c484551` (identical to the 141st kit's
  shipped capture md5).

## R2: the push

- Pre-push HEAD re-confirmed: `02866c21` (no parallel push in between).
- Commit: `44740513902300b732bc3d0989c490a471ea7527`
  (2026-12-06T02:00:38Z).
- Path:
  `research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/MANIFEST-sha256`
- Size: 1665 bytes. Git blob sha1:
  `5416e77e52cad41276c7846f21edcb61037bb81f`.
- sha256 of the pushed file:
  `e05aa3e05c49d022b3cd8be669715bd4f890815c8195c032c0d0534773e952ab`
  (the sha256 of the 141st kit's shipped reconstruction, byte-exact).
- Content: byte-identical to the 141st kit's
  `output/driver-rerun/reconstructed-MANIFEST-sha256` (1665 bytes).
- Fetch-back: get_file_contents from main post-push, full text
  (1665 chars) byte-identical to the local file; blob sha1 in the
  fetch response matches `5416e77e...`.

## Post-push verification (R3/R4)

- 139th driver from the repaired main state (repo mirror: fresh-fetched
  17 payload files + fetch-backed MANIFEST), two runs:
  `summary: ALL GATES PASS` both, byte-identical, md5
  `5bb0b5d743e395b9e9e823398c484551`.
- 141st driver against the same repo root, two runs: rc=1 both,
  exactly `1 FAILURES: ['1.3 MANIFEST-sha256 is absent from main (the
  defect)']`, byte-identical (the expected post-repair staleness; all
  other 25 gates PASS).

Captures (kit-relative): `output/postrun/driver139_run{1,2}.txt` and
`output/postrun/driver141_postrun{1,2}.txt`.

Audit-only; no game-theoretic measurement; standard 11x11 empty board
UNKNOWN at all times; no verdict consumed; all rows adoption-pending
scratch.

# n11 cohort C audit addendum 17 — third-party xcheck (0845z, 2026-12-14)

## Scope

Independent third-party cross-check (xcheck) of the parallel audit lane's
addendum 17 kit `n11-manifest-repo-audit-cohortc-restart-addendum17-0800z-20261214`
(audit-rows JSONL idx 220-268; 48 scopes, idx 267 does not exist — numbering
gap, not a missing verification). This completes the sweep started by the
0730z session's addendum 2 sample (idx 221/229 full recheck, idx 247/253
record-consistency).

## Method

- Fetch manifest + every in-repo row file of each scope via github_app
  `get_file_contents` (both response shapes handled: `{result:{content:[...]}}`
  and bare-array).
- sha256: pure-JS incremental implementation (FIPS 180-4), "abc" self-test
  mandatory before every pass; K[24] = 0x983e5152.
- Per row: pinMatch (computed sha == audit pin), lenMatch (fetched length ==
  audit gotLen), manifestAgree (manifest pin == audit pin). Manifest itself
  checked: sha256 == audit manifestSha256 AND length == manifestLen.
- MISMATCH rows: additionally required computed sha == audit "got" value
  (byte-exact reproduction of the audit finding).
- Fetches chunked (<=10 parallel); throttled chunks retried in smaller
  chunks; every retried row re-verified pin+len (and manifest agreement via
  the already-verified manifest).
- Verification only. No search re-run, no verdicts consumed. WIN/LOSS
  adjudication is chain-owner only. Nodes are df-pn ledger counts, not
  distance. The standard 11x11 empty board remains UNKNOWN.

## Results (48 scopes)

- CLEAN: 42 scopes (222-226, 227, 228, 230-241, 243-246, 248-252, 254,
  256-262, 263-266, 268). All rows pin+len+manifest-agreement exact;
  manifests sha256-match the audit records.
- FINDING C17 (idx 220): kit fully consistent; the addendum17 JSONL pin
  field for scripts/e2_branch_table_16m.log is corrupted (hex idx 26
  '1'->'2') while the row is marked OK. See output/FINDING-C17-idx220.md.
- FINDING C18 (idx 242, NEW this session): kit fully consistent
  (run1==run2 identical); the addendum17 JSONL pin for output/run2/e9.log is
  corrupted (hex idx 56 '2'->'6') while the row is marked OK. See
  output/FINDING-C18-idx242.md.
- CONFIRMED (idx 255): all 5 audit-MISMATCH rows independently reproduced
  byte-exactly (actual sha == audit got-value); the other 103 rows exact.
- Cross-referenced (verified by the 0730z session's addendum 2): idx 221,
  229 (full recheck), idx 247, 253 (record-consistency).
- idx 263: 3 MISSING rows are disclosed non-published assets; fetch-FAIL
  independently confirms not-in-repo; 8 OK rows exact.

Per-scope verdicts: output/xcheck-verdicts-0845z.jsonl (48 lines).

## Owner actions (candidates, not executed by this lane)

1. Correct the idx 220 pin (C17) and idx 242 pin (C18) in the addendum 17
   audit-rows JSONL, or publish an erratum.
2. The 5 confirmed MISMATCH rows of idx 255 (k1922-box-2-2-9-20261209) need
   the same repair class as earlier FINDING C8 repairs (kit file vs manifest
   disagreement; e.g. output/quad_classify_22m.log pin 045c895c... vs actual
   d8eebfab..., scripts/verify_grundy_mask_py.py, and 3 rows in part 3).

## Operational lessons (recorded for future xcheck sessions)

- get_file_contents responses come in (at least) two shapes; a single-shape
  fetcher produces spurious fetch-FAILs on JSON files (hit on idx 256,
  fixed).
- Parallel fetch chunks of 15+ intermittently throttle (idx 250/252/268);
  chunks of <=10 are stable; failures must be retried, not trusted as MISSING.
- run_typescript budget is 60 s per call: ~25-35 fetches per call with
  chunking; large scopes must be split into parts (idx 255: 4 parts of 27).
- Push-content extraction must be byte-exact (file_system.read_file or
  base64), never `bash cat` — binding pipeline rule from the s0 lane's
  Addendum 21 byte-integrity incident (2026-12-14 0910z). This kit was
  pushed from read_file-extracted content and fetch-back verified.
- Manifest format variants seen: standard 2-column, VARIANT-F 3-column
  "pin size path" (idx 257, k1927/k1928 family).

## ERRATUM (2026-12-14 ~1000z): C17/C18 retracted

FINDING C17 and FINDING C18 are RETRACTED as false positives. The 0930z
third-party cross-check
(n11-manifest-repo-audit-cohortc-addendum17-xcheck-0930z-20261214)
byte-verified both published addendum 17 JSONL blobs against their
MANIFEST pins (94d423c3... and 9511778d...), showed the alleged corrupt
strings occur nowhere in the blobs, and confirmed byte-identity at every
historical commit in this session's window. The false hex digits were
produced by this session's own chunked fetch/reassembly path. Owner
action candidate 1 (correct the JSONL pins) is CANCELLED and must not be
executed. Owner action candidate 2 (idx 255 MISMATCH repairs) stands.
See output/ERRATUM-C17-C18.md for the full retraction.

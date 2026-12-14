# cohort C manifest-repo audit — restart addendum 11 (0445Z, 2026-12-14, long-term lane)

Same-session continuation of addendum 10 (commit bdca6936). This
stretch closed idx 184 (nested manifest, 276 rows) as a manual bulk
variant-D closure with verification transfer, without a full
re-fetch. Gateway cost: 13 fetches total (5 hunt rows + README
referent search + history checks).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## idx 184 (dimensional-circle-kyouen-20261206/output) — closed (manual bulk variant-D + transfer)

- Scope: nested manifest at .../output/MANIFEST-sha256.txt, 276
  rows; all 275 line rows carry the literal `*./` prefix
  (VARIANT-D); 1 row was wrapper-polluted at runner level
  (RUNNER-EDGE-2).
- Closure method: 270/275 line rows make path+pin claims identical
  to rows already verified against current main in the idx 183
  variant-D re-audit (addendum 10); no commit has touched the kit
  since round13 (61cd7464, 2026-12-08T03:01:25Z), which predates
  that re-audit, so the verification transfers (264 OK + 5 MISMATCH
  + 1 TOOLARGE). The other 5 rows (output/hunt/calib_T/*) were
  fetched and verified directly this session: 5/5 OK. The
  wrapper-polluted README row was recovered manually.
- Result: **269 OK + 6 MISMATCH + 1 TOOLARGE-UNVERIFIED** (276
  rows).
- **FINDING C9 #7-#11 propagated**: the nested manifest repeats the
  same one-step-rotated sidon pins as the root manifest. Owner
  action: repin the 5 sidon rows in BOTH manifests.
- **FINDING C9-class #12 (new; wrong-at-publish, origin
  unidentified)**: the README.md row pins 7e9f6572..., which
  matches no known referent: current README.md = 49321126...
  (verified OK by idx 183), README@8ed2c429 (the nested manifest's
  own last commit, 2026-12-06T22:31:42Z) = 61455864...,
  README@f8b891cb (manifest 234->275, 22:02:20Z) = c8abf72d...,
  output/README.md does not exist, and neither manifest's self-hash
  matches. Owner action: repin or delete the row.
- **RUNNER-EDGE-2 (new)**: the connector wrapper text
  ("successfully downloaded text file (SHA: ...)") was concatenated
  onto manifest line 1 during the runner's manifest fetch, making
  the README row UNPARSED and polluting manifestSha256 (59bac37b...
  hashes the polluted text, not the clean manifest). The row was
  recovered manually; a future runner should strip a leading
  wrapper prefix from manifest fetches.
- TOOLARGE-UNVERIFIED: output/cat_2_6_9.json (1,186,304 B),
  inherited from idx 183 (no fetch route for >1MB blobs in this
  environment). cat_2_7_8/9/10 are not listed in this nested
  manifest.

## Files

- `output/audit-rows-idx184.jsonl` — idx 184 final (manual bulk
  closure + variantReaudit with transfer provenance).
- `output/variant-rows-idx184-vd.json` — full 276-row re-audit
  record (per-row source: transferred / direct / recovered).
- `output/state-cohortc-v2-0445z.txt` — done idx list (152),
  heavy list (33). Resume point: idx 185 fresh.

done 152/309, heavy 33 deferred.

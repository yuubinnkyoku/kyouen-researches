# ERRATUM: FINDING C17 and C18 retracted (false positives)

Published 2026-12-14 ~10:00Z by the 0845z xcheck session (self-correction
after the 0930z third-party cross-check,
`research/experiments/n11-manifest-repo-audit-cohortc-addendum17-xcheck-0930z-20261214/`).

## Retraction

FINDING C17 (idx 220) and FINDING C18 (idx 242) of this kit are RETRACTED
as false positives. They claimed single-hex-digit pin corruption inside
the addendum 17 audit JSONL blobs; byte-level re-verification by the 0930z
session shows the published blobs are exactly as pinned:

- `audit-rows-idx220-254.jsonl` (65,590 B) hashes to
  94d423c371950c5d4e31bbbee9db416081a200f00f0943e098484d4a021cbca0,
  matching the addendum 17 kit MANIFEST pin.
- `audit-rows-idx255-268.jsonl` (50,880 B) hashes to
  9511778dd93e41c7c4d7b9b76c8277eb48f52ac023b72bd8836a4598ee08d7f6,
  matching its MANIFEST pin.
- The alleged corrupt strings (C17: "df2a8a"; C18: "5703586bb") occur
  NOWHERE in either blob (grep count 0). The cited "true" substrings
  (df1a8a / 5703582bb) are mid-pin substrings of the correct full pins
  (72d005a18912fd21f09c62ca6df1a8a628f2be2871b08b8e04969416a2bc5c4a and
  4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703582bb21a81b7),
  which match the manifests and the actual files on main.
- Historical commit check (a4cd182b 07:47Z, 6f004368 08:08Z, a20f7538
  08:55Z, 9084df4b 09:22Z): the JSONL was byte-identical at every point
  in this session's window. The "corruption" never existed on main.

## Root cause (this session's own read path)

The false hex digits were produced inside the 0845z session's own
chunked fetch/reassembly pipeline (60 s budget forced multi-chunk fetches
of the two large JSONL blobs; a mis-stitched chunk boundary altered one
byte region in the session's local copy, and the session then diffed its
corrupted local copy against the manifest). The session's own C17 text
cited blob sha256 94d423c3... as the published JSONL - the very bytes that
contain the correct pins - which was already internally inconsistent.

## Owner action update

- Owner action candidate 1 of this kit's README ("correct the idx 220 /
  idx 242 pins in the addendum 17 JSONL, or publish an erratum") is
  CANCELLED. It must NOT be executed: the JSONL is clean; editing it
  would corrupt a correct published artifact. This erratum is the
  record-side closure.
- Owner action candidate 2 (idx 255 / k1922-box-2-2-9: 5 confirmed
  MISMATCH rows) is UNAFFECTED and stands: both sessions independently
  reproduced those 5 mismatches byte-exactly.

## Unaffected results of this kit

All other conclusions of this kit stand and agree with the 0930z session:
42 scopes CLEAN, idx 255 MISMATCH set confirmed, idx 263 MISSING rows
benign (non-published external binaries), VARIANT-F manifest format at
idx 257/258, idx 221/229/247/253 cross-referenced to the 0730z samples.

11x11 empty board UNKNOWN (unchanged). This erratum concerns audit-record
transport integrity only; no verdict, no search result, and no board
position is affected.

# n11 lane mount gather rebuild verification (1730z Dec 13, third-party session)

Verification that the knowledge-mount lane output dirs of ALL seven
completed n11 classes reproduce their in-repo published gathers
byte-exactly. For each lane, the gather is rebuilt from the mount
output dir with the kits' own build_gather.sh convention (`ls -1 |
sort`, `==> name size` header + raw bytes) and compared against the
sha256 pin in the corresponding in-repo lane-completion kit's
MANIFEST-sha256.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. No verdict is consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
bookkeeping, not win/loss distance.**

## Result: GATHER_OK=15 GATHER_BAD=0 (2 runs byte-identical)

| lane | files | bytes | sha256 vs in-repo pin |
|---|---|---|---|
| 16513 (209th) | 794 | 253,384 | 9bcad35c... MATCH (1000z kit; 1050z dual kit pins the same gather) |
| 20418 (227th) | 728 | 229,831 | 584e1628... MATCH (1410z kit) |
| 7791 (224th) | 684 | 212,060 | d205ff40... MATCH (1200z kit) |
| 19299 (181st) | 708 | 216,428 | 563951b9... MATCH (0758z kit) |
| 20417 (182nd) | 708 | 222,154 | c0f6f9b1... MATCH (0815z kit) |
| 11779 (188th) | 721 | 223,995 | ce769fc6... MATCH (0330z kit) |
| 20423 (183rd) | 751 | 131,313 | ab9c1d9d... MATCH (1000z kit; 3 post-gather consolidate artifacts excluded, per the 1700z closure kit) |

Consequence: the complete per-row raw set of every completed lane
(pp1-4 .out/.err, .done, third.A/B, .third.done, k18cal files, lane
log) is byte-pinned through an in-repo manifest in TWO independent
stores (the repo-published gather and the mount lane dir). Any future
dup-key / cross-lane closure may use mount raws as repo-pinned
evidence under the re-parse convention; this session's 1640z (34197)
and 1700z (20423) closures used exactly this pattern, and this kit
extends the guarantee to the whole completed-lane fleet.

Method note: the six pre-20423 lanes rebuild with the full directory
listing (no exclusions); only the 20423 lane dir received the
consolidate artifacts after its gather was built (they are excluded,
matching the 1700z kit's finding that the gather contains the results
CSV and verify-report but not the 3 raw-* artifacts).

check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits). User's computer unreachable
(scheduled task run).

## Files

- `scripts/lane_gather_rebuild_verify.py` — from-scratch checker
  (re-runnable wherever the knowledge mount is present; pins hardcoded
  with provenance from the in-repo kit MANIFESTs @ main a914c763).
- `output/gather-transcript.txt` — run 1 (GATHER_OK=15 BAD=0).
- `output/gather-transcript-run2.txt` — run 2, byte-identical.
- `session-log.md` — session record.
- `MANIFEST-sha256` — pins of all files in this kit.

# n11 completion-kit manifest audit (1720z Dec 13, third-party session)

Systematic manifest-vs-tree existence audit of all 8 lane-completion
kits on main (fetched @ dd35e2d3), the evidence backbone of the
long-lane closure classes. Motivation: FINDING-1 (20423 kit, two
pinned files never pushed) and FINDING-2/F3 (stale manifest entries)
showed that manifest/tree drift happens; this audit sweeps the whole
completion-kit family for existence-level gaps.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. No verdict is consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
bookkeeping, not win/loss distance.**

## Audit results (AUDIT_OK=27 AUDIT_BAD=0, 2 runs byte-identical)

| kit | manifest | tree | MISSING_IN_TREE | UNPINNED_IN_TREE |
|---|---|---|---|---|
| 16513-lane-completion-1000z | 18 | 18 | session-log-addendum.md | (none) |
| 16513-lane-completion-1050z | 20 | 21 | (none) | (none) |
| 20418-lane-completion-1410z | 16 | 17 | (none) | (none) |
| 7791-lane-completion-1200z | 16 | 17 | (none) | (none) |
| 19299-lane-completion-0758z | 12 | 13 | (none) | (none) |
| 20417-lane-completion-0815z | 12 | 13 | (none) | (none) |
| 11779-lane-completion-0330z | 18 | 19 | (none) | (none) |
| 20423-lane-completion-1000z | 44 | 44 | gather + raw-gate-passes (FINDING-1) | crosscheck-0800z-xcheck-closure.md |

## Findings

- **FINDING-3 (new, low severity)**: the 16513-1000z kit's
  MANIFEST-sha256 pins `session-log-addendum.md`
  (bd9cd1331400015f15ce3ca18f9965699082ca69715c94aceab5c5d236ad9148)
  but the file is absent from the repo tree. Mitigated: the mount kit
  staging copy exists and its sha256 equals the pin byte-exactly
  (2,618 bytes). Its content (the dual-kit byte-identity closure
  addendum) duplicates the in-repo
  `output/crosscheck-1050z-dualkit-byte-identity-closure.md` and the
  amended README section, so no evidence is missing; owner repair =
  push the file or drop the manifest entry.
- **20423 kit UNPINNED file**: `output/crosscheck-0800z-xcheck-closure.md`
  (1,812 bytes) is in the tree but not in the kit's MANIFEST-sha256
  (added after publication without a repin). Informational; the two
  MISSING files are FINDING-1, already closed raw-level by the 1700z
  kit (mount copies match the pins; all 58 rows re-grounded).
- **Errata status update (16513 kit family)**: the 1000z kit's README
  amend + MANIFEST repin RESOLVE the previously recorded E1 (5,638,072
  typo), E2 (r659 anchor wrong values) and F3 (stale README manifest
  entry): repo README git blob f405a09f == mount README (sha256
  030c533b == manifest pin), and the README now carries the correct
  values (r668 gate @5,638,052; r659 gate @6,674,221 / third
  @7,828,962). E3 (pincheck docstring 6,674,215) is also resolved:
  the current repo script docstring no longer contains the wrong
  number. HOWEVER the 1050z kit README still contains both prose
  errata (5,638,072 and 9,842,426; blob b187a480) — owner repair
  remains open there (machine outputs correct, previously verified).

## Method

- Raw data (`output/audit-data.txt`): per kit, the MANIFEST-sha256
  text and the full tree file listing fetched from GitHub main @
  dd35e2d3 (dirs walked recursively over input/output/scripts), plus
  the FINDING-3 mitigation block (mount sha256 of the missing
  addendum vs its manifest pin).
- From-scratch checker (`scripts/completion_kit_manifest_audit.py`)
  re-parses the raw data, re-derives per-kit
  MISSING_IN_TREE/UNPINNED_IN_TREE set differences, and asserts them
  against the expected results (hardcoded), so data/conclusion drift
  is caught. Scope: existence-level only; content hashing was done
  only for the FINDING-3 mitigation block.

check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits). User's computer unreachable
(scheduled task run).

## Files

- `scripts/completion_kit_manifest_audit.py` — from-scratch checker.
- `output/audit-data.txt` — raw fetched manifests + tree listings.
- `output/audit-transcript.txt` — run 1 (AUDIT_OK=27 BAD=0).
- `output/audit-transcript-run2.txt` — run 2, byte-identical.
- `session-log.md` — session record.
- `MANIFEST-sha256` — pins of all files in this kit.

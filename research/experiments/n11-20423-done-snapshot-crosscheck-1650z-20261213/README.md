# n11 20423 done-snapshot cross-check (1650z Dec 13, third-party session)

FINDING-1 partial mitigation. The class-20423 lane completion kit
(1000z) has a publication gap (FINDING-1, 1615z session log): its
MANIFEST lists `output/raw-gate-passes.txt` and
`input/lane-output-gather-20423.txt`, but neither file exists in the
repo, so the kit's per-row gate raws are not directly publishable
evidence. This kit adds an independent in-repo grounding for the
CSV's values at .done level: the 0830z planalign census kit published
a third-party raw-done-snapshot of every lane output dir on the
knowledge mount, including the 20423 lane section
(`input/raw-done-snapshot.txt.part6of6`, "### DIR
_n11-183rd-class20423-lane/output"), taken ~08:30Z — before the lane
completed (~10:00Z) and by a session that owns no lane.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 20423)
UNKNOWN at all times. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## Result: XCHECK_OK=102 XCHECK_BAD=0 (2 runs byte-identical)

- Snapshot rows r6898..r6929 (32 of the kit's 58 rows — exactly the
  prefix the lane had completed by 0830Z): gate verdict+nodes+cap and
  third verdict+nodes+cap+pair-identical ALL match the completion
  kit's results CSV, and every row shows two-impl agreement.
- The remaining 26 rows (r6930..r6955) completed after the snapshot
  and are not checkable this way; their grounding remains the 1615z
  sweep's per-row raws in three other kits plus the kit's own
  raw-third (all previously verified).
- Scope note: this validates the CSV's verdict/nodes values against
  an independent in-repo record; it does not replace the missing
  per-pass gate raws. FINDING-1's owner-side repair (publish the two
  files or regenerate the manifest) remains open.

## Method

From-scratch checker (`scripts/done_snapshot_20423_crosscheck.py`):

- S0: transport pins — snapshot part6 sha256 vs the planalign kit's
  in-repo MANIFEST pin; kit CSV git blob SHA-1 vs the GitHub listing;
  structural checks (64 snapshot entries, contiguous r6898..r6929;
  CSV 58 rows r6898..r6955).
- S1: per-row cross-check of .done and .third.done values vs the CSV
  (gate verdict/nodes/cap; third verdict/nodes/cap; pair-identical
  marker vs third_pair=identical; two-impl agreement).

check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits). User's computer unreachable
(scheduled task run).

## Files

- `scripts/done_snapshot_20423_crosscheck.py` — from-scratch checker.
- `output/snapshot-xcheck-transcript.txt` — run 1 (XCHECK_OK=102 BAD=0).
- `output/snapshot-xcheck-transcript-run2.txt` — run 2, byte-identical.
- `MANIFEST-sha256` — pins of all files in this kit.

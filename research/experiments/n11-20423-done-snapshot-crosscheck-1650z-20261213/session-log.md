# 2026-12-13 n11 20423 done-snapshot cross-check (1650z long-lane session, fifth kit)

Session: 1535z long-lane continuation (standard 11x11 weak-solve
lane). Fifth kit of the session, after the remaining-4 class-20418
pins closure (1535z, df9f3698), the block dup-key raws sweep (1615z,
bc66fca3), the 16513 dup-pins closure (1630z, 12ee2774), and the
class-34197 dup-group raw-level closure (1640z, 26653bae).

**Standard 11x11 empty board: UNKNOWN.** No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not win/loss distance.

## What was done

Partial mitigation of FINDING-1 (1615z session log): the class-20423
lane completion kit (1000z) lists `output/raw-gate-passes.txt` and
`input/lane-output-gather-20423.txt` in its MANIFEST but neither file
is in the repo, so the kit's per-row gate raws are not directly
publishable evidence. This kit adds an independent in-repo grounding
for the completion kit CSV's values at .done level:

- Source A: the 0830z planalign census kit's
  `input/raw-done-snapshot.txt.part6of6` (sha256-pinned in that kit's
  in-repo MANIFEST: 2ea80d0a...), section "### DIR
  _n11-183rd-class20423-lane/output" — 64 entries covering rows
  r6898..r6929, taken ~0830Z by a session that owns no lane, i.e.
  before the lane completed (~1000Z).
- Source B: the completion kit's `results-gate-20423.csv` (58 rows,
  r6898..r6955; git blob a87beea5a97a2bc96fcd1c8280e3a6f154e4ba1b
  verified against the GitHub listing).
- From-scratch checker (`scripts/done_snapshot_20423_crosscheck.py`)
  cross-checks every snapshot-covered row: gate verdict+nodes+cap,
  third verdict+nodes+cap+pair-identical marker, and two-impl
  agreement.

## Result

XCHECK_OK=102 XCHECK_BAD=0, two runs byte-identical (transcripts
byte-equal; identical sha256 in MANIFEST-sha256).

- All 32 snapshot-covered rows (r6898..r6929, exactly the prefix the
  lane had completed by 0830Z) match the completion kit's CSV on
  every field.
- The remaining 26 rows (r6930..r6955) completed after the snapshot
  and are NOT checkable by this method. Recorded honestly in the
  transcript as a note; their grounding remains the 1615z sweep's
  per-row raws in three other kits plus the completion kit's own
  raw-third (all previously verified).
- Scope: this validates the CSV's verdict/nodes values against an
  independent in-repo record; it does not replace the missing
  per-pass gate raws. FINDING-1's owner-side repair (publish the two
  files or regenerate the manifest) remains open.

## Conventions

check.py / build.py not run (no repo checkout in sandbox; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run). Lane containers unreachable (no desktop app); no lane
progress collected this session.

## Files

- `scripts/done_snapshot_20423_crosscheck.py` — from-scratch checker.
- `output/snapshot-xcheck-transcript.txt` — run 1 (XCHECK_OK=102 BAD=0).
- `output/snapshot-xcheck-transcript-run2.txt` — run 2, byte-identical.
- `MANIFEST-sha256` — pins of all files in this kit.

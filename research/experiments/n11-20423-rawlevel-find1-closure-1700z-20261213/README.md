# n11 20423 FINDING-1 raw-level closure (1700z Dec 13, third-party session)

Full raw-level closure of the class-20423 lane completion kit's FINDING-1
publication gap. FINDING-1 (1615z session log): the completion kit
(1000z) pins `output/raw-gate-passes.txt` and
`input/lane-output-gather-20423.txt` in its in-repo MANIFEST-sha256, but
neither file was published to the repo, so the kit's per-row gate raws
had no direct publishable evidence (the 1615z sweep worked around it via
per-row raws in three other kits; the 1650z kit grounded 32 of 58 rows
via the 0830z done-snapshot).

This kit closes the gap completely from the knowledge-mount lane output
dir (`_n11-183rd-class20423-lane/output`, complete: 58/58 rows,
LANE20423_DONE 09:52:22Z):

- **Both missing files exist on the mount and match their in-repo
  MANIFEST pins byte-exactly**: raw-gate-passes.txt sha256 bbc6243d...,
  gather sha256 ab9c1d9d... The gather is additionally REBUILT from the
  mount per-row raws (build_gather.sh convention: ls -1 | sort, 751
  sections, the 3 consolidate artifacts excluded because they were
  written after the gather) and matches the pin, so every per-row raw
  file (pp1-4 .out/.err, .done, third.A/B, .third.done for r6898..r6955,
  k18cal files, lane log) is sha256-pinned through the in-repo manifest.
- The 29 gap-rows files (r6910/r6911/r6912) that ARE published in the
  repo kit input/ all match their per-file pins against the mount
  copies (r6910 pp1==pp2==pp3 and r6911 pp2==pp4 byte-identical).
- The 4 repo-published outputs (results CSV, raw-third, raw-k18cal,
  verify-report) match the mount copies by git blob SHA-1 (CSV blob
  a87beea5..., same blob the 1650z cross-check consumed).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 20423)
UNKNOWN at all times. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## Result: CLOSURE_OK=940 CLOSURE_BAD=0 (2 runs byte-identical)

All 58 rows (including the 26 rows r6930..r6955 that the 1650z
snapshot cross-check could not cover) verified at raw level:

- S1: raw-gate-passes.txt == byte-exact re-derivation from the 252
  per-pass pp.out files (58x4 + 5x4 escalations).
- S2: raw-third.txt == byte-exact re-derivation from the per-row
  third.A/third.B files (122 lines: 52x2 + 6x3).
- S3: gate per row: .done vs 4/4 node-exact passes vs CSV (key, legal,
  cap, verdict, nodes). Gate 30M escalations r6908/r6912/r6921/r6930/
  r6946 each with a 15M 4/4 INDET (nodes=cap) prefix.
- S4: third per row: .third.done vs A/B pair (identical except wall_s)
  vs CSV third fields; two-impl agreement 58/58; third 30M escalations
  {r6900, r6908, r6912, r6921, r6930, r6946} each with a 15M A-side
  runlimit:cap prefix (r6900 is third-only: gate resolved at 15M).
- S5: k18cal calibration matches the standard pin (gate 88 legal, 15M,
  result=2 @2,794,769 x2 passes; third 2 @3,206,199 / 1,825,665 clean;
  gate.ok); raw-k18cal == lane k18cal file re-derivation.
- S6: lane log per-row gate/third completion lines == .done /
  .third.done values; escalation lines; LANE20423_DONE.
- S7: verify-report counts == CSV-derived (win=1 r6921, loss=57,
  two_impl 58/58, measured=58 pending=0).

Scope note: this makes the completion kit's evidence independently
reconstructible (every value traces to manifest-pinned raws), but the
owner-side repair (publishing the two files into the repo kit, or
regenerating its manifest) remains open; nothing in the kit changes.

check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits). User's computer unreachable
(scheduled task run).

## Files

- `scripts/rawlevel_20423_full_closure.py` — from-scratch checker.
- `output/rawclosure-transcript.txt` — run 1 (CLOSURE_OK=940 BAD=0).
- `output/rawclosure-transcript-run2.txt` — run 2, byte-identical.
- `session-log.md` — session record.
- `MANIFEST-sha256` — pins of all files in this kit.

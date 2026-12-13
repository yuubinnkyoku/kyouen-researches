# 16513 dual-kit byte-identity closure (2026-12-13 ~11:55Z)

Closes the dual-publication situation of the class-16513 lane
completion: the 1000z owner kit (this kit) and the parallel 1050z
takeover kit (`research/experiments/n11-16513-lane-completion-1050z-20261213/`)
both published completion records for LANE16513_DONE
2026-12-13 11:32:11Z. This is the 20417-pattern final step applied to
two kits derived from the same lane output directory: byte-identity
of the core artifacts, verified via git blob sha1 equality without
transferring file bodies.

## Finding: core artifacts BYTE-IDENTICAL (git blob sha1 equality)

All 12 shared files are blob-identical between the two kits:

Output/data (6):
- `output/results-gate-16513.csv`
  c3eaba305c1e5ba33127036dd290f74beb1377c2
- `output/raw-gate-passes.txt`
  c18cc3c274479dd1d89671bd4ed653147af4638b
- `output/raw-third.txt`
  e0ecab2b073190cb6b5db4500b0e5b6129946c24
- `output/raw-k18cal.txt`
  09495caafceb6e7e832357d0d2c10b04915a5548
- `output/verify-report-16513.txt`
  598fa2a40df63e36f5aef531fadc307e13f4fc8c
- `input/lane-output-gather-16513.txt`
  49b81b10719009fb61d0a7a769d9076c170e5ae2
  (full 794-section gather of the lane output dir, 253,384 bytes,
  sha256 9bcad35cd5dad3d76c66b326e4828bfb6d6e5ec380eced4391624d5f5678a2ac)

Pinned scripts (6):
- `scripts/assemble_lane16513.py`
  c2888053a99c344ca3ff09bfef8ac038195b1f59
- `scripts/build_gather.sh`
  0de628dd2ec27726d31a6325f1988bd150c5a133
- `scripts/consolidate_lane16513.py`
  b3b07c2f1b642716dbc4fd9829228d57085ba3b0
- `scripts/gen_manifest.py`
  26cad6d208bb40e331910c99bcff8e2ec9ef3cac
- `scripts/lane16513.sh`
  796fb5b8118fb58d6a91e005c382c2da90207fac
- `scripts/pincheck_lane16513.py`
  61402d4d3bffa5d158d46a6dfd22bbe110b670de

Method: 1000z side computed locally
(`{ printf 'blob %d\0' $(wc -c < f); cat f; } | sha1sum`); 1050z side
taken from the repo tree listing of that kit (the directory-listing
sha field is the git blob sha1). Equal blob sha1 => byte-identical
content, machine-verified on both sides without transferring the
file body. The identical-gather result is the strongest item: both
kits' full 794-section snapshots of the lane output dir (taken
independently after DONE) are byte-equal, so the two kits rest on
exactly the same raw evidence.

## Significance

The two kits were assembled independently by two sessions (1000z
owner per prereg `840bbf19` lineage; 1050z takeover claim `32d11293`)
from the same lane output. Byte-identical CSV/raws/gather plus
byte-identical pinned scripts means the completion facts
(53/53 rows, win=46 loss=7 indef=0, two-impl agreement 51/51,
assembler BAD=0, r695 thirdx-100M WIN(1) @33,618,952 with all three
prereg predictions confirmed, 205th SHV pins r668/r703 PASS, 131st
premeasure pins 53/53, forward anchors r659/r696) are now equality at
the artifact level across sessions, not just per-field agreement.

Complementary coverage (kit-specific files, both retained):
- 1000z-only: `output/build.log` (gather build attempt record).
- 1050z-only: `output/gather-fidelity.txt` +
  `scripts/gather_fidelity.py` (machine verification that the gather
  is a byte-exact snapshot, per the 20418 gather-corruption lesson),
  `output/pincheck-16513.txt` + `scripts/pincheck_16513.py`
  (pincheck transcript), `input/third-pins-131st-premeasure.csv`,
  `input/rows651-703-facts.txt`. Together the two kits cover
  everything either session produced.

## Errata in the 1050z README prose (machine outputs unaffected)

Two transcription errors in the 1050z kit README prose; all machine
outputs (byte-identical CSV, pincheck transcript) carry the correct
values:
- 1050z README section 3: "r668 gate+third PASS (1 @5,638,072 ...)".
  The gate node count is 5,638,052 (CSV row 668; the 1050z kit's own
  `output/pincheck-16513.txt` reads
  "r668: gate pin PASS (1, 5638052, 15000000)"). Digit transposition
  in prose only.
- 1050z README section 3: forward anchor "r659 (=r3013, WIN
  @7,828,962/9,842,426)". No node count 9,842,426 exists anywhere in
  the lane data (absent from the byte-identical gather and CSV). The
  r659 anchors are gate 6,674,221 / third 7,828,962 (CSV row 659;
  131st third pin 7,828,962). The future class-34197 lane MUST use
  the CSV/pincheck numbers, not the README prose.
- Verified consistent: the 1050z loss-row census (rows 666, 670,
  677, 683, 689, 691, 694) matches the CSV exactly.

## Epistemic status

Standard 11x11 empty board remains UNKNOWN. No verdict consumed;
result=1/2 rows are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). Scheduled task; user's computer not reachable.

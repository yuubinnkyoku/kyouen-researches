# n11 class-11779 lane dup-obligations pre-registration (0050z, 2026-12-12)

Kit: `research/experiments/n11-11779-obligations-prereg-0050z-20261212`
(README, session-log, MANIFEST-sha256, verifier + inputs + verify outputs).

Third-party (repo-side long-term-lane session) PRE-LAUNCH registration and
partner-side verification of the SIX dup obligations of the class-11779
lane (worklist rows r7899-r7957, 59 rows, FULL CLASS, staged NOT STARTED,
queue rank 5 of the closeout queue 1016 -> 9001 -> 11426 -> 11779).
The 11426 lane completed earlier tonight (LANE11426_DONE 00:17:46Z, final
census third-party-verified in the 0030z kit, commit 1d6ca6df); 11779 is
the last lane of the drain. Nothing here launches the lane: launch is the
owning session's call; this kit makes the post-landing verification
deterministic, self-contained and fully pre-registered.

## What is new in this kit

- **Pair A value registration (the gap this kit closes)**: the 9001
  closeout kit pinned the cross-pair A *pairing* (r7679 = r7904) but the
  measured values of r7679 were never registered as r7904's node-exact
  expectation. This kit registers them from the 9001 lane primary raws
  AND grounds them in published bytes (raw-done-9001.txt, published in
  the 9001 closeout and the 11426 final-census kit): gate
  `2 4317721 15000000`, third `2 4997170 15000000 pair-identical`.
  With this, all 6 obligations of 11779 carry pinned values.
- **Consolidated 6/6 obligations table** (`input/obligations-11779.csv`):
  4 backward dups (r7901==r1738, r7903==r1697, r7906==r6416,
  r7911==r1899, all @15M, from the ranks3-5 preanalysis pins) + cross-pair
  A (r7904==r7679) + cross-pair C (r7931==r7822, gate `2 5089195` /
  third `2 5940971` @15M, registered in the 2350z mid-flight audit commit
  2ef51a4a and re-verified in the 0030z final census).
- **Partner-side raw gather** (`input/partners-gather-11779.txt`, 48
  files, 9,738 bytes, sha256 74f49774...): the full 8-file raw set
  (pp1-pp4 .out, .done, third.A, third.B, third.done) of each of the 6
  partner rows, copied read-only from the primary lane output dirs
  (knowledge root). Per-file sha256 pins in
  `input/partners-sha256-pins.txt`. A repo-only host can verify the
  entire partner side without mount access.
- **Transcription-error check**: the 4 backward-dup pin values (authored
  2026-12-09 from repo data only, ranks3-5 pins a61123b2) are re-verified
  here from primary lane raws, both gate and third, plus the
  dup-partner-predictions-11779.txt pin (3970e60d, previously unpublished)
  verbatim. All match.
- **Stage-4 census expectations extracted**
  (`output/stage4-11779-census-expectations.txt`): the post-11779 census
  must match the 1810z pre-registered + 2100z-erratum stage-4 row 12/12
  (gate 2418 / third 2285 / ledger-only 674 / rows 3092 / keys 2882 /
  row-sec 55 / key-sec 55 / closed 64; new rows 59 / new keys 53), the
  same convention the 11426 final census matched 12/12 at stage 3.

## Results (verifier `scripts/verify_11779_obligations.py`, stdlib,
## deterministic; FINAL11779OBLIG_OK=28 BAD=0 NOTES=1, exit 0, stderr
## empty, run1==run2 byte-identical, log sha256 15d90f64...)

- **S1 gather integrity**: 48/48 files, exact name set, blob sha256 pin,
  all 48 per-file sha256 match pins.
- **S2 partner-side battery, 6/6 obligations**: gate done == expectation;
  pp1-pp4 replays 4/4 node-exact with budget 15000000 and the obligation's
  ledger key (key_lo:key_hi in every replay and third raw); third.A ==
  third.B nodes (pair-identical) and == third.done; third.done ==
  expectation. Verdict mix on the partner side: LOSS(2) x6.
- **S3**: ranks3-5 pins 11779 rows == obligations OB1-OB4 (values, keys,
  partner rows, lanes).
- **S4**: dup-partner-predictions-11779.txt == obligations (4 backward
  value lines verbatim + 2 cross-pair pairing lines; the prediction pin
  correctly carried NO values for the cross-pairs at its 2026-12-09 pin
  time).
- **S5 stage arithmetic**: ledger-only 674 constant across all stages;
  +59 raw-gate/raw-third/measured-rows chains; stage-3 new keys 59-5,
  stage-4 new keys 59-6 == the 6 obligations (dup rows add no new key,
  2100z erratum); closed groups 49 -> 49 -> 53 -> 58 -> 64 with stage-4
  = +4 backward + 2 cross-pairs; secured +1/+1.
- **S6 published-bytes grounding**: pair A values verbatim in
  raw-done-9001.txt; NOTE (optional skip) for the 11426 lane gather
  (external pin 8bcee315..., published in the 0030z final-census kit).
  The optional path was exercised once with the gather present:
  OK=29 BAD=0 NOTES=0, and r7822's 8 files are byte-identical to the
  published 11426 lane gather bytes (see
  `verify/determinism-check.txt`).

## The six obligations (partner values pinned; 11779 must reproduce
## node-exactly, gate AND third, when the lane runs)

| id | 11779 row | kind | partner | gate expect | third expect |
|----|-----------|------|---------|--------------|--------------|
| OB1 | r7901 | backward | r1738 (6040) | 2 6015947 15000000 | 2 7117839 15000000 pair-identical |
| OB2 | r7903 | backward | r1697 (5535) | 2 3089328 15000000 | 2 3550888 15000000 pair-identical |
| OB3 | r7906 | backward | r6416 (8583) | 2 4004771 15000000 | 2 4650316 15000000 pair-identical |
| OB4 | r7911 | backward | r1899 (14338) | 2 2922363 15000000 | 2 3323757 15000000 pair-identical |
| OB5 | r7904 | cross-pair A | r7679 (9001) | 2 4317721 15000000 | 2 4997170 15000000 pair-identical |
| OB6 | r7931 | cross-pair C | r7822 (11426) | 2 5089195 15000000 | 2 5940971 15000000 pair-identical |

Epistemic: no verdict is consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
ledger counts, not distances; **11x11 empty board UNKNOWN**; check.py /
build.py not run (no repo checkout; standing convention disclosure). The
11779 lane is NOT STARTED and this kit does not launch it.

# n11 pin-horizon batch-35 third-party xcheck kit (0215z session, 2026-12-16)

Third-party xcheck of the published batch-35 kit
`research/experiments/n11-pinhorizon35-side-0145z-20261216/`
(output commit f75a6d4e, completion commit eff30afd, session log
2a761fc4; claim 8294b3a2, claim-before-measure) -- the 15M-tail
batch that closed the 15M side of the pin-horizon qualifying
obligation set (3 rows: r11371==r2234, r37658==r1047,
r17382==r1511, all 4/4 gates node-exact and third A/B pairs
node-identical against the partner ledgers, PINHZ35_CONFLICT=0).
Continues the b23-b33 xcheck series (0135z kit template:
`research/experiments/n11-pinhz-b31-33-xcheck-0135z-20261216/`).

## Result (all layers BAD=0, FINDINGS 0)

| Layer | What | Result |
|---|---|---|
| X0 | kit output vs append-only bank, git blob SHA per file | `X0BLOB35_OK files=40 BAD=0` (27 non-empty blob-exact + 12 empty .err + measure.log) |
| X1 | published verifier re-run on independently staged kit | `PINHZ35_OK checks=242 BAD=0` x3, byte-identical stdout, stderr empty |
| X2 | partner ledgers re-read from lane raws | `X2B35_OK checks=21 BAD=0` |
| X3/X4 | claim audit (timestamps, rows, disjointness, worklist verbatim, UNSTAGED, fleet pins) | 13 checks BAD=0 (inside X3X5 log) |
| X5 | point-in-time open-set re-derivation + selection prediction | 18 checks BAD=0 (inside X3X5 log) |

Aggregate: 334 machine checks, BAD=0, FINDINGS 0 (no gate or third
value deviated from any partner ledger; no WIN/LOSS conflict
candidate). Two runs of every script byte-identical.

## Method

- **X0** (`scripts/x0_blob_b35.py`): the repo-side git blob SHA of
  every one of the 40 kit output files was collected this session
  via the GitHub API (0-byte files return the API's empty-file
  schema error, the established signature) and pinned in
  `evidence/kit35-output-blobs.txt`; the script recomputes each bank
  file's git blob SHA locally and compares. The published kit output
  is byte-exact against the append-only measurement bank.
- **X1** (`scripts/x1_verify_rerun_b35.sh`): stages a fresh kit from
  the bank (outputs) + `evidence/b35kit/` (the 13 non-output kit
  files fetched from main; MANIFEST own sha256
  653eea092a96fcbf86ac26638fc6602714c4b4fae59f17738b17141b10f13c84)
  and runs the published `verify_pinhz35.py` three times. The
  verifier's own S0 layer re-checks every file sha256 against the
  published MANIFEST, so a corrupted evidence copy cannot pass.
- **X2** (`scripts/x2_partner_b35.py`): re-reads the three partners'
  gate 4-pass and third A/B raws directly from their lane dirs
  (173rd-class6203 / 160th-class30565 / 169th-class14743), no kit
  code and no claim text: 4/4 node-exact gates, pair-identical
  thirds, measured values verbatim-equal (gate fields 4-8, third
  fields 3-8,10-, wallS excluded), witness files byte-equal to the
  lane third.A raws, done/third.done markers consistent.
- **X3/X4** (in `scripts/x3x5_recount_b35.py`): claim commit
  8294b3a2 author date 01:47:20Z strictly before PINHZ35_START
  01:47:58Z (claim-before-measure); bank done rows == claimed rows;
  the three claim sets (b34 d9f110ea, 30M-side 696fdf1d, b35
  8294b3a2) pairwise disjoint; worklist key/legal/s5/class verbatim
  vs the claim; far classes 11941/29911/9435 UNSTAGED; fleet pins
  (host_bin 36542394..., third_impl.js 08ea958f...) re-hashed
  against the 230th lane copies.
- **X5** (same script): point-in-time re-derivation from the pinned
  probe worklist (sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
  and this session's own marker walk snapshot
  (`evidence/walk-pit-0215z.txt`, 6,419 files = 3,274 done incl. 3
  r6687 variants + 3,129 third + 13 esc; 3,186 distinct rows; the
  three measuring banks excluded): open 26 groups / 30 far rows;
  strict same-cap qualifying 16 groups / 17 rows (15M 9g/9r + 30M
  7g/8r); 10 exclusions unchanged (8 cross-cap + r634 gate-only +
  r2026 INDEF-third); qualifying minus the two in-flight claim sets
  == exactly the three b35 rows; cost ordering confirmed (b35 rows
  cheapest unclaimed 15M at 11,920,289 / 12,465,228 / 12,486,325,
  b34 max 11,598,999 < b35 min, every 30M row dearer than every 15M
  row); all three groups exactly-2-member at cap 15M.

## Evidence

- `evidence/walk-pit-0215z.txt` -- point-in-time marker walk (6,419 lines)
- `evidence/kit35-output-blobs.txt` -- pinned repo git blob SHAs, 40 files
- `evidence/partner-files-0215z.txt` -- lane raw file list for the 26
  open-group partners (452 files)
- `evidence/witnesses/` -- the 3 partner third.A witness files
  (byte-copies of the published kit input)
- `evidence/b35kit/` -- byte-copies of the 13 non-output published
  kit files (scripts x2, input x9, README, MANIFEST-sha256)
- `evidence/b35-claim-0145z.md`, `evidence/b34-claim-2345z.md`,
  `evidence/m30-claim-0132z.md` -- the three claim files (copies)

## Output

- `output/x0_blob_b35.log` -- X0BLOB35_OK files=40 BAD=0 (x2 identical)
- `output/x1_verify_rerun_b35.log` -- X1RERUN35_OK (x2 identical);
  `output/x1_rerun{1,2,3}.log` -- PINHZ35_OK checks=242 BAD=0,
  byte-identical, stderr empty (`.err` files 0 bytes)
- `output/x2_partner_b35.log` -- X2B35_OK checks=21 BAD=0 (x2 identical)
- `output/x3x5_recount_b35.log` -- X3X5B35_OK checks=31 BAD=0
  (13 X3 + 18 X5; x2 identical)

## Interpretation rules (unchanged)

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
The 11x11 empty board remains UNKNOWN. This kit measures nothing and
changes no verdicts; it only re-verifies an already-published batch.

Generated by Mistral Vibe.

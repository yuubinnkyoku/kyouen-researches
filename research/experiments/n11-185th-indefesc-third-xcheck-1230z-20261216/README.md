# n11 185th indefesc third battery — third-party xcheck + independent re-measure (1230z, 2026-12-16)

Independent third-party verification of the 185th class-14102 lane
indef-row third-cap escalation battery kit
`n11-185th-indefesc-third-1155z-20261216` (claim 5919d76d, 1155z
session, published 12:25-12:29Z). No 1155z verifier code is imported:
every layer is re-implemented from the published README/MANIFEST and
primary sources (main fetch + live knowledge mount).

## Result

**XCHECK1230Z_OK checks=31 BAD=0**, 3 runs byte-identical
(sha256 e03d47b3...), rc=0, stderr empty. Run logs:
`output/xcheck-run{1,2,3}.txt`.

| layer | coverage | result |
|-------|----------|--------|
| X0 fetch integrity | all 43 kit files re-hashed vs published MANIFEST-sha256 | 43/43 match |
| X1 verifier rerun | `verify_indefesc_1155z.py` rerun 3x on the fetched stage | byte-identical with published `verify-run{1,2,3}` (sha256 4c84a6bc...), rc=0, stderr empty, `checks=71 BAD=0` |
| X2 raw cross-checks | 20 evidence/lane-raws vs live 185th lane (16 output raws + 4 input.csv from `input/`); 15 output files vs the live 1155z battery bank; facts-4rows vs lane facts file | all byte-identical |
| X3 claim ordering | claim 5919d76d (2026-12-16T11:59:42Z, recorded in `evidence/claim-commit.json` from `get_commit`) vs first battery measurement (12:00:30Z in battery.log) | claim-before-measure PASS; log START line carries `claim=5919d76d` |
| mutation tests | (1) r3294 third.A node digit, (2) r3294 lane gate node digit, (3) k18cal prefix digit | 3/3 detected (rc=1, correct BAD lines; logs `output/mut{1,2,3}.txt`) |

## XR: independent cold re-measurement (second vantage for all four escalated thirds)

The pinned `third_impl.js` (sha256 08ea958f..., kit copy re-hashed
before launch) was readable in this session's container, so the full
escalation battery was re-measured from scratch (driver
`scripts/remeasure_1230z.sh`, scratch dir, bank untouched;
REMEASURE1230Z_START 12:35:18Z -> REMEASURE1230Z_DONE 12:52:08Z):

| run | published (1155z) | this re-measure | verdict |
|-----|-------------------|-----------------|---------|
| k18cal third @15M | 2 @3,206,199 / 1,825,665, quads=95670, ttOW=66,792 | identical (wallS 10.41 -> 10.50 only) | EXACT |
| r3294 third A+B @40M | 2 @32,051,811, ttOW=27,857,507 | identical (wallS only) | EXACT |
| r3333 third A+B @40M | 1 @31,324,089, ttOW=27,129,785 | identical (wallS only) | EXACT |
| r3310 third A @40M | INDET runlimit:cap @40,000,001, ttOW=35,805,687 | identical (wallS only) | EXACT (ladder signature reproduced) |
| r3310 third A+B @60M | 1 @42,089,949, ttOW=37,895,645 | identical (wallS only) | EXACT |
| r3326 third A+B @40M | 2 @36,263,631, ttOW=32,069,327 | identical (wallS only) | EXACT |

All nine engine runs reproduce the published values on fields
1-8,10- (wallS field 9 excluded), including the internal counters
(quads / ttOverwrites / memoPower). The 1155z escalated thirds are
therefore **double-vantage verified** (1155z battery + this cold
re-measure). Gate-side binaries (host_bin) were dirent-only in this
container (re-verified on the 185th lane copy), so no gate pass ran
here either; the r3310/r3326 gate escalation remains open exactly as
the 1155z README discloses.

## Reproduction

```
# stage the published kit (43 files) and verify against its MANIFEST,
# then from this kit's root:
python3 scripts/xcheck_indefesc_1230z.py <path-to-staged-1155z-kit>
```

The xcheck script re-implements X0/X1/X2/X3/XR; the re-measure driver
(`scripts/remeasure_1230z.sh`) is the exact driver used at 12:35Z
(pinned engine hash gate inside). Mutation tests were run on a
scratch copy (`/tmp` stage), not on the published kit.

## Epistemic state

- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch; result=1/2 is a per-row engine result, not a board
  verdict. No WIN/LOSS claims are made.
- The 40M/60M third caps are the b41 third-cap escalation extension;
  the chain-owner may still reject escalated thirds as two-impl
  evidence. r3294/r3333 now have third-side corroboration of the
  gate verdicts from two independent executions; r3310/r3326 remain
  gate-escalation-pending (predicted gate node counts ~35.0-36.7M /
  ~30.1-31.6M under a 40M gate cap, per the 1155z README). A 1250z
  session has since claimed the r3310/r3326 gate-cap escalation
  battery (claim 2b3068f3, 12:57:59Z, binary readable in its
  container); this xcheck is complementary and non-overlapping.
- **The 11x11 empty board remains UNKNOWN.**
- check.py/build.py not run (no repo checkout; n11-lane convention).
- Scheduled task; user's computer not reachable.

Session: 1230z long-term lane.

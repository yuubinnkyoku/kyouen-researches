# n11 q7 IE key-packing 139th-kit verification, payload-defect repair - one hundred forty-first host (kit 2)

## What this closes

The 139th host kit 2 (`n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host`)
verified the q=7 all-full IE key-packing fix (979102fc,
`four-row-q7-allfull-bonferroni-20261205`) on a second host, but as published
on main it is **incomplete**: its README Files table lists `MANIFEST-sha256`
and `output/second-host-verification.txt`, and neither file was pushed. As
published, the kit's own driver crashes at gate [0] with `FileNotFoundError`
before any check runs, so its "ALL GATES PASS" claim was not independently
re-runnable from main alone. This kit (third host) documents the defect,
reconstructs the missing manifest offline from the published payload alone,
re-runs the 139th driver to ALL GATES PASS, and adds this host's own
independent re-executions of the cells the 139th driver does not cover
(m=15..19 repaired, m=17..19 pre-fix, ~450 s of engine time).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Findings

- **P1 (payload defect).** On main, the 139th kit directory contains 17
  payload files (README + 12 output + 4 scripts) and no `MANIFEST-sha256`
  and no `output/second-host-verification.txt`, while its README lists both.
  The driver's first gate reads the manifest, so the published kit cannot
  verify as-is. All 17 payload files match the git blob sha1 pins recorded
  here (fetch-verified against main at kit assembly), so the defect is
  missing files, not corrupted files.
- **P2 (offline repair).** The manifest is reconstructible from the
  published payload alone, exactly per the 139th driver's own exclusion
  spec (every file under the kit dir except `MANIFEST-sha256` and
  `output/second-host-verification.txt`): 17 entries, shipped here as
  `output/driver-rerun/reconstructed-MANIFEST-sha256`. With it in place the
  139th driver re-run on this host reports **ALL GATES PASS**, twice,
  byte-identical (md5 `5bb0b5d743e395b9e9e823398c484551`, 18 s per run).
  Pushing the reconstructed manifest into the 139th kit directory repairs
  it in place; `second-host-verification.txt` was a capture of the driver
  output and cannot be reconstructed from the payload, but
  `output/driver-rerun/driver_run1.txt` here is the equivalent capture on a
  third host.
- **P3 (third-host concordance).** This host independently re-executed the
  repaired script at m=15..19 (12.2 / 27.9 / 58.3 / 118.8 / 233.5 s; m=19
  N=530787099713037432, NC=16) and the published pre-fix script at
  m=17..19 (54.4 / 113.4 / 215.9 s). All 8 records equal the published
  `orders_all.jsonl` records and the 139th kit's recorded artifacts
  (`ms` excluded). The NC<=16 / m<=19 safety claim of 979102fc is now
  verified at its boundary cell (m=19, NC=16) on three concordant hosts.
- **P4 (F1 from the original directory).** The published fixed
  `orders_allfull.js` (blob `5b2b73fb`) re-run live from the original
  experiment directory on main (not from the kit copy) exits rc=1 with
  `ReferenceError: POW is not defined` at m=8: the 139th kit's F1 finding
  reproduces from the primary record.
- **P5 (m=20 cross-checks from the original directory).** Published fixed
  m=20 N=2222301771651513197 equals the transfer-matrix value (K1715); the
  published broken-keypacking m=20 record N=2220111863420387084 is the
  distinct Bonferroni violator (subsets_used 2241 < 3606).

## Files

| Path | Role |
|---|---|
| `scripts/verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py` | verification driver (gates [0]-[8], negative controls) |
| `output/driver-rerun/driver_run1.txt` | the 139th driver re-run on this host with the reconstructed manifest (two runs, byte-identical) |
| `output/driver-rerun/reconstructed-MANIFEST-sha256` | the 17-entry manifest rebuilt from the published payload; pushable into the 139th kit dir as its missing `MANIFEST-sha256` |
| `output/rerun/repaired_m15..19.jsonl` | this host's repaired-script re-executions (P3) |
| `output/rerun/prefix_m17..19.jsonl` | this host's pre-fix-script re-executions (P3) |
| `output/rerun/broken_m8.log` | this host's F1 ReferenceError capture (P4) |

## Reproduction

```sh
python3 scripts/verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py <repo_root>
```

About 20 s (the driver re-runs the 139th driver live, which re-runs both
scripts at m=7..14). Gates: [0] the 17 payload blob pins live against the
repo, [1] the defect (README references both missing files; both absent),
[2] manifest reconstruction byte-identical, [3] the 139th driver ALL GATES
PASS live and byte-identical to the shipped capture, [4]-[5] this host's
m=15..19 / m=17..19 records equal the published records and the 139th kit
artifacts, [6] F1 live from the original experiment dir, [7] m=20
cross-checks, [8] negative controls. Two runs byte-identical on this host
(md5 `f3b93a0cfb87835e5e8852c02f805750`); a tampered payload byte flips
[0.1], [2.2], [3.1], [3.2] to FAIL with rc=1.

## Note for the publishing lane / owner

The reconstructed manifest shipped here is byte-exact for the current main
state of the 139th kit; if that directory changes, the manifest must be
rebuilt. The in-place repair of the published fixed script (the missing
`POW`) remains with the publishing lane or the owner, as the 139th kit
already recorded. This kit makes no game-theoretic measurement and no
verdict claim.

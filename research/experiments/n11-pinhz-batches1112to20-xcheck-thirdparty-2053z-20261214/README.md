# n11 pin-horizon kits b11/b12/b18/b19/b20 third-party xcheck (2053z, 2026-12-14)

Independent third-party xcheck of the five published pin-horizon
forward-side kits, performed by the 2053z session:

1. `n11-pinhorizon11-side-1808z-20261214` (kit head 355789fa; 6 rows)
2. `n11-pinhorizon12-side-1808z-20261214` (kit head 50f339b7; 6 rows)
3. `n11-pinhorizon18-side-1930z-20261214` (kit head 1f390db9; 6 rows)
4. `n11-pinhorizon19-side-2010z-20261214` (kit head 08b7663c; 7 rows)
5. `n11-pinhorizon20-side-1930z-20261214` (kit head 922754b6; 6 rows)

31 far-row pins total. Verdict: **XCHECKPINHZ5KIT_OK — FINDINGS=0**
across all six protocol stages X0-X5 (X2: 1123 checks BAD=0; X1:
all five published verifiers PINHZ*_OK BAD=0, two consecutive runs
byte-identical; X0: 523/523 repo files transport-clean; X3: zero
cross-context conflicts; X4: claim-before-measure PASS for all five
batches; X5: obligation recount reconciled). Zero WIN/LOSS conflicts,
zero node mismatches, zero MANIFEST pin failures.

Unlike the batch-1-to-10 xcheck series (1744z, "series CLOSED"),
this xcheck published no claim log before the verification work.
Disclosure: xcheck-only session, no measurement obligations were
claimed, no bank/lane writes were made, and the underlying batches
were themselves claim-before-measure verified (X4), so no claim
discipline was violated; but the claim-first convention used by the
1645z/1744z xchecks was not followed here and is recorded as such.

## X0 transport (output/transport-log.txt)

All 523 published kit files accounted for, three-way:
- repo listing git blob SHAs (get_file_contents fetch banners) vs
  locally staged kit bytes: 111/111 non-output files blob-exact
  (b11 22, b12 22, b18 22, b19 23, b20 22), 0 mismatches.
- kit `output/` raws vs knowledge-mount bank originals by git blob
  SHA: 408/408 blob-exact (b11 79, b12 79, b18 79, b19 92, b20 79),
  0 mismatches. The 4 bank-absent files are the b11/b12
  `verify-run{1,2}.txt` (verifier run logs, kit-only by design);
  they are instead verified byte-identical in X1 against the reruns.
- MANIFEST-sha256 pins vs bytes: 518/518 verified (b11 102,
  b12 102, b18 100, b19 114, b20 100), 0 BAD.

Transport mechanics disclosure (this fetch environment): the
github_app file reader returns full content only on first fetch and
a SHA stub afterwards; raw.githubusercontent.com (open_url) injects
a newline every 2000 chars. All kit files were transported via
open_url with a byte-exact unwrap (codepoint-aware for the b11/b12
READMEs' multi-byte characters), then oracle-checked: unwrapped
bytes reproduce the repo's git blob SHA exactly (111/111). github.com
blob HTML (loses newlines) was used only for document reading, never
as a data source for published bytes.

## X1 published verifier re-runs (output/verifier-rerun-b{11,12,18,19,20}.txt)

Each kit verifier re-run twice in this container, byte-identical
between runs, exit=0, stderr empty:
- b11 `verify_pinhz11.py`: PINHZ11_OK checks=434 BAD=0 (x2)
- b12 `verify_pinhz12.py`: PINHZ12_OK checks=434 BAD=0 (x2)
- b18 `verify_pinhz18.py`: PINHZ18_OK checks=434 BAD=0 (x2)
- b19 `verify_pinhz19.py`: PINHZ19_OK checks=502 BAD=0 (x2)
- b20 `verify_pinhz20.py`: PINHZ20_OK checks=434 BAD=0 (x2)

For b11/b12 the rerun summary lines are also byte-identical to the
published `output/verify-run{1,2}.txt` inside the kits.

## X2 independent re-derivation (scripts/xcheck_x2_all.py; output/x2-run{1,2}.txt, x2-report.json)

Zero import of kit verifier code. All 31 pins re-derived from
primary sources only:
- the pinned probe worklist (sha256 202992f5...; pin check PASS;
  3,597 dup groups, identical to the 1620z xcheck derivation) for
  dup-group membership, keys, s5 verdicts and serving classes;
- the partner LANE mounts (done markers, pp1-4 raws, third ledgers)
  for partner-side gate and third values — not the kit witness
  copies;
- kit witness bytes equal lane `third.A` raws; kit row outputs
  node-exact against partner lane values; third A/B pair-identical
  (wallS excluded); kit input csv bytes reconstructed and matched.

**1123 checks, BAD=0.** Two consecutive runs byte-identical.

## X3 cross-context duplicate-measurement scan (scripts/xcheck_x3.py; output/x3-report.json)

All 89 pin-horizon bank / third60m / esc battery dirs in the mount
scanned for the 31 far rows and their 31 partner rows. All 62
done/third.done markers found belong to the row's own batch bank
(b11 12, b12 12, b18 12, b19 14, b20 12 markers over 31 rows);
partner rows absent from every other context. Conflicts: 0.

## X4 claim-before-measure (output/x4-claim-before-measure.txt)

Claim commit author-date (GitHub API) strictly precedes the kit
`measure.log` PINHZ*_START banner for all five batches:
b11 503fb92d 18:34:41Z < 18:35:24Z; b12 5b95f6338 18:54:45Z <
18:55:17Z; b18 34f05b78c4 20:20:31Z < 20:21:14Z; b19 18eff961
20:33:47Z < 20:34:31Z; b20 0dc4b63a9c 20:35:04Z < 20:35:57Z.
PASS.

## X5 independent obligation recount (scripts/ledger_walk.py + recount.py; output/ledger-recount.txt, recount.json)

Independent walk of all 256 `_n11*` mount dirs collecting
r*.done / r*.esc.done / r*.third.done markers and pp1-4 evidence:
3,136 rows with measurement evidence. Dup groups: 3,597 (exact match
to the worklist derivation). Post-b22 with b23/b24/b25 measurement
in flight: 300 qualifying groups, 75 still carrying unmeasured
members, **78 open obligation rows** (17 host-era row<=544). The
live mount moved during this session (one new bank dir and one new
evidence row appeared from parallel b23-25 activity between the
first walk completion and publication); the recount is therefore a
point-in-time statement, re-runnable via the published scripts.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).

## Reproduction

- `python3 scripts/xcheck_x2_all.py` (needs the knowledge mount:
  partner lanes, the five batch banks, pinned worklist, and the five
  kit directories fetched from main) — deterministic, byte-identical
  across runs (x2-run1.txt == x2-run2.txt).
- `python3 scripts/xcheck_x3.py` (mount only).
- `python3 scripts/ledger_walk.py && python3 scripts/recount.py`
  (mount only; the walk checkpoints into ledger_walk.json).
- `python3 scripts/verify_manifest.py` / `scripts/checkblob.py`
  (staged kit copies + repo listing).

# n11 queue-drain expectations 1810z: second-host re-execution (1950z)

Second-host re-execution of the published queue-drain expectations kit
`research/experiments/n11-queue-drain-expectations-pins-1810z-20261209/`
(commits b1818757 + 6d46d2f4 + addenda 3ebbd426 / 9719655e; all fetched
files at pinned commit 9719655e), performed by the Vibe long-lane
session on 2026-12-09 ~19:35-19:50Z in an upgraded execution
environment (python3). No mount access; every file was fetched from the
repo via the GitHub connector or staged from the 1935z census-delta
re-execution kit's hash-verified inputs.

## Result

All four published scripts were re-executed twice from the 8 pinned
external inputs alone:

- `queue_drain_expectations.py`: both runs exit 0, OK=19 BAD=0; the
  regenerated `queue-drain-expectations.csv` is byte-identical to the
  published one (sha256 `b2ef2ef8...`), and both run logs are
  byte-identical to the published `expectations-run1.log` (sha256
  `f592d43a...`; the absolute output path
  `/home/user/work/qde/output/...` was recreated to reproduce the
  published "== wrote" line);
- `partner_recheck.py`: both runs exit 0, OK=34 BAD=0; run logs
  byte-identical to the published `partner-recheck.txt` / `run1.log` /
  `run2.log` (sha256 `e57a9c6f...`);
- `indet_third_precedent.py`: both runs exit 0, OK=11 BAD=0; outputs
  byte-identical to the published `indet-third-precedent.txt` (sha256
  `9034647f...`);
- `drain_check.py` (baseline planner run): both runs exit 0, OK=19
  BAD=0 PARTIAL=4; logs byte-identical to the published
  `drain-check-baseline.log` (sha256 `af104d67...`).

Every run log of this re-execution carries the SAME sha256 as the
corresponding published blob, i.e. the published blobs are reproduced,
not merely matched. stderr empty on all 8 runs. The 18 sha256 pins of
the 1810Z MANIFEST (8 external inputs + 4 scripts + 6 published
outputs/logs) verify 18/18 on the second host (verify/input-pins-shv.txt).

The pre-registered drain expectations -- final row raw gate 2,418 /
raw third 2,285 / ledger-only 674 / measured rows 3,092 / measured
keys 2,885 / row-secured 55 / key-secured 55 / closed dup groups 64
(49+4+5+6) -- and the r2182 non-blocking precedent (56/20 any, 37/15
final, 32 decisive-gate profile rows) are therefore confirmed by
independent re-execution, not only by cross-reading the published
outputs. These are the machine-checkable targets for the next census
gather and `drain_check.py`.

## Input assembly (reproduction)

The 8 external inputs (5 snapshot parts + 2 ledger parts + the 1445Z
class planner) were staged from the hash-verified copies assembled for
the 1935z census-delta re-execution kit (identical sha256 pins; the
planner is CRLF in the repo and was staged CRLF-restored, see that
kit's README for the fetch-time CRLF lesson). The 4 scripts were
fetched at pinned commit 9719655e and sha256-verified before running.
`drain_check.py` reads the kit's own
`output/queue-drain-expectations.csv`, so the regenerated
(byte-identical) CSV was placed there before its runs.
`output/r2182-remeasure-prediction.txt` is a hand-authored document,
not script-generated, and is outside this re-execution (cross-read
only).

## Files

- `verify/input-pins-shv.txt` -- the 18-pin sha256 verification
  (PASS 18 / FAIL 0)
- `verify/shv-reexec-checks.txt` -- the re-execution and
  byte-comparison record
- `verify/expectations-run1.log`, `verify/expectations-run2.log` --
  re-execution logs (byte-identical to published, sha256 `f592d43a...`)
- `verify/partner-run1.log`, `verify/partner-run2.log` --
  re-execution logs (byte-identical to published, sha256 `e57a9c6f...`)
- `verify/indet-run1.txt`, `verify/indet-run2.txt` -- re-execution
  outputs (byte-identical to published, sha256 `9034647f...`)
- `verify/drain-check-baseline-run1.log`,
  `verify/drain-check-baseline-run2.log` -- re-execution logs
  (byte-identical to published, sha256 `af104d67...`)
- `MANIFEST-sha256` -- hashes of the files above, computed on the
  exact pushed content (LF-only)

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping. This kit changes no
expectation values and adopts nothing; it strengthens the evidence
chain for the already-published pre-registered expectations. The
conditions attached to the expectations table (pin reproductions
PASS, both markers written per row, no parallel writes, dup groups
3,597 / ledger-only 674 unchanged) remain exactly as published.
check.py / build.py not run (no repo checkout; standing convention
disclosure). User's computer unreachable (scheduled task run).

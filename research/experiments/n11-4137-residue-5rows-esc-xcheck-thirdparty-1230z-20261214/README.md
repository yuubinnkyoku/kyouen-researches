# Third-party xcheck of the class-4137 residue 5-row 60M esc kit (1215z) — XCHECK PASS

Cross-lane third-party re-verification of
`research/experiments/n11-4137-residue-5rows-60m-esc-1215z-20261214`
(published 12:16-12:18Z by the 1215z long-term-lane session; closes the
last five OPEN residue rows r2319 / r2321 / r2324 / r2325 / r2331 of
class-4137 and thereby the class-4137 residue). This xcheck ran in a
fresh sandbox (1230z long-term-lane session, x86-64), with no lane
mount and no knowledge-bank work dirs: every input was fetched from
main and re-hashed locally before any check.

## X1 transport (independent implementation)

All 110 files listed in the target kit's `MANIFEST-sha256` were fetched
from main and verified with `sha256sum -c`: **110/110 OK, 0 mismatch,
0 missing**. The same check is re-derived inside `xcheck_5rows.py` (T0)
so the published run logs carry the per-file PASS lines.

## X2 published verifier re-run

`verify_esc_5rows.py` (fetched from main, sha256-pinned by the target
kit manifest) was executed twice against the fetched kit:
**ESC5ROWS_OK=193 BAD=0, exit 0, both runs byte-identical, and
byte-identical to the published `output/verify-run1.txt`** (sha256
502fa1da123bbcfec0e1130ee28e3439ae073e5d28a98bee1ff32145ebd86fb1).
Copies of both re-runs are pinned here as
`output/verify-rerun1.txt` / `verify-rerun2.txt` with exactly that
sha256.

## X3 independent re-implementation (xcheck_5rows.py, 541 checks)

`scripts/xcheck_5rows.py` was written from scratch for this session and
does NOT reuse `verify_esc_5rows.py` code. It re-derives the full
protocol from the kit files plus two reference files fetched from main
(pinned here under `reference/`):

- T0 transport: 110 per-file sha256 + manifest-count check.
- T1 variant derivation (beyond the published verifier): the 1002z
  watcher `esc_one.sh` fetched from
  `n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213` has
  **git blob sha1 a3e70325a9da92558f28642fe89523a0b9f00510** (computed
  locally as sha1("blob <len>\0" + bytes)), matching the documented
  source pin; the kit variant hashes to the documented
  d50bd9dd33479bdcd01485874a8ea32f880bf67262626bf0fd490c4449041ae7;
  and after stripping comment lines, deleting the `BIN=` assignment and
  mapping the staged-BIN token and the bank `W=` path back to the
  original tokens, the variant is **byte-identical to the original** —
  i.e. the only differences are the disclosed W=/BIN= plumbing, the
  gate/third decision logic is unchanged.
- T2/T3 facts cross-check (beyond the published verifier): the 5 rows'
  key/legal are taken from the 1105z lane-completion kit's
  `rows2276-2331-facts.txt` (not from the verifier's embedded
  constants) and matched against every input CSV.
- T4/T5 lane side: 15M/30M gate batteries 4/4 node-exact with
  stones=5, is_or=0, budget, key/legal, wall_s>0 and `# replay_done`
  on every pass raw (per-pass checks beyond the published verifier);
  expected results incl. r2331 resolved 2 @26,347,125 at 30M; `.done`
  markers; third INDET ladder (result=0, nodes=cap+1, runlimit:cap)
  and `.third.done` markers.
- T6/T7 esc side: 60M gate 4/4 node-exact + `.esc.gate` for the four
  full rows; third A/B pairs node-identical (wallS excluded) with
  row-id, stones, legal, key checks on both sides.
- T8 two-impl agreement + `.esc.done` marker forms (r2331 gate taken
  from the lane 30M verdict).
- T9 esc.log: last START mode / bin pin 36542394eb3f7ab0 / key/legal;
  gate-verdict line (full rows) or lane-gate-verdict line (r2331
  thirdonly); DONE agrees-with-gate; tail free of CONFLICT /
  empty-output / NOT_NODE_EXACT (the disclosed 11:15Z noexec lines,
  the r2331 11:12Z and r2325 12:08Z silent deaths, and the r2325
  12:09Z bogus-INDET incident all precede the last START of their
  rows, consistent with the README disclosure).
- T10 node ratios 1.1835-1.2060 inside the historical band.

Result: **XCHECK5ROWS_OK=541 BAD=0**, exit 0, two runs byte-identical
(`output/xcheck-run1.txt` / `xcheck-run2.txt`).

One verifier-side bug during development is disclosed: the first
draft required an esc-side `gate result` line for r2331, which is a
thirdonly row and logs a lane gate verdict line instead; fixed before
any publication, no false PASS/BAD ever emitted (the first draft's
single BAD was this implementation bug, not a kit defect).

## Limits (explicit)

This xcheck re-derives the harvest and its internal consistency from
the published files; it does NOT re-execute the underlying df-pn lane
or esc computations (host_bin / third_impl.js runs). All rows remain
adoption-pending scratch; the class-4137 fold is chain-owner-only.
The r2328 == r7026 forward dup pin obligation is untouched by this kit.

## Epistemic state

No new mathematical claims. **11x11 empty board UNKNOWN (unchanged).**
No verdict consumed; WIN/LOSS adjudication is chain-owner only; nodes
are df-pn ledger counts, not distances; INDET is not a draw.
check.py / build.py not run (no repo checkout in the sandbox; n11-lane
convention). The user's computer is unreachable (scheduled-task
execution).

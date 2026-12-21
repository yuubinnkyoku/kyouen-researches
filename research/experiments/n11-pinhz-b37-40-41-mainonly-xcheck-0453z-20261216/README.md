# n11 pin-horizon b37+b40+b41 main-only xcheck kit (third independent verification) — 0453z session, 2026-12-16

Main-only third-party cross-verification of the three pin-horizon
forward-side kits, by a session that took no part in creating any of
them and had **no access to the knowledge mount** (scheduled-task run:
`file_system`/knowledge mount unreachable). Everything checked here
was fetched byte-exact from main via the GitHub API (git blob SHA
verified at fetch, 118/118 identical, `evidence/fetch-blobs.json`)
and re-verified with an implementation written from scratch for this
kit (`scripts/mainonly_xcheck.py`; neither the published kit verifier
code nor the 0419z xcheck script code was read or used).

Targets (all published on main before this session):

- **b37** `n11-pinhorizon37-crosscap-0321z-20261216`
  (original claim 00593845, reclaim claim 8c5987ae)
- **b40** `n11-pinhorizon40-crosscap-0338z-20261216` (claim 07a523ff)
- **b41** `n11-pinhorizon41-indefesc-0350z-20261216` (claim 715c1da2)
- **0419z xcheck kit** `n11-pinhz-b37-40-41-xcheck-0419z-20261216`
  (the published second-chain verification, 547 checks BAD=0) — used
  here as a cross-agreement oracle, not as code
- **x5 closeout kit** `n11-pinhz-x5-closeout-0329z-20261216`

## Layer results (`MAINONLY_OK checks=181 BAD=0`, 3-run byte-identical, stderr empty)

- **M0** (manifests): all 5 kit MANIFEST-sha256 re-hashed locally,
  b37 34 + b40 34 + b41 32 + 0419z 75 + x5 4 entries, bad=0. Zero-byte
  files (empty `.err` etc.) re-created locally and verified against
  the sha256 of the empty stream (`e3b0c442...`).
- **M1** (fetch integrity): 118 fetched files' git blob SHAs
  recomputed locally and compared to the SHAs recorded at fetch time
  (`evidence/fetch-blobs.json`), bad=0. The 0419z kit's own
  `evidence/main-listings.json` (103 files, captured on main at
  04:19Z) re-checked against this session's fetches: no drift between
  the 0419z capture and the 0453z fetch. All four claim documents
  fetched both at their claim commit (via `sha`-pinned API reads) and
  at current main: at-commit blob == kit `claims-atcommit` blob ==
  kit `claims-main` blob for all four claims.
- **M2** (independent re-derivation, b37/b40/b41): driver sha256 ==
  pinned (29b6155a / 38b8579d / b2f08caf), fleet pins
  (host_bin 36542394..., third_impl.js 08ea958f...) present in every
  driver; per-row gate batteries 4/4 node-exact with the driver-pinned
  ledgers (b37 r8793 `88,0,15000000,1,14248170`, r43784
  `80,0,15000000,1,14413212`; b40 r27534/r39955 both
  `83,0,15000000,1,14993767`, same key 1155314076268625920:128,
  3-member r1768 group); third A/B pairs node-identical (fields
  1-8,10-, wallS excluded); b37 split-origin shape (original pp1/pp2
  wallS 28, reclaim pp3/pp4 wallS 65, node-exact); b41 escalation
  ladder re-derived (r2026 third@40M result=1 nodes=34,311,625 clean,
  no 60M files; r30015 gate 15M `90,0,15000000,0,15000000` INDET then
  30M `90,0,30000000,1,29074428` decisive, third@40M pair-identical,
  far==partner escalated third, cross-impl verdict agreement,
  third/host ratio 1.180 in band [1.10,1.30]); input.csv printf form;
  worklist lines lo/hi/legal agree; stderr files 0 bytes; claim
  commit date strictly before the measure.log START line for all four
  claims.
- **M3** (claims): committer dates == pinned, claim-before-measure,
  scope mentions, pinned worklist sha256 prefix (where the claim cites
  it), fleet pins (where the claim cites them), UNKNOWN disclosure
  present in all four claims, claim commit SHAs recorded in
  `evidence/claim-commits.json`.
- **M4** (walks): walk-index-0419z.txt 6,576 lines = std 3,381 +
  third 3,177 + esc 13 + variant 5 (r2026.third.esc.done classified
  variant per the 0419z convention); walk-index-0354z.txt 6,562 =
  3,374 + 3,171 + 13 + 4; delta +14 = b41 bank +3 (r30015.done,
  r30015.third.done, r2026.third.esc.done) + 185th class-14102 lane
  +11 (r3284-r3289.done, r3284-r3288.third.done), 0 removed; r3338
  NOT marked (r634 group far row still open); x5closeout log verdict
  `X5CLOSEOUT_OK checks=24 BAD=0`.
- **M5** (cross-agreement with the published 0419z chain-2): all 18
  0419z output logs (x1-b37, x1-b40, x1-b41, x2, x3x4, x5 × 3 runs)
  byte-identical within each triple, verdict lines match the
  published kit README (PINHZ37 79 / PINHZ40 77 / PINHZ41 71 /
  X2PARTNER 166 / X3X4CLAIM 40 / X5CURRENT 34 / X5CLOSEOUT 24, all
  BAD=0), and every ledger/node value independently re-derived by
  THIS kit's M2 appears verbatim in the 0419z X2 log. No discrepancy
  between this implementation and the published chain-2 is known.

## Epistemic status

- **User PC unreachable (scheduled-task run)**: nothing on the
  user's machine was read or changed this session.
- **Knowledge mount unreachable**: mount-dependent layers are NOT
  executable this session and are explicitly NOT claimed here:
  X1-style rerun of the published kit verifiers, X2-style partner
  lane raw reads (lane dirs live on the mount), fleet binary
  re-hash, and pinned-worklist sha re-verification against the
  mount copy. This kit verifies the same facts from main-published
  artifacts only.
- `check.py`/`build.py` not run (no repo checkout; customary
  disclosure).
- **The 11x11 empty board remains UNKNOWN.** All gate/third results
  above are per-row df-pn gate outcomes at pinned node caps, NOT
  board verdicts; WIN/LOSS adjudication is chain-owner-only. The
  r634 group (far r3338) remains open; the 185th class-14102 lane
  launched 04:10:00Z by the 0419z session is not harvested here.

## Contents

- `scripts/mainonly_xcheck.py` — the verifier (run from repo root:
  `python3 research/experiments/n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216/scripts/mainonly_xcheck.py <root>`)
- `output/xcheck-run{1,2,3}.log` + `.err` — triple run, byte-identical,
  stderr empty, rc=0
- `evidence/fetch-blobs.json` — 118 git blob SHAs recorded at fetch
- `evidence/claim-commits.json` — 4 claim commit SHAs, dates, blob SHAs

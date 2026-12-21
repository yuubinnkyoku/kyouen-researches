# n11 pin-horizon 30M-side xcheck kit (0253z session, 2026-12-16)

Third-party xcheck of the published 30M-side kit
(`research/experiments/n11-pinhorizon-30m-side-0132z-20261216/`,
output f17b381e + completion ce286cc8 + session log d7597b6f,
original claim 696fdf1d), produced by the 0253z continuation session.
This closes the xcheck coverage of all three pin-horizon batches
measured today: b34 (kit 4b637ae5..859910eb), b35 (kit
12e429da..69231a10), and the 30M side (this kit).

The 30M-side batch is the clean single-session batch: 8 far
unmeasured rows in 7 duplicate-key groups, all measured at partner
cap 30M in one session (PINHZ30M_START 01:39:56Z, DONE 02:21:52Z,
rc=0), no orphan reclaim, no bank file-loss incident. The kit's own
verifier (PINHZ30M_OK checks=609) was published with the kit; this
xcheck independently re-derives every layer from primary sources.

## Layers (818 checks total, BAD=0: X0 105 file comparisons + X1 609 verifier checks (one canonical run of 3 byte-identical reruns) + X2 56 + X3/X4 42 + X5 6)

- **X0** `scripts/x0_blob_30m.py` ->
  `X0BLOB30M_OK files=105 BAD=0 nonbank=2`: every one of the 105
  bank-backed published kit output files is byte-exact against the
  append-only bank, verified by git blob SHA against the fresh
  GitHub API directory listing recorded in
  `evidence/main-output-listing.txt` (107 entries; the 2 non-bank
  entries x5-run1.log / x5-run2.log are the 0132z session's own
  X5-lite run logs, kit-only artifacts, byte-preserved in
  `evidence/30mkit/` and covered by the published MANIFEST).
  Erratum this session: an earlier hand-assembled listing copy (not
  shipped) carried a 41-char sha for r57244.third.done (extra '3' at
  byte 30) and produced a false BAD against a byte-identical bank
  file; the shipped listing is the unmodified API response. Lesson:
  never transcribe listing shas by hand.
- **X1** `scripts/x1_verify_rerun_30m.sh` ->
  `X1RERUN30M_OK runs=3 checks=609 BAD=0 stdout-byte-identical
  stderr-empty`: the published verifier re-run 3 times on an
  independently staged kit (bank outputs + the 30 non-output kit
  files shipped verbatim in `evidence/30mkit/`, fetched from main
  this session and git-blob-SHA-verified at fetch time). The
  verifier's S0 layer re-checks all sha256s against the published
  MANIFEST, so the staging is self-validating.
- **X2** `scripts/x2_partner_30m.py` ->
  `X2B30M_OK checks=56 BAD=0`: partner ledgers (r1654, r824, r992,
  r2067, r732, r2025, r1008) re-read from their lane dirs on the
  knowledge mount; all eight rows' gate fields4-8 and third fields
  2-8,10- are verbatim-equal to the partners (node-exact), third
  A/B pairs identical, witness files byte-equal to the lane third.A
  raws, done/third.done markers consistent.
- **X3/X4** `scripts/x3x4_claim_30m.py` ->
  `X3X4B30M_OK checks=42 BAD=0`: claim-before-measure (claim commit
  696fdf1d committer date 01:38:44Z, single file = the claim doc,
  verified via GitHub API this session; claim doc on main
  byte-identical to the 696fdf1d version; PINHZ30M_START 01:39:56);
  bank rows == claimed 8-row set; 30M claim set disjoint from b34
  and b35 claim sets; probe worklist sha256 == claim pin
  202992f5...; worklist key/legal/s5/class verbatim vs the claim
  disclosure (8 rows); all eight far-row classes UNSTAGED; fleet
  pins re-hashed (host_bin 36542394eb3f7ab0..., third_impl.js
  08ea958ff59c3234...); measure.log bin/third pins == fleet pin
  prefixes; all 7 partner ledger strings verbatim vs the claim
  text; X4: row START order == cheapest-first group-complete
  (r41097, r57155, r48689, r57244, r31481, r37333, r44392, r59388);
  30M partner gates ascending in claim order; min 30M partner gate
  16,292,851 > max 15M 12,486,325.
- **X5** `scripts/x5_current_30m.py` ->
  `X5B30M_OK checks=6 BAD=0`: current-state re-derivation from a
  fresh marker walk (`evidence/walk-cur-0253z.txt`, 02:53:55Z,
  6,471 marker lines = done 3,300 + third 3,155 + esc 13 + 3 r6687
  variant lines; 3,206 distinct marked rows): all 17 post-b33
  qualifying far rows (b34 6 + b35 3 + 30M 8) carry done markers,
  so the same-cap qualifying obligation set is fully discharged;
  the sibling b36 cross-cap session additionally closed
  r16166 / r36032 / r54199 (groups of partners r1020 / r2037 /
  r2055); remaining open set == 7 groups / 10 far rows, partners
  {634, 740, 1033, 1632, 1749, 1768, 2026}, exactly the 10
  exclusions minus the three b36-closed groups; the 30M bank holds
  done + third.done for all 8 rows.

## State note

After b34 + b35 + 30M + b36, every same-cap qualifying pin
obligation of the 1530z pin-horizon forward-side series is
discharged, and 3 of the 8 cross-cap exclusion groups are closed
too. The remaining open set (7 groups / 10 far rows) consists
entirely of known hard exclusions: 5 cross-cap groups (partners
r740, r1033, r1632, r1749, r1768) whose partners were measured at a
different cap, the gate-only group r634, and the INDEF-third group
r2026. Advancing further requires either cross-cap re-measurement
of those partners or a protocol decision; no cheap same-cap lane
remains.

## Reproducibility

All scripts run from the kit root on a machine with the knowledge
mount at `/home/user/knowledge/kyouen-research` (no network needed;
the GitHub-side listings, the claim docs, the walk snapshot and the
non-output kit files are shipped in `evidence/`). `MANIFEST-sha256`
pins every file in this kit except itself.

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
The 11x11 empty board remains UNKNOWN. check.py/build.py not run (no
repo checkout; customary disclosure). PC unreachable (scheduled
task).

Generated by Mistral Vibe.

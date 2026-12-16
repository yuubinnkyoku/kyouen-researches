# n11 pin-horizon b36 (cross-cap) xcheck kit (0311z session, 2026-12-16)

Third-party xcheck of the published b36 cross-cap kit
(`research/experiments/n11-pinhorizon36-crosscap-0250z-20261216/`,
claim a921473f 02:35:07Z, measurement PINHZ36_START 02:35:30Z),
produced by the 0253z continuation session's next stage. This closes
the xcheck coverage of all four pin-horizon batches measured today:
b34 (kit 4b637ae5..859910eb), b35 (kit 12e429da..69231a10), the 30M
side (kit 08136158..885604a1), and b36 cross-cap (this kit).

The b36 batch is the first cross-cap closure batch: three far rows of
the three cheapest exactly-2-member cross-cap groups (r16166/r36032/
r54199, partners r1020/r2037/r2055), each measured at the partner's
cap structure (gate @15M, third @30M). The kit's own verifier
(PINHZ36_OK checks=107) was published with the kit; this xcheck
independently re-derives every layer from primary sources.

## Layers (195 checks total, BAD=0: X0 40 file comparisons + X1 107 verifier checks (one canonical run of 3 byte-identical reruns) + X2 18 + X3/X4 24 + X5 6)

- **X0** `scripts/x0_blob_b36.py` ->
  `X0BLOB36_OK files=40 BAD=0 nonbank=0`: every one of the 40
  published kit output files is byte-exact against the append-only
  bank, verified by git blob SHA against the fresh GitHub API
  directory listing recorded in `evidence/main-output-listing.txt`
  (40 entries, all shas 40 hex chars, listing saved verbatim from the
  API response per the 30M-kit erratum lesson). The b36 kit output
  contains no kit-only non-bank artifacts.
- **X1** `scripts/x1_verify_rerun_b36.sh` ->
  `X1RERUN36_OK runs=3 checks=107 BAD=0 stdout-byte-identical
  stderr-empty`: the published verifier re-run 3 times on an
  independently staged kit (bank outputs + the 10 non-output kit
  files shipped verbatim in `evidence/36kit/`, fetched from main
  this session and git-blob-SHA-verified at fetch time). The
  verifier re-reads the partner lane raws and the pinned worklist
  from the knowledge mount independently and re-hashes the driver
  against its published sha256 pin, so a corrupted evidence copy
  cannot pass silently.
- **X2** `scripts/x2_partner_b36.py` ->
  `X2B36_OK checks=18 BAD=0`: partner ledgers (r1020, r2037, r2055)
  re-read from their lane dirs on the knowledge mount; all three
  rows' gate fields4-8 and third fields 2-8,10- are verbatim-equal to
  the partners (node-exact), partner third A/B pairs identical,
  done/third.done markers consistent with the measured results.
- **X3/X4** `scripts/x3x4_claim_b36.py` ->
  `X3X4B36_OK checks=24 BAD=0`: claim-before-measure (claim commit
  a921473f committer date 02:35:07Z, single file = the claim doc,
  verified via GitHub API this session; claim doc on main
  byte-identical to the a921473f version; PINHZ36_START 02:35:30);
  bank rows == claimed 3-row set; b36 claim set disjoint from b34,
  b35 and 30M claim sets; probe worklist sha256 == claim pin
  202992f5...; worklist key/legal verbatim vs the claim table
  (3 rows); all three far-row classes UNSTAGED; fleet pins re-hashed
  (host_bin 36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...);
  measure.log bin/third pins == fleet pin prefixes; all 3 partner
  gate strings and third field-prefixes/nodes verbatim vs the claim
  text; X4: row first-START order == claim order cheapest-first
  (r16166, r36032, r54199); partner gates ascending in claim order
  (13,472,132 / 13,531,166 / 13,664,306).
- **X5** `scripts/x5_current_b36.py` ->
  `X5B36_OK checks=6 BAD=0`: current-state re-derivation from a
  fresh marker walk (`evidence/walk-cur-0311z.txt`, 03:11:59Z, 6,471
  marker lines = done 3,300 + third 3,155 + esc 13 + 3 r6687 variant
  lines; 3,206 distinct marked rows; methodology identical to the
  0253z walk: _n11* dirs, r*.done markers): the walk is
  byte-identical to the 02:53:55Z walk shipped with the 30M xcheck
  kit (no marker churn between the two walks); all 3 b36 rows carry
  done markers and the b36 bank holds done + third.done for all 3
  rows; no regression of the 17 post-b33 qualifying same-cap far
  rows; remaining open set == 7 groups / 10 far rows, partners
  {634, 740, 1033, 1632, 1749, 1768, 2026}, exactly the 10 exclusions
  minus the three b36-closed groups.

## Measurement-session notes re-verified this xcheck

- The published kit discloses a 4-invocation resume history (bash
  timeout mid-r36032 gate; container death mid-r36032 third.A with
  the completed third.A accepted by the resume check and then
  verified node-identical against the fresh third.B of the next
  invocation, i.e. cross-run reproducibility; a deadline invocation
  completing r36032; a final invocation completing r54199 and
  PINHZ36_DONE rc=0). The measure.log START lines are consistent
  with this history: r36032 was started 3 times and every attempt
  re-produced the identical gate ledger (result=2, nodes=13,531,166,
  4/4 node-exact) before the third stage completed; the X4
  first-START-order check uses first occurrences only.
- r16166.input.csv is a disclosed printf-style regeneration (the
  original was lost with a session WORK dir); the verifier checks it
  against the driver's row table, and X1 re-ran that check 3 times.

## State note

After b34 + b35 + 30M + b36, every same-cap qualifying pin obligation
of the 1530z pin-horizon forward-side series is discharged, and 3 of
the 8 cross-cap exclusion groups are closed too. The remaining open
set (7 groups / 10 far rows) consists entirely of known hard
exclusions: 5 cross-cap groups (partners r740, r1033, r1632, r1749,
r1768), the gate-only group r634, and the INDEF-third group r2026.
Advancing further requires either cross-cap re-measurement of those
partners or a protocol decision; no cheap same-cap lane remains.

## Reproducibility

All scripts run from the kit root on a machine with the knowledge
mount at `/home/user/knowledge/kyouen-research` (no network needed;
the GitHub-side listing, the claim docs, the two walk snapshots and
the 10 non-output kit files are shipped in `evidence/`).
`MANIFEST-sha256` pins every file in this kit except itself.

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
The 11x11 empty board remains UNKNOWN. check.py/build.py not run (no
repo checkout; customary disclosure). PC unreachable (scheduled
task).

Generated by Mistral Vibe.

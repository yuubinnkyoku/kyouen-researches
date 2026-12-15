# n11 pin-horizon batches 23-28 xcheck: independent replication + F1 replication (0021z, 2026-12-15)

Third-party xcheck of the six published pin-horizon forward side
batch kits b23-b28 (2026-12-14), developed independently by the 0021z
long-lane session BEFORE observing that the parallel 0001z session
had published a same-scope xcheck at 00:31Z (kit
research/experiments/n11-pinhz-b23-28-xcheck-0001z-20261215/, commit
e961e1a539; log research/log/2026-12-15-n11-pinhz-b23-28-xcheck-0001z.md,
commit 74ab2adbdc). This kit is therefore published as an INDEPENDENT
REPLICATION with a second implementation, plus two layers the 0001z
session did not run (X5-lite selection consistency and F1-REPLICATION),
not as a duplicate of their kit. All shared results agree.

Checked kits:

- batch 23 kit 56982f3e + af1571c7 (2050z session, claim f6d5f4255)
- batch 24 kit 7f058e1c + 232f3204f (2010z session, claim 83b21a1d)
- batch 25 kit 98132dd3 + 812fd224 (2050z claim a37e670f95, 2225z
  ORPHAN-RECLAIM publication, reclaim claim 909bfc2582)
- batch 26 kit 2a56b8eb + 1c69755b (2010z claim 80c9468793, 2225z
  ORPHAN-RECLAIM publication, reclaim claim 909bfc2582)
- batch 27 kit 79d9d16e + 5249c8e2 (2115z session, claim b4f69a39)
- batch 28 kit c5473f34 + a7c7103b (2139z session, claim 57bca96ae1)

Run by the 0021z long-lane session (2026-12-15) WITHOUT the knowledge
mount (the user's computer was unreachable for this scheduled run), so
this is the 2053z X0-X5 xcheck protocol adapted to a no-mount session.
FINDINGS: 0 on b23-b28 themselves. The 0001z finding F1 (b16/1530z
double measurement) is INDEPENDENTLY REPLICATED here (see the
F1-REPLICATION layer below); no new findings beyond F1.

## Layers

- X0 transport (output/transport-verify.log, scripts/
  verify_transport_2328.py): all six kits fetched from main at HEAD
  5e25107b2f0b78d136ffe3dc03ce5d6100debbea via the GitHub MCP
  get_file_contents (first fetch per file; empty .err files cannot be
  fetched through the MCP schema and were created locally, then
  verified against the empty-blob git SHA constant). Every file's
  git blob SHA-1 recomputed from the fetched bytes matches the GitHub
  directory listing pinned in evidence/listing-bNN.json: 606/606
  files (101 per kit), 600/600 MANIFEST-sha256 content pins (100 per
  kit, MANIFEST itself not self-pinned), zero extra files.
  TRANSPORT2328_OK files=606 bad=0 man=600 manbad=0.
- X1 published-verifier re-run (output/verifier-rerun.log): each kit's
  own published verifier re-run twice, rc=0 both runs, byte-identical
  output pairs, empty stderr all 12 runs:
  PINHZ23_OK 434 / PINHZ24_OK 444 / PINHZ25_OK 430 / PINHZ26_OK 430 /
  PINHZ27_OK 434 / PINHZ28_OK 444, all BAD=0. These match the
  publishers' claims exactly.
- X2-lite independent re-derivation (scripts/xcheck_pinhz2328.py,
  output/xcheck-run1.log + xcheck-run2.log): a from-scratch checker
  with ZERO kit-code import re-derives every pin from the kit files
  and the published claim logs (research/log/
  2026-12-14-n11-pinhorizonNN-side-claim-*.md, which pin the expected
  partner ledgers verbatim). Per row (36 rows): worklist-lines
  exactly-2-member with string-exact dup key (no numeric key
  comparison anywhere, 1731z awk-precision erratum 83cf1608
  protocol), claim-table key/s5/legal agreement, input.csv agreement,
  gate.fields4-8 == claim gate pin, 4 replay passes node-exact and
  equal to the gate, done marker agreement, third.A and third.B each
  == claim third pin (pair identity), witness == claim third pin
  (partner-side agreement), third.done marker agreement, WIN/LOSS form
  agreement across done/witness/claim, 4 empty .err per row, third
  legal agreement. Per kit: single START, SKIP-only resume tail, no
  CONFLICT token, no crash tokens, per-row log lines agreeing with the
  raws. Cross-kit: 36 distinct row ids, kit row set == claim row set.
  XCHECKPINHZ2328_OK checks=1448 BAD=0, two runs byte-identical,
  empty stderr.
- X4 claim-before-measure: claim commit author dates fetched via the
  GitHub API this session and pinned in the script; all six claims
  strictly precede their PINHZnn_START (b23 21:06:54Z < 21:07:17Z,
  b24 21:12:02Z < 21:12:27Z, b25 21:26:58Z < 21:27:23Z,
  b26 21:33:38Z < 21:33:56Z, b27 21:58:38Z < 21:59:10Z,
  b28 22:15:21Z < 22:16:15Z). The b25/b26 reclaim claim 909bfc2582
  (22:36:33Z) is publication-side and post-DONE by design
  (orphan-reclaim, b13/b17 precedent).
- X5-lite selection consistency: the 2225z obligation recount ranking
  (research/log/2026-12-14-n11-pinhorizon-obligation-recount-2225z.md)
  cross-checked against the batch 29/30/31 claim logs: the cheapest
  12 recount rows are exactly the b29+b30 claimed rows and the next 6
  entries are exactly the b31 claimed rows (the r2244
  exactly-3-member group discharged in one batch, both far members).
  This confirms the b29/b30/b31 claim selections against the
  published recount, from repo data only. The 0001z session listed
  this layer as mount-dependent and did not run it; the 0021z variant
  needs only published repo data.
- F1-REPLICATION (scripts/xcheck_f1_replication.py, output/
  f1-replication-run1.log + run2.log): independent third-party
  verification of the 0001z finding F1 from repo data only. F1 says
  the 1530z batch and the b16 batch both measured r19133 and r52025
  (double measurement, accounting miss). This session fetched the two
  kits' raws for both rows (20 files, evidence/f1/{b16,z1530}/,
  transport-verified by recomputed git blob SHA-1 against the pinned
  GitHub directory listings evidence/f1/listing-*-output.json) and
  both published claim logs (evidence/f1/claims/). Result: done /
  gate.fields4-8 / third.done byte-identical across kits
  (r19133 gate `82,0,15000000,2,546705`, r52025 gate
  `81,0,15000000,2,791879`), third.A/third.B node-exact across kits
  on fields 1-8,10- (wallS field 9 excluded; wallS itself differs,
  confirming independent runs), both claim logs claim the same rows
  (r19133==r1029, r52025==r1065) with the same pinned partner
  ledgers that the raws reproduce. F1REP_OK checks=126 BAD=0, two
  runs byte-identical. F1 REPLICATED: node-exact agreement, no
  verdict conflict, double-measurement accounting miss confirmed.
  Consequence for accounting: the b16 batch's six-row discharge and
  the 1530z batch's three-row discharge overlap on these two rows;
  any obligation recount must count r19133/r52025 once.

## NOT checked this session (disclosed)

- X3 mount-side conflict scan (bank/lane marker walk) and UNSTAGED
  class verification against lane directories: impossible without
  the knowledge mount (computer unreachable this run).
- Partner lane raws were not re-read from the mount; the two
  partner-side sources used are the claim pins and the kit witness
  files, which agree with each other and with the measured raws on
  every row.
- b29/b30 kits are NOT xchecked here: the publishing 2245z session is
  still active (batch 31 claim ce36327d02 23:43:24Z in flight, kit
  not yet published at this session's check ~00:50Z); per the 2053z
  settling convention they remain third-party xcheck targets for a
  later session. b31 likewise once published.
- The obligation recount itself was not re-derived (mount markers
  unavailable); only its published ranking was cross-checked.

## Transport lesson (new, this session's fetch environment)

get_file_contents fails with "The upstream answered with a result
that does not match the MCP schema" for EMPTY files (all 144 .err
files across the six kits). Handling: create empty files locally when
the listing size is 0 and verify with the git blob SHA oracle (empty
blob e69de29bb2d1d6434b8b29ae775ad8c2e48c5391). All 144 empty files
verified. Non-empty files returned full text on first fetch with
exact length matches; the 60-second run_typescript budget cuts large
fetch batches mid-write, so idempotent resume (skip files already on
disk) with per-file blob SHA verification is the reliable pattern.

## Reproduction

Fetch the six kit directories and the claim logs from main, then:

    python3 scripts/verify_transport_2328.py <kits-root> <evidence-dir>
    python3 scripts/xcheck_pinhz2328.py <kits-root> <repo-research-log>
    python3 scripts/xcheck_f1_replication.py <this-kit-root>

Expected: TRANSPORT2328_OK files=606 bad=0 man=600 manbad=0,
XCHECKPINHZ2328_OK checks=1448 BAD=0 (byte-identical across runs),
and F1REP_OK checks=126 BAD=0 (byte-identical across runs). The F1
script is self-contained: all its inputs are pinned under
evidence/f1/ (raws, listings, claim log copies fetched from main at
the session HEAD recorded in the listings).

## Epistemic state (disclosed)

result=1/2 are per-row df-pn gate results, NOT board verdicts;
verdicts are not consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner-only. The standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).

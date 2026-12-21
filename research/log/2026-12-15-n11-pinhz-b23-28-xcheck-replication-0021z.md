# n11 pin-horizon b23-b28 xcheck session log: independent replication + F1 replication (0021z, 2026-12-15)

Long-lane session 0021z (2026-12-15). Scheduled run WITHOUT the
knowledge mount: the user's computer was unreachable for this run
(scheduled task without the desktop app), so no bank/lane markers, no
df-pn measurement, no orphan-reclaim capability. All work below is
repo-side only, from main at HEAD 5e25107b2f0b78d136ffe3dc03ce5d6100debbea
(start of session; re-checked before each push).

## Scope decision

At session start the un-xchecked pin-horizon kits were b23-b30
(b11/b12/b18-b22 were xchecked by the 2053z session, b29/b30 were
published 23:13/23:37Z by the still-active 2245z session, and b31 was
claimed 23:43:24Z (ce36327d02) and in flight). Per the 2053z settling
convention (xcheck only after the publishing session settles), this
session xchecked the six settled kits b23-b28 and left b29/b30/b31
for a later session. Batch 31 status at ~00:50Z: claim published, kit
not yet published; the DONE marker is mount-side and not visible
without the mount, so orphan-reclaim judgement (45-min threshold
post-DONE) is deferred to the next mount-enabled session.

## Results (FINDINGS: 0 on b23-b28; F1 replicated, no new findings)

- X0 transport: 606/606 git blob SHA-1 match, 600/600 MANIFEST-sha256
  pins match, zero extra files, 144 empty .err files verified against
  the empty-blob constant. TRANSPORT2328_OK files=606 bad=0 man=600
  manbad=0 (scripts/verify_transport_2328.py, evidence/listing-bNN.json
  pin the GitHub directory listings).
- X1 published-verifier re-run: PINHZ23_OK 434 / PINHZ24_OK 444 /
  PINHZ25_OK 430 / PINHZ26_OK 430 / PINHZ27_OK 434 / PINHZ28_OK 444,
  all BAD=0, rc=0, two runs each byte-identical, stderr empty all 12
  runs. Matches the publishers' claims exactly.
- X2-lite independent re-derivation (zero kit-code import):
  XCHECKPINHZ2328_OK checks=1448 BAD=0, two runs byte-identical,
  stderr empty. Per-row: worklist exactly-2-member string-exact dup
  keys, claim-key agreement, gate 4/4 node-exact vs claim pins, third
  A/B pair-identical vs claim pins, witness agreement, WIN/LOSS form
  agreement (12 WIN-form rows b23 r20991, b24 r46456/r8558,
  b25 r20826/r3627/r21015, b26 r13336/r19965/r20741,
  b27 r16666/r10856, b28 r40053/r45102 all reproduce their partners'
  forms; the other 24 rows LOSS-form), third.done/done markers,
  empty .err. Per-kit: single START, SKIP-only resume tails, no
  CONFLICT tokens, log lines agree with raws. Cross-kit: 36 distinct
  rows, kit row sets == claim row sets.
- X4 claim-before-measure: 6/6 claims strictly precede their STARTs
  (margins 23/25/25/18/32/54 s; claim commit author dates fetched via
  the GitHub API this session and pinned in the xcheck script).
  b25/b26 reclaim claim 909bfc2582 is publication-side post-DONE by
  design (orphan-reclaim precedent b13/b17).
- X5-lite selection consistency: the 2225z obligation recount ranking
  cross-checked against the b29/b30/b31 claim logs from repo data
  only: recount top-12 == b29+b30 rows exactly, recount next-6 ==
  b31 rows exactly (r2244 exactly-3-member group, both far members in
  one batch). The b29/b30/b31 claim selections are consistent with
  the published recount.
- F1-REPLICATION: the 0001z finding F1 (the 1530z batch and the b16
  batch both measured r19133 and r52025; double measurement,
  accounting miss) independently verified from repo data only:
  20 raw files fetched from both kits (transport-verified by git
  blob SHA-1 against pinned directory listings) plus both claim
  logs. done/gate/third.done byte-identical across kits, third.A/B
  node-exact across kits on fields 1-8,10- (wallS differs,
  independent runs confirmed), both claims claim the same rows with
  the same partner ledger pins that the raws reproduce.
  F1REP_OK checks=126 BAD=0, two runs byte-identical. No verdict
  conflict (node-exact agreement); the miss is accounting-only:
  obligation recounts must count these two rows once.

## Parallel-session collision (disclosed)

While this session's b23-b28 xcheck was being assembled, the parallel
0001z session published a same-scope xcheck at 00:31:35Z/00:31:42Z
(kit research/experiments/n11-pinhz-b23-28-xcheck-0001z-20261215/,
commit e961e1a539; log research/log/
2026-12-15-n11-pinhz-b23-28-xcheck-0001z.md, commit 74ab2adbdc).
Their results (X0 606/606, X1 6/6 with identical check counts, X2LITE
1098 BAD=0, X4 6/6) agree with this session's independent
implementation on every shared layer. This session's work was
developed independently (different X2-lite implementation, 1448
checks) and is published as a REPLICATION plus two layers 0001z did
not run: X5-lite selection consistency (they listed it as
mount-dependent; the repo-data variant needs no mount) and the
F1-REPLICATION above (their X3LITE produced F1; this session
re-verified F1's substance from the two kits' raws and claim logs).
No duplicate finding: this session adds no new finding beyond F1,
which it confirms.

## New transport lesson (this session's fetch environment)

get_file_contents fails with "The upstream answered with a result
that does not match the MCP schema" for EMPTY files (all 144 .err
files). Handling: create empty files locally when the listing size is
0 and verify via the git blob SHA oracle (empty blob
e69de29bb2d1d6434b8b29ae775ad8c2e48c5391). Non-empty files return
full text on first fetch with exact length matches. The 60-second
run_typescript budget cuts large fetch batches mid-write; idempotent
resume (skip files already on disk) plus per-file blob SHA
verification is the reliable fetch pattern. No file needed the
open_url fallback this session.

## Disclosures

- No mount: X3 conflict scan, UNSTAGED lane-dir verification, partner
  lane raw re-read, and recount re-derivation were NOT performed.
  The two partner-side sources used (claim pins, kit witnesses)
  agree with each other and with the measured raws on every row.
- b29/b30/b31 kits not xchecked (publisher session active; settling
  convention). Next session with mount access should also check the
  b31 orphan-reclaim threshold.
- Verifier re-runs and the independent checker ran on the fetched
  byte-exact copies (X0-verified), not on a git checkout.
- check.py/build.py not run (no repo checkout, standing disclosure).

## Epistemic state

result=1/2 are per-row df-pn gate results, NOT board verdicts;
verdicts not consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner-only. The standard 11x11 empty board remains
UNKNOWN. No measurement was started by this session; no claim was
issued (xcheck-only, no mount writes, no obligations reserved).

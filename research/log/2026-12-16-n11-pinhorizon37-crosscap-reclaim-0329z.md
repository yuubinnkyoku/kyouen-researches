# n11 pin-horizon batch 37 (cross-cap) orphan-reclaim session log — 0329z session, 2026-12-16

The 0253z continuation session claimed batch 37 (claim 00593845,
03:21:13Z), completed r8793 (== r1632 partner ledger), and died
mid-write on r43784 pp3 at 03:26:08Z (181-byte partial: two header
lines, no replay line). This session detected the orphan, reclaimed
and completed the batch. Kit:
`research/experiments/n11-pinhorizon37-crosscap-0321z-20261216/`
(34 files + MANIFEST-sha256, MANIFEST own sha256
c93d7402d5b89ebbff9d35f1ef1eb1dd905a58e5e86741aae97aa2174e79b661).

## Timeline (UTC)

- ~03:41 b37 bank silence noticed (last write 03:26:08; 15+ min,
  far beyond the 300s cap-time criterion). r43784 pp3.out confirmed
  as a 181-byte partial (vs 279B complete passes); pp1/pp2 complete
  and both == the partner r1033 gate ledger.
- 03:43:13 main HEAD 7f932f6d checked: no batch-37 kit, reclaim, or
  session log published; the parallel 0315z continuation was actively
  publishing batches 38-39 in the same window, so the silence was not
  a repo-wide outage.
- Partner ledgers re-read independently this session: r1632 from
  `_n11-171st-class16008-lane/output/r1632.*` (gate
  88,0,15000000,1,14248170; third fields 3-8,10- verbatim), r1033
  from `_n11-160th-class30565-lane/output/r1033.*` (gate
  80,0,15000000,1,14413212; third fields 3-8,10- verbatim). Bank's
  completed r8793 row verified against the r1632 ledger (gate
  fields 4-8 and third fields 3-8,10- both byte-equal).
- 03:43:59 reclaim claim 8c5987ae pushed (claim-before-measure).
- 03:44:12 reclaim driver START (setsid): r8793 SKIP (done); r43784
  pp3 re-run (partial overwritten, node-exact vs pp1/pp2), pp4
  fresh, gate 4/4, third A/B pair @30M.
- 03:48:44 PINHZ37R_DONE (2 rows: r8793 SKIP + r43784 measured).
- Kit staged from the bank immediately after completion; verifier
  PINHZ37_OK checks=79 BAD=0 x3 byte-identical, stderr empty.
- Published: output commit c8508521 (27 files), completion commit
  af5df2c0 (input 4 + scripts 2 + README + MANIFEST, 8 files).
  Fetch-back: 70 kit files (b37+b40 kits) verified against locally
  computed git blob SHAs, 0 mismatches, 16 empty .err files via the
  git empty blob SHA.

## Results (both rows partner-matched, PINHZ37_CONFLICT 0)

| far row | partner | gate @15M | third @30M |
|---|---|---|---|
| r8793 (original session) | r1632 | 88,0,15000000,1,14248170 result=1 GATE_PARTNER_MATCH | nodes 16,791,979 THIRD_PARTNER_MATCH |
| r43784 (pp1/pp2 original, pp3/pp4+third reclaim) | r1033 | 80,0,15000000,1,14413212 result=1 GATE_PARTNER_MATCH | nodes 17,100,117 THIRD_PARTNER_MATCH |

The reclaim re-run of pp3 reproduced the same replay line as the
original session's pp1/pp2 (cross-run node-exactness across two
sessions and a container death). Reclaim driver
`measure_pinhz37r.sh` sha256
29b6155aee96fec710d87621dacda43aba1f63a28af4afcd805d209db1991a14,
reconstructed deterministically from the published b36 cross-cap
driver with the batch-37 row table and PINHZ37R log tags (b34
reclaim precedent); appends to the original session's measure.log,
never rewrites it. Fleet pins unchanged.

## Lessons re-confirmed

- Orphan detection: bank silence far beyond the 300s cap time plus a
  partial mid-write output file is decisive; the 181B partial (same
  size class as the r61005 pp2 incident) is the signature of a
  mid-write container death.
- Reclaim protocol held: latest-main check for a competing reclaim,
  independent partner-ledger re-read, bank completed-row verification,
  claim-before-measure, resume-safe driver (completed passes skipped,
  partial re-run).
- The verifier's resume-shape expectations (START r43784 count 2,
  SKIP r8793 count 1, both START markers) were counted from the
  actual combined log line by line, not assumed (b33/b34 lesson).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
No win/loss claims are made. check.py/build.py not run (no repo
checkout, per convention). PC unreachable (scheduled task run).
The 11x11 empty board remains UNKNOWN.

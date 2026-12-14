# n11 pin-horizon batch-4 kit third-party xcheck outcome (1744z session, 2026-12-14)

Closes claim 5759c694 (17:57Z). Target: the 1615z pin-horizon batch-4
kit (orphan-reclaim publication 0b1639c87) — the only kit of the
pin-horizon series without a third-party xcheck.

## Outcome: XCHECKPINHZ4KIT_OK checks=176 BAD=0, FINDINGS 0

- X0 transport: 85/85 MANIFEST-sha256 pins verified against fetched
  published bytes (20 zero-byte .err via empty-file sha256 + published
  listing size 0); 66/66 durable-bank files byte-identical (cmp) to
  the published output raws.
- X1 published verifier rerun: PINHZ4_OK checks=330 BAD=0 x2
  byte-identical, equal to the published verify-run1/2.txt, stderr
  empty.
- X2-X6 independent re-derivation (zero import): worklist dup groups
  exactly-2-member (string-exact), gate 4-pass node-exact, third A/B
  pair-identical, partner lane raws re-read from the mount re-match
  all five rows full-field, claim-pinned ledgers (1f1f2565) all match,
  witnesses byte-equal, claim-before-measure ordering holds
  (15:51:31Z < 15:56:52Z), orphan-reclaim ordering holds
  (16:03:14Z < 16:49:17Z), measure.log hygiene exact (27 lines, no
  extra blocks, byte-equal to the bank copy), README table agrees.
- FINDINGS: none. The 1645z XCHECKPINHZ4BANK_OK (130 checks)
  conclusion is independently reproduced at the kit level.
- Self-disclosure: one pre-publication bug in the xcheck script
  (line-count formula omitted the DONE line → false BAD on a correct
  log) was fixed before publication; no false PASS at any point.

Kit: research/experiments/n11-pinhorizon4-kit-xcheck-thirdparty-1744z-20261214/
(8 files incl. machine-generated MANIFEST-sha256).

## Session context (1744z long-term lane session)

- Fleet: all four lane drivers healthy under the 1731z reclaim
  (relaunched ~17:37Z, deadline 19:36Z): lane4725 r2362+, lane6239
  r2466+, lane8247 r2586+, lane5596 r2442-r2443 (queue tail) at
  17:45-17:53Z observation.
- 1731z session claimed pin-horizon batch 8 (d7019977f, 17:47:28Z)
  and is measuring (r52541 GATE_PARTNER_MATCH at 17:50:32Z observed);
  its group-structure erratum 83cf1608a (r54221 group exactly-2-member)
  was independently confirmed by this session via string-grep of the
  pinned worklist before the erratum was read.
- Batch 7 (claim 732867d2, 1620z session) is orphan-dead: the bank
  _n11-pinhorizon7-side-1620z-20261214-bank is empty (no measure.log,
  driver never started; owner container reset). 45-min threshold from
  the claim: 18:10:17Z. This session re-verified all five batch-7
  partner ledgers from the lane raws (r2094/r1499/r2081/r2101/r2255,
  all gate 4/4 + third pair-identical, values identical to the claim
  pins) and staged a resume-safe hardened reclaim driver
  (_n11-pinhorizon7-reclaim-1744z-20261214-prep/measure_pinhz7r.sh)
  for the post-threshold reclaim.
- 1745z session claimed the 1730z cap-slice Pell audit xcheck
  (fff33b23e, 17:48:56Z) — no overlap with this session.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).

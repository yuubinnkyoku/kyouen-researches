# Session log addendum: n11 pin-horizon kits b21/b22 third-party xcheck, second leg (2053z, 2026-12-14)

Second leg of the 2053z xcheck session (first leg: b11/b12/b18/b19/b20,
kit ca49201a, log 632465d7). Target: the two kits published after the
first leg's verification work — batch 21 (2010z session, kit
8f90518a + 54fa64ee) and batch 22 (2050z session, kit 1aae66aaf +
06a630aa), both fully published (kit + session log) before this xcheck
started. Published as
`research/experiments/n11-pinhz-batches2122-xcheck-thirdparty-2053z-20261214`
(commit f03146a1).

## Verdict

**XCHECKPINHZ2122_OK — FINDINGS=0** over 12 far-row pins:

- X0 transport: 202/202 repo kit files accounted for (44/44 non-output
  fetched bytes git-blob-exact via get_file_contents first-fetch;
  158/158 output raws blob-exact vs their batch banks
  `_n11-pinhorizon21-side-2010z-20261214-bank` /
  `_n11-pinhorizon22-side-2050z-20261214-bank`; MANIFEST pins
  200/200 OK). Unlike b11/b12, these kits carry no verify-run
  outputs, so nothing is bank-absent.
- X1 verifier re-runs: PINHZ21_OK checks=445 BAD=0, PINHZ22_OK
  checks=434 BAD=0, each two consecutive runs byte-identical,
  exit=0, stderr empty.
- X2 independent re-derivation (same independent implementation,
  zero kit imports, partner values re-read from LANE mounts
  including the first pin-horizon use of the 163rd-class34948
  lane): 436 checks BAD=0, two runs byte-identical.
- X3 cross-context scan (89 dirs): all 24 far-row markers in their
  own banks only; partner rows absent elsewhere; conflicts 0.
- X4 claim-before-measure: b21 claim 57ec7316 20:47:37Z < START
  20:48:06Z; b22 claim 879798eba 20:53:21Z < START 20:53:57Z. PASS.
- X5: shared with the first leg (78 open rows point-in-time
  recount; the b21/b22 discharges are part of the walked ledger).

## Cross-leg notes

- The b21 row set now has three independent derivations converging
  node-exactly: the 2010z measurement, the 2050z selection-time
  re-derivation (disclosed in the b22 claim), and this xcheck's X2.
- Remaining un-xchecked pin-horizon kits after this leg: b23, b24,
  b25, b26+ (b23-25 kits published by the 2050z/2010z sessions
  during this session's run; batch 26 claimed by 2010z at 21:33Z and
  measured after it — xcheck deferred until their publishing
  sessions are quiescent, per the claim-fence etiquette).

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).

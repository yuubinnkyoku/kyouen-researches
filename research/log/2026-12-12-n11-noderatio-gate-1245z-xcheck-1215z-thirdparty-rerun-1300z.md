# 2026-12-12 n11 noderatio gate 1245z xcheck 1215z third-party rerun (1300z long-lane session)

Session: long-term lane, 2026-12-12 ~12:44-13:0xZ. This session began
as an independent third-party verification of the 1245z operational
gate kit (9a810522). All local verification work completed (transport
7/7 pin match, 4/4 reruns byte-identical, full independent
re-derivation of S1/S2 with own code). The pre-push latest-main
re-fetch then detected that the 1215z parallel session had published
its own gate xcheck kit at 12:45:59-12:47:22Z
(n11-noderatio-gate-1245z-thirdparty-xcheck-1215z-20261212, commits
7a83d5ea..ebff19ba, log d2a0b3ef). Per the established protocol the
duplicate publication was abandoned and the session pivoted to
verifying the 1215z xcheck kit itself (4th occurrence of the
pre-push pivot pattern: 0730z, 0840z, 1210z, now 1300z).

## Result: the 1215z xcheck kit is sound and fully reproducible

- R1 transport: their 7 kit artifacts re-hashed, all pins match;
  their fetched/ subtree pins equal this session's own
  independently-fetched copies of the 1245z gate kit (byte-identity
  of the whole chain repo -> 1245z publisher -> 1215z fetched -> this
  host).
- R2 their independent_loo.py rerun x2: byte-identical to their
  transcripts (126da1f7...), exit 1 as designed; all 13 OK facts
  reproduce (LOO boundary = exactly 3 pinned rows).
- R3 gate selftest/screen reruns from their fetched/ layout:
  byte-identical to the published gate transcripts, exits 0/0/1/1.
- R4 their erratum independently confirmed with own code: census-form
  z of 216th-class5746 r5426 = 3.8618 -> rounds to 3.86, not the
  1245z README prose 3.87. Value-for-value agreement (n=56,
  x=1.24266, mean 1.17032, pstdev 0.018733). Immaterial to gate
  operation.
- R5 this session's own full-law independent implementation (written
  before reading the gate script body) re-derives S1 completely:
  2474/25/152/2297, 0 out-of-band, 0 census-form FLAG-Z, 46 lanes
  means [1.1361,1.1846] sds [0.0099,0.0193], LOO = the 3 pinned rows,
  demo PASS/PASS/FLAG-POOLED/FLAG-POOLED. This adds an axis the 1215z
  kit does not have (their independent code covers only LOO +
  erratum; S1 was verified via the published script's own output).
- Disclosed: this session's first independent draft (sample sd,
  gate-only near-cap) did NOT reproduce the counts
  (nearcap=10/clean=2439/10 LOO rows) - a wrong-rule reproduction,
  not a kit defect; the documented rules (near-cap = third OR gate
  >= 99% cap, population sd) reproduce everything. Recorded so future
  verifiers do not mistake a rule mismatch for a defect.

The operational gate now has three independent confirmations
(publisher 1245z, xcheck 1215z, rerun 1300z) and is fit for
screening future lane rows (r6891+, r6921 completion,
r6927/r6936/r6942, MUTUAL r6896==r6951) once the mount refreshes.

## Kit

`research/experiments/n11-noderatio-gate-1245z-xcheck-1215z-thirdparty-rerun-1300z-20261212/`
(13 files: README, MANIFEST-sha256, 3 scripts, 10 transcripts; inputs
referenced by pin, not re-transported).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result fields are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances. The
node-ratio gate is an implementation-difference screening heuristic,
not a verdict instrument. check.py/build.py not run (no repo
checkout; n11-lane convention). The user's computer was not
reachable (scheduled task run). Lanes read only; no driver launched.

## Other session work (same session)

- (8,14)@24 colfull6 sym long run for the position(8) lower bound
  launched in this container at 12:46Z (engine byte-identical to the
  published colfull6 kit, calibrations reproduced: (3,6)@9 sym 43n,
  (5,11)@15 sym 111,396n). See the fastlane knowledge entry for
  recovery instructions.

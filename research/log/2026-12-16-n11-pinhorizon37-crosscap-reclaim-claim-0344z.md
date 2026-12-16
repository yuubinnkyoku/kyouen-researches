# n11 pin-horizon batch 37 (cross-cap) orphan reclaim claim (0344z, 2026-12-16)

Claimed by the 0329z long-lane session (same session as the batch 40
claim 07a523ff). Reclaim of the orphaned batch 37 (original claim
00593845, 0253z continuation session).

## Orphan evidence (b31/b34 precedent criteria)

- Original claim 00593845 pushed 03:21:13Z (claim-before-measure held
  by the original session: START 03:21:39Z per the bank measure.log).
- Bank last write 03:26:08Z: r43784.15000000.pp3.out is a 181-byte
  PARTIAL write (two header lines only, no replay line, no
  replay_done) -- mid-write death of the measuring process. Silence
  since: 18+ minutes at reclaim time, far beyond the 300s cap-time
  criterion (b31 precedent 9885d92b, b34 reclaim 536b151b).
- No batch-37 kit, reclaim, or session-log publication on main as of
  HEAD 7f932f6d (03:43:13Z). The parallel 0315z continuation
  published batches 38-39 in the same window (25501e7f, 9b29d39f,
  3e1160ec, be412085, 7f932f6d), so main activity is live and the
  0253z session's silence is not a repo-wide outage.

## Bank state at reclaim (verified this session against lane raws)

- r8793: fully done (gate 4/4 node-exact + third A/B pair @30M
  node-identical). Re-verified independently this session against
  the partner r1632 lane raws (_n11-171st-class16008-lane):
  gate fields 4-8 == 88,0,15000000,1,14248170 (4/4 partner
  agreement re-read); third fields 3-8,10- ==
  5,88,88,1,16791979,9277993,1153202979583823872,16384,clean,
  quads=95670,ttOverwrites=12597675,memoPower=22 (partner A/B pair
  identical). No re-measurement needed; the reclaim driver SKIPs it.
- r43784: pp1/pp2 complete (279B each, replay_done, stderr empty) and
  both == the partner r1033 gate ledger; pp3 partial (181B, will be
  re-run by the resume-safe driver); no pp4; no gate aggregate; no
  third side.

## Reclaim scope

Finish r43784 only: re-run pp3 (partial), run pp4 fresh, gate
4/4 aggregate, third A/B pair @30M, partner comparison. Driver
reconstructed deterministically from the published batch-36 cross-cap
driver (research/experiments/n11-pinhorizon36-crosscap-0250z
-20261216/scripts/measure_pinhz36.sh) with the batch-37 row table
(b34 reclaim precedent: reconstruction, sha256 pinned in the kit
MANIFEST), BANK/WORK constants and PINHZ37R log tags; the original
session's measure.log is appended to, never rewritten.

## Partner ledger (re-read verbatim this session)

r43784 == r1033 group (key 1155314076268625920:128 is NOT this
group; r43784 key is 1155173304957403136:1081344, legal 80):

| far row | partner | key (lo:hi) | legal | partner gate @15M | partner third @30M |
|---|---|---|---|---|---|
| r43784 | r1033 | 1155173304957403136:1081344 | 80 | 80,0,15000000,1,14413212 | 5,80,80,1,17100117,9628484,...,clean (nodes 17,100,117) |

Partner lane: _n11-160th-class30565-lane (output/r1033.15000000
.pp1-4.out, output/r1033.third.A/B.30000000); gate 4/4 agreement and
third A/B pair identity re-verified before pinning. Full verbatim
third ledger pinned in the driver:
5,80,80,1,17100117,9628484,1155173304957403136,1081344,clean,
quads=95670,ttOverwrites=12905813,memoPower=22.

## Protocol (cross-cap extension of the dup-pin standard, unchanged)

- Far-row gate: 4 independent fresh-cold passes @15M node-exact on
  replay fields 4-8, compared verbatim against the partner gate ledger
  (partner gate cap is 15M).
- Far-row third: pinned third_impl.js A/B pair @30M, node-identical on
  fields 1-8,10- (wallS excluded), compared against the partner third
  ledger (partner third cap is 30M).
- Empty/short/corrupt output is a HARD ERROR, never an INDET.
- Resume-safe: fully-done rows skipped; completed gate passes and
  completed third sides skipped (pp1/pp2 of r43784 are replay_done-
  complete and will be skipped; the partial pp3 re-runs).
- Keys are compared as strings only (1731z erratum 83cf1608).
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same pins as batches 31-40 and the 30M side).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
The 11x11 empty board remains UNKNOWN.

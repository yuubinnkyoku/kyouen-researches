# n11 pin-horizon batch 37 (cross-cap) kit with orphan reclaim — 2026-12-16

Second cross-cap closure batch of the pin-horizon forward side,
completed by an orphan reclaim. Original claim (claim-before-measure):
`research/log/2026-12-16-n11-pinhorizon37-crosscap-claim-0321z.md`
(commit 00593845, 2026-12-16T03:21:13Z, 0253z continuation session;
driver START 03:21:39Z). Reclaim claim:
`research/log/2026-12-16-n11-pinhorizon37-crosscap-reclaim-claim-0344z.md`
(commit 8c5987ae, 2026-12-16T03:43:59Z, 0329z session; reclaim driver
START 03:44:12Z).

## Orphan and reclaim

The original session died mid-write on r43784 pp3 at 03:26:08Z
(181-byte partial: two header lines, no replay line, no replay_done).
Bank silence 18+ minutes at reclaim time, far beyond the 300s
cap-time criterion (b31 precedent 9885d92b, b34 reclaim 536b151b).
No batch-37 kit or reclaim on main at reclaim time (HEAD 7f932f6d,
03:43:13Z). Bank state at reclaim, verified this session against
lane raws: r8793 fully done (gate 4/4 + third pair, == partner r1632
ledger); r43784 pp1/pp2 replay_done-complete and == partner r1033
gate ledger; pp3 partial (re-run by the reclaim driver); pp4 fresh.

## Scope (two exactly-2-member cross-cap groups)

| far row | partner | key (lo:hi) | legal | gate @15M | third @30M |
|---|---|---|---|---|---|
| r8793 | r1632 | 1153202979583823872:16384 | 88 | 88,0,15000000,1,14248170 (result=1) | 5,88,88,1,16791979,9277993,...,clean (nodes 16,791,979) |
| r43784 | r1033 | 1155173304957403136:1081344 | 80 | 80,0,15000000,1,14413212 (result=1) | 5,80,80,1,17100117,9628484,...,clean (nodes 17,100,117) |

Both far rows UNSTAGED (serving classes 32729 / 19752). Partner lane
raws re-read this session from `_n11-171st-class16008-lane/output/
r1632.*` and `_n11-160th-class30565-lane/output/r1033.*`; 4-pass
agreement and third A/B pair identity re-verified per partner before
pinning.

## Results (both rows partner-matched, zero conflicts)

- r8793 (original session): GATE_PARTNER_MATCH + THIRD_PARTNER_MATCH.
- r43784 (pp1/pp2 original session, pp3/pp4 + third reclaim
  session): GATE_PARTNER_MATCH + THIRD_PARTNER_MATCH. The reclaim
  re-run of pp3 reproduced the same replay line as pp1/pp2
  (cross-run node-exactness).

## Protocol

Cross-cap extension of the dup-pin standard (unchanged from b36):
gate 4-pass @15M node-exact on replay fields 4-8 vs partner gate
ledger; third A/B pair @30M node-identical on fields 1-8,10- (wallS
excluded) vs partner third ledger. Empty/short/corrupt output is a
HARD ERROR, never an INDET. Resume-safe (fully-done rows and
completed passes skipped; the partial pp3 re-ran). Keys compared as
strings only (1731z erratum 83cf1608). Fleet pins: host_bin
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Verification

`scripts/verify_pinhz37.py` run 3 times against the staged kit and
primary sources only (bank copy incl. the original session's r8793
raws and r43784 pp1/pp2, partner lane raws re-read independently,
pinned probe worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
reclaim driver sha256 pin, both claim-before-measure orderings):
PINHZ37_OK checks=79 BAD=0, three runs byte-identical, stderr
empty. Reclaim driver `scripts/measure_pinhz37r.sh` sha256
29b6155aee96fec710d87621dacda43aba1f63a28af4afcd805d209db1991a14,
reconstructed deterministically from the published batch-36 cross-cap
driver with the batch-37 row table and PINHZ37R log tags (b34 reclaim
precedent); appends to the original session's measure.log, never
rewrites it.

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
No win/loss claims are made. The 11x11 empty board remains UNKNOWN.

## Contents

- `output/` — bank copy (2 rows x 13 files + measure.log, 27 files;
  r8793 measured by the original session, r43784 split
  original/reclaim)
- `input/` — r8793.input.csv, r43784.input.csv (printf form),
  worklist-lines-for-r8793.txt, worklist-lines-for-r43784.txt
  (verbatim from the pinned probe worklist)
- `scripts/` — measure_pinhz37r.sh (reclaim driver),
  verify_pinhz37.py
- `MANIFEST-sha256` — sha256 of every kit file (MANIFEST excluded)

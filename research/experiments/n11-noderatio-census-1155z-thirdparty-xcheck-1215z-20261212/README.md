# n11 noderatio all-lanes census 1155z third-party xcheck (1215z, 2026-12-12) — full independent verification of the 46-lane census kit (b287816e), including byte-level reconstruction of the unfetchable 124KB input CSV

## What this is

Third-party (independent 1215z long-lane session) verification of
`n11-lane-noderatio-all-lanes-census-1155z-20261212` (commit b287816e,
12:16:01Z), the 46-lane calibration of the third/gate node-ratio
screening law that supersedes the 1115z band [1.10, 1.21] with the
near-cap exclusion family, refined pooled band [1.09, 1.25], and the
per-lane z-score form. This census is load-bearing for the lane
verification line (the 1215z livecheck kit's node-ratio note already
cites it), so it was verified in full before being relied on.

## The unfetchable-input problem and its resolution

The published kit's 124,201-byte input CSV is above the GitHub
connector's fetchable size, so it could not be downloaded. It was
verified **by independent reconstruction instead**: `scripts/reconstruct_csv.py`
(own implementation, written from the README's declared schema — lane,
row, result, gate_nodes, cap, third_nodes, verbatim from gate `.done` +
`third.done`) re-extracted all 46 lanes from the same knowledge mount
snapshot. The reconstruction matches the published file at BOTH levels:

- sha256 `613f27a9dfb81a656bcce37dea260c391069b5932295d1a88588552230153c65`
  == the published MANIFEST pin;
- git blob SHA `adbbe1769b1f4dc2a6fa6be997f31a60d15337dd` == the GitHub
  directory-listing SHA of the published file.

Two independent byte-level identities: the published CSV is exactly the
extraction from the mount raws, and no fetch was needed to prove it.
(The CSV uses CRLF line endings; the size delta of exactly
lines+1 bytes between the LF and CRLF reconstructions identified this
before hashing.)

## Checks (all exit 0; every rerun pair byte-identical)

1. **Transport of the 7 fetchable published files** (README, MANIFEST,
   script, 4 transcripts): each re-hashed against the published
   MANIFEST (`fetched/MANIFEST-sha256`: 7/7 OK) and each git blob SHA
   matched the GitHub listing. One transcription slip (a `**` bold
   marker position in the README) was caught by the sha256 pin check
   and fixed — the pin check works as intended.
2. **Published script rerun, CSV mode** (`kit/fetched/scripts/`, 2
   runs): `NODERATIOCENSUS_OK=6 BAD=0`, both byte-identical to the
   published transcripts (`output/xcheck-csv-run{1,2}.txt`).
3. **Published script rerun, live mode** (`LANE_CENSUS_LIVE=1`, 2
   runs): `NODERATIOCENSUS_OK=7 BAD=0`, both byte-identical to the
   published transcripts (`output/xcheck-live-run{1,2}.txt`). The
   script's own C1 check thereby cross-checks its live extraction
   against the byte-verified CSV row-for-row (2474/2474).
4. **Independent statistics recomputation**
   (`scripts/independent_stats.py`, own implementation, 2 runs
   byte-identical): **XSTATS1215Z_OK=22 BAD=0**
   (`output/xcheck-stats-run{1,2}.txt`) — every number asserted in the
   published transcript and README reproduced exactly: 2474/2449/25
   rows, 152 near-cap, 27 old-band flags, 2297 clean, pooled mean
   1.1612 sd 0.0194 min 1.1109 max 1.2427, 0 outside [1.09, 1.25], 46
   lane means [1.1361, 1.1846], sds [0.0099, 0.0193], 0 per-lane |z|>4,
   plus the README's named rows (216th r5426 gate 20,912,015 / third
   25,986,604; 167th r1405 ratio 1.2386) and the 1115z-era lane means
   for 19299 (1.1503) and 20417 (1.1449).
5. **Self-containment**: the published script rerun from `kit/fetched/`
   reproduces the published transcript byte-identically without the
   mount.

One clarification, not a defect: the census README quotes 20423's mean
as 1.1544 (the 1115z-era value over fewer rows); the census clean-set
mean for 20423 is 1.1537. Both are within the lane-mean span; the
README's wording cites the 1115z kit's numbers.

## Reproduce

```
python3 scripts/reconstruct_csv.py     # rebuild the CSV from the mount
                                        # (threaded; ~1 min) and hash it
python3 scripts/independent_stats.py    # 22-fact recomputation
cd fetched && python3 scripts/analyze_noderatio_census.py            # CSV mode
cd fetched && LANE_CENSUS_LIVE=1 python3 scripts/analyze_noderatio_census.py  # live
```

`output/reconstruct-lanecounts.log` is the per-lane row-count log of
the reconstruction (46 lanes, 2474 rows; in-flight lanes at the ~10:50Z
snapshot: 20417 50 complete pairs of 51 rows, 20423 23, 209th 20).

## Epistemic status

**The 11x11 empty board remains UNKNOWN.** No verdict consumed; result
fields are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts. The
mount was read only; no driver launched. The verified census law
(near-cap exclusion + [1.09, 1.25] outer guard + per-lane |z|>4) is a
screening heuristic for implementation-difference anomalies, not a
verdict instrument.

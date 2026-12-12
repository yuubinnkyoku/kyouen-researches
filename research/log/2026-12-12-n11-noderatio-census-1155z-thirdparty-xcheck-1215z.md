# 2026-12-12 n11 noderatio all-lanes census 1155z third-party xcheck 1215z

Session: independent 1215z long-lane session (same session as the
18683 full livecheck kit, continuing after the 1210z xcheck). Verifies
`n11-lane-noderatio-all-lanes-census-1155z-20261212` (b287816e,
12:16:01Z), the 46-lane node-ratio census that supersedes the 1115z
band and is now load-bearing for the lane verification line (the
1215z livecheck kit cites it).

## Kit: n11-noderatio-census-1155z-thirdparty-xcheck-1215z-20261212

19 files, 3 commits (26bfc70e + 87668ef9 + f93a942a), fetch-back
19/19 git blob SHA byte-exact.

## The unfetchable-input resolution (new technique)

The published kit's 124,201-byte input CSV exceeds the GitHub
connector's fetchable size. It was verified by **independent
reconstruction**: `scripts/reconstruct_csv.py` (own implementation
from the README's declared schema) re-extracted all 46 lanes from the
same ~10:50Z mount snapshot. The reconstruction matches the published
file at BOTH levels: sha256 == the published MANIFEST pin
(613f27a9...) AND git blob SHA == the GitHub directory listing
(adbbe1769b1f4dc2a6fa6be997f31a60d15337dd). The published CSV is
byte-exactly the mount extraction, proven without fetching it. (The
CSV is CRLF; the LF-vs-CRLF size delta of exactly lines+1 bytes
identified the line-ending convention before hashing.)

## Checks (all exit 0, rerun pairs byte-identical)

1. 7 fetchable published files: sha256 vs MANIFEST pins 7/7 + git
   blob SHAs vs GitHub listing. One transcription slip (a `**` bold
   marker in the README) was caught by the pin check and fixed.
2. Published script rerun CSV mode 2x: NODERATIOCENSUS_OK=6 BAD=0,
   byte-identical to published transcripts.
3. Published script rerun live mode 2x: NODERATIOCENSUS_OK=7 BAD=0,
   byte-identical to published transcripts (its C1 thereby
   cross-checks live extraction vs the byte-verified CSV, 2474/2474).
4. Independent statistics recomputation (own implementation,
   XSTATS1215Z_OK=22 BAD=0, 2x byte-identical): every census number
   reproduced exactly — 2474/2449/25 rows, 152 near-cap, 27 old-band
   flags, 2297 clean, pooled mean 1.1612 sd 0.0194 min 1.1109 max
   1.2427, 0 outside [1.09, 1.25], 46 lane means [1.1361, 1.1846],
   sds [0.0099, 0.0193], 0 per-lane |z|>4, plus the README's named
   rows (216th r5426 20,912,015/25,986,604; 167th r1405 1.2386) and
   the 1115z-era means for 19299/20417.
5. Self-containment: published script rerun from kit/fetched/
   reproduces the published transcript without the mount.

One clarification, not a defect: the census README's 20423 mean
1.1544 is the 1115z-era value; the census clean-set mean is 1.1537
(both within the lane-mean span).

## Verdict

**The census kit has zero defects.** The refined law (near-cap
exclusion + pooled [1.09, 1.25] outer guard + per-lane |z|>4) is now
third-party verified end-to-end, including its input bytes.

## Epistemic status

**The 11x11 empty board remains UNKNOWN.** No verdict consumed;
result fields are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts. The
census law is a screening heuristic, not a verdict instrument.
Adjacent: the 1245z session (9a810522) operationalized the census law
as a one-command gate; that kit is not verified here.

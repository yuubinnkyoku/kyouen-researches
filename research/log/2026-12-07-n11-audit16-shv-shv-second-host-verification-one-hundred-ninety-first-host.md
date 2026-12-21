# 2026-12-07 n11 audit-16 SHV-of-SHV second-host verification (191st host, nominal)

## Summary

Second-host verification of the 187th host kit
(`n11-audit16-shv-second-host-verification-one-hundred-eighty-seventh-host`,
6 files), which itself second-host-verified the 181st kit (the
second-host verification of the 179th closeout window structural
audit 16, window (19129fa5, fb394c58], 7 commits, 64 changed
paths). First SHV-of-SHV-of-SHV in the n11 chain; the audit-16
re-derivation chain is now four hosts deep (179th -> 181st -> 187th
-> 191st). Published as
`research/experiments/n11-audit16-shv-shv-second-host-verification-one-hundred-ninety-first-host/`
(README.md, MANIFEST-sha256, session-log.md,
scripts/verify-audit16-shv-shv-second-host-191st.py,
output/audit16-shv-shv-reverification-data.json,
output/shv-shv-verification.txt).

## What was verified (all offline against main-fetched mirrors)

1. Mirror payload: 17/17 files across three mirrors (187th kit 6,
   181st kit 5, 179th kit 6) fetched banner-sha-verified from live
   main; git blob sha1 recomputed locally 17/17 exact; the 181st/
   179nd sha256 pins match the tables embedded in the 187th driver;
   the 187th kit's own MANIFEST re-hashes 5/5.
2. Unmodified 187th driver: 3 reruns rc=0, byte-identical, md5
   2b4ef88d92247dec30efccd7b37e23d3, and byte-identical with the
   187th published capture (sha256 63908fa4..., 29 lines, 21 PASS).
3. 187th-driver tamper controls re-measured live: T1 {1.1, 1.2},
   T2 {2.1, 2.2, 3.1, 3.3}, T3 {5.3, 5.4}, T4 {1.1, 1.2, 3.1, 3.3},
   T5 {0.4} — exactly the sets published in the 187th README, all
   rc=1.
4. Independent live re-derivation of the audit-16 window (fourth
   host, the hook the 187th kit left open): list_commits window
   shape (7 commits, order exact); get_commit for all 7 commits
   (commits canonical digest a3ec0663... exact); get_file_contents
   at the 7 pinned commit SHAs for all 64 changed paths (census
   canonical digest 24fcf386... exact; totals 7/64/+4800/-7/
   239,945/60 added/4 modified; blob self-consistency 64/64;
   added lineCount==additions 60/60). This kit's dataset ships in
   the same record shape for a fifth host.

## Result

22-gate driver ALL PASS, 3 runs byte-identical rc=0 (capture
sha256
579d1d954242e1b1384354ad2e0d865b759f799eb0fc144d805a806c7942b87e).
Own tamper controls, each fail-closed with exactly the pinned gate
set: T1 {1.1, 1.2}, T2 {4.1, 4.3} (the staged reverification-data
bump is caught by the 187th driver's own manifest intake), T3
{2.1, 2.2, 4.1, 4.3}, T4 {3.1, 3.2, 4.1, 4.3}, T5 {6.3, 6.4}.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes UNKNOWN
at all times. No verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only. No
measurement made; nodes/wall_s are df-pn bookkeeping owned by
their lanes.

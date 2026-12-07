# Session log: 184th host, audit-17 cross-method (2026-12-07)

Session context: continuation of the 180th host session after context
compaction. The 180th session had collected the 19-commit sub-window
(fb394c58, 29ee2c12] census (184 fetches) and discovered mid-analysis
that its fetches were effectively unpinned (`branch` argument silently
ignored by get_file_contents; correct parameter: `sha`), then rebuilt
the version-pinning layer from immutable commit patches (173/179
added reconstructions + 11 patch chains + 5 audit-16 cross-anchored
bases). The driver was drafted but not yet run when the session was
compacted.

## This session (184th host; the 183rd ordinal was taken by a parallel session at 12:10:18Z while this kit was being assembled)

1. Finished and debugged the sub-window driver (gates 1-13, tamper
   T1-T6): ALL PASS, 3 runs byte-identical, all tampers rc=1.
   Extended version-pin-data.json with the 6 added-chain base
   contents (reconstructed from adding-commit patches, base shas
   verified) so every chain re-applies offline.
2. Environment reset had killed both class lanes (12857 at r1250
   third-pair, 8956 mid-r1303); relaunched both resume-safe
   (guards skipped completed rows/passes; verified in lane logs).
3. Re-fetched latest main before publish: found the 182nd host had
   published audit-17 (f3ac471e, 12:00:51Z) over the 20-commit window
   (fb394c58, 2a6e821a] with a correctly sha-pinned census. Pivoted
   from duplicating their audit to a cross-method verification kit.
   A second re-fetch before push found the 183rd ordinal taken
   (cf83b256, second-host verification of the 182nd kit); this kit
   was renumbered to the 184th host with its unique layers intact.
4. Second-host verification of the 182nd kit: fetched their dataset,
   driver, capture; their driver reruns byte-identical to their
   published capture (3 runs, md5 ed2d57a1); their tamper T1-T5 fire
   exactly their claimed gate sets.
5. Cross-method agreement: this host's patch-reconstruction shas vs
   their sha-pinned census blobs: 179/179 added + 14/14 chain steps +
   6/6 bases agree, 0 disagreements; sub-window totals and per-commit
   stats/date/message agree 19/19.
6. The cross-check caught this host's own full-sha transcription error
   (5ad8fdac ...c902 vs live ...c901); corrected in the dataset before
   publish (corrections recorded in-dataset and in claims), all 19
   full shas verified against live list_commits.
7. Built the combined driver (55 gates, tamper T1-T8; T8 fixed to be
   in-memory after the first version mutated the stored capture on
   disk): ALL PASS, 3 runs byte-identical (md5 cbc0730d), all tampers
   rc=1 with expected gate sets.

## Lanes at session end

12857 (class-34948 segment, rows 1234..1287) and 8956 (class-8956
segment, rows 1288..1341) both relaunched and progressing at ~12:07Z;
deadlines ~15:06Z. Staged next: 34912 -> 5160 -> 11490 -> 14743 ->
15453 (PREPARED NOT STARTED).

## Epistemic state

Standard 11x11 empty board UNKNOWN at every point. Verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only.

# Session log: 186th host, audit-15 full-census second-host verification (2026-12-07)

All times UTC, nominal at build time. This host is a scheduled
long-lane session; it did not touch the class-12857 lane (owned by a
parallel session's driver) and made no measurement.

- ~12:02Z: resumed from the compaction handoff. Working state found:
  mirror 6/6 fetched and pinned (sha256 + git blob sha1), mirror
  driver 3 runs rc=0 byte-identical (md5 4c0213ceb6fcedfaf7d4aa5e4cc5fa8d),
  mirror tamper T1-T5 measured (T4 fires 9.2, confirming the 176th
  README; the earlier KNOWLEDGE summary "9.1" was a typo), live
  commit re-derivation 16/16 exact, census refs 91/153.
- ~12:0x-12:2xZ: completed the census re-fetch in 5 batches of 13
  (resume-safe: refs/ counted before each batch; one batch had a
  path typo that fail-closed harmlessly and was re-run). Final:
  153/153 refs + banners, zero nulls.
- Census verification (Python hashlib, independent of the 176th
  pure-JS SHA-1): 153/153 git blob sha1 exact (my hash == connector
  banner == dataset localBlob == dataset bannerBlob), bytes 153/153
  (sum 269,204 == totals.census_bytes), lineCount 153/153, status
  153/153. Order alignment worklist vs dataset census: 0 mismatches.
- Built output/audit15-sh-rederivation-data.json: window pins
  (fe5ae07c, 19129fa5], live list_commits order (16), commits 16,
  census_refs 153, canonical digests (commits 59cae007..., census
  c4ce5a60...), 7-key totals subset {16 commits, 153 paths, 4057/10,
  269204 bytes, 150 added, 3 modified}. Live order reversed ==
  dataset order: confirmed.
- Wrote the 37-gate driver
  scripts/verify-audit15-second-host-one-hundred-eighty-fifth-host.py
  (181st-host pattern adapted to audit-15 pins; section 4 extended with
  raw-null, merge, multi-NS, and modified-path gates). First full run
  against the mirror: all 37 substantive gates PASS except 0.1/0.2
  (own README/MANIFEST not yet written - expected at that point).
- Own negative controls measured before pinning: T1 {1.1, 1.7},
  T2 {1.5, 1.7, 2.3}, T3 {1.6, 1.7, 2.3, 2.4}, T4 {5.3, 5.4},
  T5 {0.3}; all rc=1.
- Ordinal check before publish: parallel sessions had already pushed
  the 183rd host (audit-17 SH, cf83b256) and the 184th host
  (audit-17 cross-method, f18fabae/70a36cd2/955cdcff), so this kit
  was built as the 185th candidate. At 12:15:54Z, while this
  session's 153/153 census was already complete, a parallel session
  pushed f2296596 as the 185th host: the SAME audit-15 second-host
  verification, but with a census sample (11/11) instead of the full
  re-fetch. Per the standing no-conflict rule this kit does not
  overwrite it; it publishes instead as the 186th host under a
  distinct directory, extending the 185th sample to 100% census
  coverage. Overlapping facts (mirror pins, capture md5, tamper
  sets, 16/16 commit re-collection) agree between the two kits.
- Fixed-point: after README/MANIFEST/session-log were written, the
  driver was re-run for the published capture; 3 runs byte-identical,
  37/37 gates PASS, rc=0.

Epistemic state: standard 11x11 empty board UNKNOWN; no verdicts
consumed; audit-only.

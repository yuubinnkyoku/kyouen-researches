# n11 audit-17 SHV second-host verification (192nd host, nominal at build time)

Second-host verification of the 183rd host kit
(`n11-audit17-second-host-verification-one-hundred-eighty-third-host`,
5 files), which itself second-host-verified the 182nd closeout window
structural audit 17 (window `(fb394c58, 2a6e821a]`, 20 commits, 199
changed paths, FULL blob census). Third host of the audit-17
re-derivation chain (182nd -> 183rd -> 192nd). Published as
`research/experiments/n11-audit17-shv-second-host-verification-one-hundred-ninety-second-host/`
(README.md, MANIFEST-sha256, session-log.md,
scripts/verify-audit17-shv-second-host-one-hundred-ninety-second-host.py,
output/live-recol-audit17-192.json, output/shv-shv-verification.txt).

## What was verified (all offline against main-fetched mirrors)

1. Mirror payload: 11/11 files across two mirrors (183rd kit 5 +
   audit-17 kit 6) fetched banner-sha-verified from live main at head
   `ff649be5`; git blob sha1 recomputed locally 11/11 exact; the
   audit-17 pins are the same values the 183rd driver holds; 183rd
   capture / live-recol and audit-17 capture / dataset sha256 pins
   re-verified; audit-17 MANIFEST intake 5/5.
2. Unmodified 183rd driver: 3 reruns rc=0, byte-identical (md5
   `123da6d6c648688efcda57f72c3c0a14`), byte-identical with the
   published 183rd capture (1428 bytes).
3. Tamper controls measured live before pinning, each rc=1 with
   exactly the pinned gate set: T1 audit-17 mirror README append
   {1.1, 1.4}; T2 audit-17 capture flip {1.1, 1.2, 1.4, 2.4, 2.5};
   T3 183rd live-recol stats bump {0.2, 4.1, 4.3, 4.4} (the 183rd
   kit's own MANIFEST intake catches the bumped file too); T4 183rd
   MANIFEST digest flip {0.2}; T5 audit-17 dataset commit-stats bump
   {1.1, 1.3, 1.4, 2.1, 2.2, 2.4, 3.T1, 3.T3, 3.T4, 3.T5, 4.3}.
4. Third-host live re-collection of the audit-17 window (the hook the
   183rd kit left open at one more level): 20 get_commit calls
   (detail=stats, perPage=100) agree with BOTH the 183rd live-recol
   JSON and the audit-17 dataset on all 20 commit shas (oldest-first
   order), committer dates, message first lines, per-commit stats and
   all 199 per-file records (zero-omission normalized); window totals
   re-derived live: adds=10800, dels=24, paths=199. `edd3b647`
   (56 files) single page at perPage=100.
5. Census sample re-derivation: the same 19 sample paths as the 183rd
   kit, re-fetched at the pinned window head `2a6e821a`: banner blob
   sha1 == census pin == 183rd sample record, 19/19; sample set
   identical.

## Build incidents (fail-closed before publication)

- The first live-collection pass omitted perPage and the default page
  truncated `edd3b647` to 30 of 56 files (window totals 173/199) -
  exactly the audit-15 pagination pitfall the 183rd kit documents.
  Caught by the totals check, re-fetched with perPage=100.
- Driver first draft collected tamper fail sets with a regex that
  matched PASS lines too; fixed to FAIL-only collection (the
  gate-ordering lesson) before pinning.
- README gate count said 22, actual 23; fixed before publication (the
  183rd kit's own repair was exactly this error class).

## Result

23-gate driver ALL PASS, 3 runs byte-identical rc=0 (capture sha256
`8930ef14cabdd8a7d394841649f1ecb27ba2a7ce567185ce66da8e769bae4a81`,
29 lines).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes remain UNKNOWN at
all times. No verdict consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. No measurement
made; nodes/wall_s are df-pn bookkeeping owned by their lanes.
check.py/build.py not run (no repo checkout in the verification
sandbox; disclosed per convention).

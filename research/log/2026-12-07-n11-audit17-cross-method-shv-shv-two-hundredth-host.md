# 2026-12-07 n11 200th host: second-host verification of the 184th kit (audit-17 cross-method)

Long-term lane session (~15:4x-16:2xZ). Latest main re-checked at
session start and again immediately before push. Earlier in this
session: 196th host kit (194th-kit SHV, commit `178962bd`), 6040 lane
launch (15:05:13Z), 199th host kit (186th-kit third-host verification
with fresh live census, commit `60050b26`).

## Work item: 184th kit SHV + fresh live sub-window re-derivation

The 184th kit is the cross-method verification kit for closeout-window
structural audit 17 (sub-window (fb394c58, 29ee2c12], 19 commits, 193
paths). This session re-verified it on an independent host without
re-running any search:

- Mirror fetch from live main (zero manual transcription): 11 kit
  files, MANIFEST-sha256 10/10 sha256 exact, MANIFEST self-hash
  pinned.
- Unmodified 184th driver, 3 runs: rc=0, byte-identical, and
  byte-identical with the published capture (its 60 gates ALL PASS,
  including the 193-record census blob sha1 re-verification, 11
  patch-chain version reconstructions, and cross-method agreement
  with the 182nd dataset).
- Fresh live re-derivation (the new layer): window shape exact
  (list_commits pinned at 29ee2c12, boundary fb394c58 at index 19);
  all 19 commits re-collected with get_commit detail=stats,
  zero-vs-null normalized; field-exact vs the 184th dataset 19/19
  (sha, date, message first line, additions, deletions); canonical
  digest `0cfd1499...` pinned; totals re-derived (19 commits, +9007,
  -24) exact; timestamp reversals/ties 0.
- Re-derivation records shipped as
  `output/third-host-rederivation-data.json` so a later host can
  re-derive from live main without the 184th kit.
- 16-gate driver, 3 runs byte-identical, ALL PASS, rc=0; capture
  convention stdout + `rc=0` line. Tamper controls live-measured
  then pinned: T1 {1.2}; T2 {1.2,2.1,2.3}; T3 {1.2,2.3}; T4
  {3.3,3.4,3.5}; T5 (driver +1B appended after its final
  sys.exit(main()) line) {1.2} only - semantically inert for the
  184th driver, detected by the sha256 intake, disclosed; T5b
  (driver interior byte change) {1.2,2.3}; T6 {1.2,2.1,2.3}; T7
  {1.2,1.3}; T8 {1.2,1.3}.

## Parallel-session state (not interfered with)

The parallel 194th-host session published the 189th battery as the
197th host (`fe44dcca`) and the 8956 battery as the 198th host
(`9f6e4602`) before this kit's push; this session took 199th (186th
kit) and 200th (this kit) after a push-time ordinal guard. The 6040
lane launched by this session continues on this host (r1732+ at
15:30Z).

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes UNKNOWN at all
times. Verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping. This kit is a reproducibility verification only; no
verdict follows from it. check.py/build.py not run (sandbox has no
repo clone; customary disclosure).

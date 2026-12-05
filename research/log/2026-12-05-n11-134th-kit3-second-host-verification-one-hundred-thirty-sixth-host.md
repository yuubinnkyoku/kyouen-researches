# 2026-12-05 n11 136th host kit 1: second-host verification of the 134th kit 3 (structural re-collection audit of the closeout window (82cd61b6, b154f8d2])

Long-term lane, 136th host execution, first kit of the session.
Audit-only host profile (no compiler toolchain, no git binary,
direct network 403, node + python3 only, GitHub via the connector
API; cgroup 1-core CPU quota, ~1 GB memory limit). Pre-publication
HEAD `da9f22ea` (135th host kit 2).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target selection

The 135th host kit 2 carry-over list: "Next closeout window:
(b154f8d2, next HEAD] (the 134th host kit 3 structurally
re-collected (82cd61b6, b154f8d2]; its audit content is single-host
until re-executed)." This kit closes the single-host item: the
134th kit 3's audit content is re-executed and independently
re-collected on this host.

## What was done

1. Mirror rebuilt from the connector: the 134th kit 3's five
   published files fetched byte-exact (get_file_contents at HEAD
   da9f22ea), git-blob-sha1-verified locally before any check ran
   (5/5 exact: script 3eb91a41..., output f2fa7465..., README
   3e9cb67b..., MANIFEST 2bee36b5..., session log a83dc995...).
2. The published 134th script re-executed UNCHANGED twice on this
   host (both rc=0, ~0.03 s per run): both captures byte-identical
   to its published output (md5 30795b8f..., 33 lines) and to each
   other. Four byte-identical executions across two hosts.
3. Independent live re-collection of the window (82cd61b6,
   b154f8d2] via the connector on this host: list_commits chain
   order from b154f8d2 down to (exclusive) 82cd61b6, plus one
   get_commit per commit (detail=stats, perPage=100 single page
   per commit). The live RECOL2 equals the embedded RECOL entry by
   entry: 17/17 shas, dates, stats.additions; deletions equal after
   the documented absent->0 normalization; 243/243 path-instances
   (filename, status first-letter, additions) exact and in order;
   live per-commit addsSum == stats.additions 17/17; 0 raw-null
   file entries; window addsSum 20854 on both collections.
4. Pagination fact re-verified live: 986c35fa at perPage=30 gives
   30+30+4 = 64 files (embedded MAX_FILES=64); at perPage=100 the
   same commit collects in a single page (64 < 100).
5. Kit verifier (offline, deterministic, layers [0]-[4], negative
   controls A-D) run three times: all rc=0, FAILURES: 0, stdout
   byte-identical (md5 20ed599c..., 48 lines).

## Observations

- The 134th kit 3's structural audit is now second-host verified
  end to end: pins exact, script re-execution byte-identical, and
  the live re-collection (the part that cannot be checked offline)
  reproduced exactly from an independent host with a different
  pagination path (perPage=100 single page vs the original
  perPage=30 3-page collection), same 243 path-instances.
- The two documented representational normalizations (connector
  status words "added"/"modified" vs embedded first letters
  "a"/"m"; absent stats.deletions vs 0) are the only differences
  between the two collections; both are recorded in the verifier.
- Environment note: the run_typescript 60 s program budget forced
  the live re-collection to be split into three persisted parts
  (8+8+1 commits) merged offline; the merged JSON is published as
  output/recol2-live-136th.json with its sha256 pinned in the
  verifier.

## Carry-over

- Next closeout window for a structural audit: (b154f8d2, next
  HEAD] (db91a11b, b9811d5e merge, 95f0d692, 66ce4f04, 3ba5e5cd,
  bfe5c166, 55534277, da9f22ea at the time of writing; the merge
  commit b9811d5e needs first-parent-aware handling).
- The deep closeout layers of (82cd61b6, b154f8d2] remain open:
  unchanged re-execution of the window's kit scripts (131st
  premeasure, 132nd closeout, 133rd k1-k4, 134th k1-k2) and the
  delegation recount into the 132nd kit's embedded pins.
- The 120th kit 4 end-to-end byte-identity remains single-host
  (needs a multi-core quota or a longer cap than this 1-core
  profile provides).
- The 16513 segment (53/53 third-impl premeasure scratch) awaits a
  compiler host for gate confirmation; chain insertion belongs to
  the chain owner.

## Files

- `research/experiments/n11-134th-kit3-second-host-verification-one-hundred-thirty-sixth-host/`
  (README, output/ 5 files, scripts/ 1, MANIFEST-sha256)
- This log.

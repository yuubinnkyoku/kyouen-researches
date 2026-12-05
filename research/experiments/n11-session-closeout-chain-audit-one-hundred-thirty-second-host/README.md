# n11 132nd host (audit-only): session closeout chain audit, window (a4303bed, 82cd61b6]

Experiment date: 2026-12-05. Long-term lane, 132nd host execution,
single kit of the session. Audit-only profile identical to hosts
104-131 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Host-number incident

This session collected its window and built its kit as the
"131st host" before the parallel lane's 131st host commits
(0669f8dc, 2026-12-05T14:44:35Z, class-16513 third-impl
premeasure kit + log; b97c0c6b, 14:46:16Z, a status addendum to
the 100th-host 16513 battery kit README) landed on main. The
pre-push re-fetch found the collision; this session ceded the
number, renumbered the kit to 132nd host, and re-ran the
renumbered artifact from scratch (2 runs, rc=0, FAILURES: 0,
byte-identical; the renumbered output differs from the
pre-renumber runs only in the host-number word, verified by
sed-diff). No content overlap: disjoint namespaces and disjoint
windows (both parallel commits fall after this window's end
82cd61b6 and belong to the next window). This is the same
incident class as the 130th host's 129th->130th renumber.

## Scope

Closeout chain audit of the 38-commit window (a4303bed, 82cd61b6],
the window named by the 130th kit 1 README as the next closeout
window. The window contains: three kit commits (the 130th host
kit 1 c5d78185, the 130th host kit 2 a3a5f5da = 114th-window
seventh-host-verification dir, the 130th host kit 3 03d3421d =
seventh-host-verification dir), one measurement commit (the
parallel lane's 129th host class-14103 second-host verification
92db738d, 19 published files, rows 598-650 re-measured
independently and converging with the 128th host), and 34
non-kit commits with zero n11 paths and zero kit/measurement
namespace touches (fast-lane q6/q7 census publishing). Window
enumeration, all-kit structure, timestamp audit, single embedded
re-execution of the 130th kit 1 script, delegation recount of
the 130th kits' fifteen published files and their scripts'
embedded self-claims (including unchanged re-execution of the
130th kits 2 and 3 scripts), measurement-publication-integrity
of 92db738d from published bytes only, and a NEW empty-blob
incident-verification layer closing out the bc03e550/f0325980
census_m8_s16.part02 incident recorded in the window. All pinned
inputs were fetched byte-exact via get_file_contents and pinned
before any check ran. All data is embedded in the kit script; no
network is used at run time.

## Layers

- **[0] Input integrity**: the 132nd-host mirror is git-blob-
  sha1-exact at the repo root: 257 pins (the 201 pins embedded
  in the 130th kit 1 script, the five published files of each
  of the three window kit commits, the nineteen published files
  of the measurement commit, the two incident-verification
  pins, and the twenty pins of the 130th kits 2/3 embedded
  closures: the 121st k2/k3 and 124th k3/k4 files, fetched fresh
  and blob-verified on this host), 257/257 exact. All 257 pins
  are published in the kit script, so any future host can
  rebuild the exact mirror from the pin list alone.
- **[1] Window structure recount**: 38 commits / 808 paths
  recount from the embedded pagination-aware collection (five
  commits span multiple pages: 18fda0e7 42 files, e7f4e4c1 52,
  ff13e50b 431 over 15 pages, e3afa497 30, be38d403 67;
  per-commit page sums equal file counts). addsSum ==
  stats.additions 38/38 exact (no absent-additions commit). 1
  raw-null file entry (bc03e550 census_m8_s16.part02, the
  empty-blob incident) matched exactly. 2 deletion-carrying
  commits (7b30ae4a: 24, 712228f1: 3) recorded as an
  additions-only-recount boundary observation. Each of the 3
  kit commits touches exactly its own namespace (4 files) plus
  its own session log; the measurement commit touches exactly
  its own namespace (18 files) plus its own session log; the
  34 non-kit commits touch zero n11 paths.
- **[2] Timestamp audit**: 38 commit timestamps in list_commits
  chain order, 0 non-monotonic pairs, window spans 12:34:36Z
  (92db738d) to 14:06:25Z (82cd61b6).
- **[3] Unchanged re-execution**: the 130th kit 1 script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `4de95bda...` / 63 lines). Single
  embedded re-run by design (~115 s per run on this profile,
  dominated by the 126th-script cascade inside it); the x2
  determinism evidence is this host's two session runs, both
  byte-identical, recorded in the audit log.
- **[4] Delegation recount**: the 130th kits' fifteen published
  files md5/line-verified; the 130th kit 1's 201 PINS are a
  sha-exact subset of this kit's 257 pins, its 41/417 RECOL
  recounts (39/41 exact, 2 removal-only absent-additions
  commits, 51 raw-nulls, pages ok), its 41 DATES carry the
  (65c4c257, 2c07784a) non-monotonic pair, 10 DELETIONS, 5
  KITS, 2 MEAS, window bounds (0836487e, a4303bed], PUB126 5
  entries byte-verified, A126/CARRIED/PROSE/K18_NODES
  re-derived, audited prose present; kits 2 and 3: 31/33 PINS
  sha-exact subsets, their 126th-kit MY_* self-claims
  re-verified against the pinned 126th bytes, RECOL7/RECOL8
  recounted (11/84 with 1 raw-null; 6/255 with 3 raw-nulls;
  these kits normalize raw-nulls to 0 and record them in
  separate RAW_NULLS7/8 constants, a convention difference
  from kit 1 handled by a dedicated recount), and both scripts
  re-run unchanged from the repo root, rc=0, byte-identical to
  their published outputs.
- **[5] Measurement-commit publication integrity (published
  bytes only, no df-pn re-run, no verdict consumed)**: for
  92db738d (129th host class-14103 second-host verification),
  MANIFEST-sha256 self-verification 17/17; results CSV 53 rows
  598-650 complete with 42 LOSS + 11 WIN (rows 598/599/601/608/
  617/618/622/635/636/638/649); queue coverage key/legal exact;
  passA/passB final-line node identity for all 53 rows; 15M
  INDET lines with 30M escalations on 8 rows (606, 608, 611,
  616, 617, 618, 644, 648); k18 calibration pairs at 3206199
  nodes both passes; the six reference/128th-kit files
  byte-equal to the 128th kit's pinned publication; the
  wallS-excluded field-diff re-derivation (0 diffs, line counts
  61/53/8/2); crosscheck-vs-128th.txt re-derived byte-exactly;
  queue and results byte-identity (b880a261.../0e45559b...);
  the PROVENANCE sha list matched against the 128th MANIFEST;
  addsSum == 896; measurement paths disjoint from the 201-pin
  mirror.
- **[6] Empty-blob incident verification (NEW)**: the canonical
  empty-blob sha computed here (e69de29...) equals the
  bc03e550 dir-listing sha recorded for census_m8_s16.part02
  (size 0); the f0325980 repair re-pushed the file (modified,
  +2122); the repaired part02 is pinned and byte-verified
  (247144 bytes / 2122 lines); the byte-sum identity 1299886 +
  1299942 + 247144 == 2846972 and the line-sum identity 11193 +
  11151 + 2122 == 24466 both hold against the pinned
  checksums.txt row for census_m8_s16.jsonl (md5 b737dc42...);
  part00/part01 blob shas and sizes are recorded dir-listing
  facts (the files exceed the connector fetch limit, not
  pinned, disclosed); the concat-md5 claim in both commit
  messages equals the checksums.txt row md5; and the
  prose-vs-data observation is recorded honestly: the repair
  message's '247144 bytes' is exact, but its '4466 lines'
  matches neither the 2122 part02 lines nor the 24466 concat
  lines, and the split commit's 'lines 10001-' range start
  implies a 10000-line part00 while the actual part00 carries
  11193 lines -- the data is fully consistent, the
  commit-message line-count prose is inaccurate.
- **[7] Controls**: tamper pin / tamper RECOL / swap timestamps
  / tamper output byte / tamper manifest sha / tamper results
  verdict / tamper incident constant all fire; restores are
  no-ops.

## Files

- `scripts/session-closeout-chain-audit-one-hundred-thirty-second-host.py`
  (md5 `5b2e329371f3eb4524466688200b8f23`, 941 lines): the audit
  kit. All embedded data (257 pins, 38-commit RECOL, DATES,
  RAW_NULLS, DELETIONS, KITS, MEAS, delegation constants,
  incident constants) is derived from connector-API collection
  recorded before any check ran. Exit 0 on success, 1 on any
  failure.
- `output/second-host-verification.txt`: the kit's stdout from a
  clean run against the rebuilt mirror (98 lines, md5
  `97a2de1d0ca8e73a6a67e34673c108b3`), FAILURES: 0.
- `output/audit-logs.txt`: sections A-F covering mirror rebuild
  provenance, the 130th kit 1 script session re-runs, kit runs
  and timings, controls, the push-time HEAD, and the host-number
  collision record.
- `research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirty-second-host.md`:
  the session log.

## Reproduce

```
python3 scripts/session-closeout-chain-audit-one-hundred-thirty-second-host.py <repo-root>
```

with `<repo-root>` a mirror whose 257 pinned paths are
git-blob-sha1-exact (the pin list is embedded in the script; the
130th kit 1 script's published re-execution closure supplies the
201-pin subset, and the 130th kits 2/3 scripts supply their 20
closure pins). Runtime ~122 s on this profile (dominated by the
embedded 130th kit 1 re-execution and its 126th-script cascade).
Expected output is byte-identical to
`output/second-host-verification.txt`.

## Incident log (honest failures and boundary observations)

- Host-number collision: the kit was generated as "131st host"
  before the parallel lane's 131st host commits (0669f8dc,
  b97c0c6b) landed. The pre-push re-fetch found them; this
  session renumbered to 132nd host and re-ran the renumbered
  artifact from scratch (2 runs rc=0 byte-identical; the
  renumbered output differs from the pre-renumber output only in
  the host-number word, verified by sed-diff). The pre-renumber
  131st-numbered build of the same data had also run twice
  rc=0 byte-identical; only the 132nd artifact is published.
- Empty-blob incident (audited, not introduced here): bc03e550
  pushed census_m8_s16.part02 as the canonical empty blob; the
  f0325980 repair re-pushed it. Layer [6] closes the incident
  record with byte-exact evidence and the prose-vs-data
  observation above; the window-end state (82cd61b6) carries the
  repaired file.
- Mid-build landing: the fast-lane commit b5cc5020 (2026-12-05
  14:26:44Z, q7 allfull K1701 update, zero n11 paths) landed on
  main while this kit was being built. The audit window remains
  fixed at (a4303bed, 82cd61b6]; b5cc5020 belongs to the next
  closeout window and is disclosed here as a boundary fact.
- Pin-superset surprise: the 130th kits 2/3 embedded closures
  (the 121st k2/k3 and 124th k3/k4 files, 20 pins) are not a
  subset of the 201 pins embedded in the 130th kit 1 script.
  They were fetched fresh and blob-verified on this host before
  being added; the final pin count is 257.
- RECOL convention difference: the 130th kits 2/3 normalize
  raw-null additions to 0 and record them in separate
  RAW_NULLS7/8 constants, unlike kit 1 which keeps them as
  None. The delegation recount uses a dedicated
  convention-aware check; the convention difference is a kit
  generation fact, not a data inconsistency.
- Connector quirk (environment, not repo): get_file_contents
  rejects short shas ("could not resolve ref"); all fetches on
  this host used full 40-char blob or commit shas.

## Status

11x11 UNKNOWN. This kit is chain-integrity, publication-integrity
and incident-record audit only; it consumes no verdict, closes no
class, and changes no epistemic state. The measurement commit's
rows remain adoption-pending scratch for the chain owner. Next
closeout window: (82cd61b6, next HEAD], which already contains
the fast-lane commit b5cc5020, the parallel 131st host's
class-16513 premeasure commits (0669f8dc, b97c0c6b), and the
fast-lane commit 702973f1.

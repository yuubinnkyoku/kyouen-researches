# n11 130th host (audit-only): session closeout chain audit, window (0836487e, a4303bed]

Experiment date: 2026-12-05. Long-term lane, 130th host execution,
single kit of the session. Audit-only profile identical to hosts
104-129 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 41-commit window (0836487e, a4303bed],
the largest window audited so far in this chain. The window
contains: five kit commits (the 126th host kit 1 9ebd0e78, the
125th host kit 2 second-host verification 3350723d, the 126th host
kits 2/3/4 648ee2b1/45732d77/4e6b186a), two other-lane n11
measurement commits (the 127th host class-13758 third-impl
premeasure bae70df4, rows 545-597, and the 128th host class-14103
third-impl premeasure a4303bed, rows 598-650), and 34 non-kit
commits with zero n11 paths and zero kit/measurement namespace
touches. Window enumeration, all-kit structure, timestamp audit,
single embedded re-execution of the 126th kit 1 script, delegation
recount of the 126th kit's five published files and its script's
embedded self-claims, and a NEW measurement-publication-integrity
layer auditing the two measurement commits from published bytes
only. All pinned inputs were fetched byte-exact via
get_file_contents and pinned before any check ran. All data is
embedded in the kit script; no network is used at run time.

Host numbering note: this session collected its window and built
the kit before the parallel lane's 129th host commit (92db738d,
2026-12-05T12:34:36Z, class-14103 second-host verification) landed
on main. The re-fetch before publication found the collision;
this session renumbered to 130th host without content overlap
(different namespace, disjoint window) and recorded the incident.

## Layers

- **[0] Input integrity**: the 130th-host mirror is git-blob-
  sha1-exact at the repo root: 201 pins (the 156 pins embedded in
  the 126th kit 1 script, the five published files of each of the
  five window kit commits, and the twenty published files of the
  two measurement commits), 201/201 exact. All 201 pins are
  published in the kit script, so any future host can rebuild the
  exact mirror from the pin list alone.
- **[1] Window structure recount**: 41 commits / 417 paths recount
  from the embedded pagination-aware collection (three commits span
  multiple pages: 37accd3b 190 files over 7 pages, 1601ae6a 49,
  aec600b8 43; per-commit page sums equal file counts). addsSum ==
  stats.additions 39/41 exact; the 2 exceptions are removal-only
  commits with absent stats.additions (9295a825, 79 deletions;
  55465356, 68 deletions), all-null additions, 0-normalized with
  disclosure. 51 raw-null file entries across 3 commits (9295a825:
  1, 37accd3b: 48 .err files, 55465356: 2), each matching its
  RECOL entry exactly. 10 commits carry stats.deletions, recorded
  as an additions-only boundary observation. Each of the 5 kit
  commits touches exactly its own namespace (4 files) plus its own
  session log; each of the 2 measurement commits touches exactly
  its own namespace (9 files) plus its own session log; the 34
  non-kit commits touch zero n11 paths.
- **[2] Timestamp audit**: 41 commit timestamps in list_commits
  chain order, 1 non-monotonic pair (65c4c257 2026-12-05T09:26:02Z
  -> 2c07784a 09:25:48Z), a delayed-push instrument observation of
  the same class as the da8a847d precedent; window spans 08:36:32Z
  to 11:41:00Z.
- **[3] Unchanged re-execution**: the 126th kit 1 script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `4003cbfa...` / 70 lines). Single embedded
  re-run by design (~107 s per run on this profile); the x2
  determinism evidence is the 126th host's original runs plus this
  host's two session re-runs (run126-1.txt / run126-2.txt, both
  byte-identical), recorded in the audit log.
- **[4] Delegation recount**: the 126th kit's five published files
  md5/line-verified against the values recorded by the 126th host;
  its 156 PINS are a sha-exact subset of this kit's 201 pins; its
  4/20 RECOL, 4/0 DATES, 0 RAW_NULLS, window (334b38aa, 0836487e],
  4 KITS entries and 5 PUB125 entries re-verified; the 21 carried
  A125_* delegation constants re-derived from the pinned 125th
  script's own constants (all values match); audited prose phrases
  present in the published bytes.
- **[5] Measurement-commit publication integrity (NEW, published
  bytes only, no df-pn re-run, no verdict consumed)**: per
  measurement commit, MANIFEST-sha256 self-verification 8/8;
  results CSV 53 rows with complete row ranges (545-597, 598-650)
  and verdict distributions 50 LOSS + 3 WIN (rows 574/582/585) and
  42 LOSS + 11 WIN (rows 598/599/601/608/617/618/622/635/636/638/
  649), pair column all "identical"; queue coverage key/legal
  exact; passA/passB final-line node identity (verdict, nodes,
  ttOverwrites, key) for all 53 rows per commit; 15M INDET lines
  (verdict 0, 15000001 nodes, reason runlimit:cap) matched with
  30M escalations, 2 rows for 13758 (574, 597) and 8 rows for
  14103 (606, 608, 611, 616, 617, 618, 644, 648), order-agnostic
  (the two commits list the INDET and final passA lines in
  opposite orders); k18 calibration pairs at 3206199 nodes both
  passes; cross-host node-exact convergence against the 96th
  host's pinned premeasure CSVs on (key, legal, cap, verdict,
  nodes, ttOverwrites): 53/53 for class 13758, 51/51 overlapping
  for class 14103 with fresh rows 648/650 absent from the 96th
  CSV by design; addsSum == stats.additions for both commits
  (486, 542); measurement paths disjoint from the 156-pin mirror.
- **[6] Controls**: tamper pin / tamper RECOL / swap timestamps /
  tamper output byte / tamper manifest sha / tamper results
  verdict all fire; restores are no-ops.

## Files

- `scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py`
  (md5 `68882f7d5fba64f57d4c2c6557367d30`, 746 lines): the audit
  kit. All embedded data (201 pins, 41-commit RECOL, DATES,
  RAW_NULLS, DELETIONS, KITS, MEAS, delegation constants) is
  derived from connector-API collection recorded before any check
  ran. Exit 0 on success, 1 on any failure.
- `output/second-host-verification.txt`: the kit's stdout from a
  clean run against the rebuilt mirror (63 lines, md5
  `4de95bda872d8b3a0436bca4a652f0bb`), FAILURES: 0.
- `output/audit-logs.txt`: sections A-F covering mirror rebuild
  provenance, the 126th script session re-runs, kit runs and
  timings, controls, and the push-time HEAD with the host-number
  collision record.
- `research/log/2026-12-05-n11-session-closeout-chain-audit-one-hundred-thirtieth-host.md`:
  the session log.

## Reproduce

```
python3 scripts/session-closeout-chain-audit-one-hundred-thirtieth-host.py <repo-root>
```

with `<repo-root>` a mirror whose 201 pinned paths are
git-blob-sha1-exact (the pin list is embedded in the script; the
126th kit 1 script's published re-execution closure supplies the
156-pin subset). Runtime ~107 s on this profile (dominated by the
embedded 126th script re-execution). Expected output is
byte-identical to `output/second-host-verification.txt`.

## Incident log (honest failures)

- Host-number collision: the kit was generated as "129th host"
  before the parallel lane's 129th host commit (92db738d) landed.
  The pre-push re-fetch found it; this session renumbered to
  130th host, regenerated, and re-ran the kit from scratch (the
  renumbered artifact itself was re-verified, not assumed).
- The kit generator (not published) went through several
  unterminated-string and off-by-one edit bugs; every one was
  caught by ast.parse of the emitted script or by the kit's own
  FAIL labels before publication. No buggy version was published.
- The pre-publication recount corrected the raw-null entry count
  from 52 (an earlier manual estimate, 37accd3b = 49) to 51
  (37accd3b = 48 .err files); the kit asserts the recounted 51.
- The 14103 measurement commit lists the final passA line before
  the INDET line, the opposite order from 13758; the escalated-row
  checks were made order-agnostic and both orders verified.

## Status

11x11 UNKNOWN. This kit is chain-integrity and
publication-integrity audit only; it consumes no verdict, closes
no class, and changes no epistemic state. The two measurement
commits' rows remain adoption-pending scratch for the chain
owner. Next closeout window: (a4303bed, next HEAD], which already
contains the parallel 129th host commit 92db738d.

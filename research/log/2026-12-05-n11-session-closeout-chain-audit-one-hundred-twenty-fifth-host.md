# 2026-12-05 n11 125th host: session closeout chain audit, window (e8b07790, 334b38aa]

125th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Closeout chain audit of the 2-commit window (e8b07790, 334b38aa],
which contains one kit commit (the 124th host kit); the other
commit is non-n11 parallel-lane work (the K1689/K1690/K1691
signed-incidence m-ovoid publication). The session chain
124th -> 125th is closed at this window; the next closeout window
starts after 334b38aa.

- Input integrity: the 125th-host mirror of the 124th kit's
  re-execution closure is git-blob-sha1-exact at the repo root:
  151 pins (the 146 pins embedded in the 124th script -- the 123rd
  kit's re-execution closure down to the 110th-host chains -- plus
  the 124th kit's five published files), 151/151 exact. All 151
  pins are published in the kit script so any future host can
  rebuild the exact mirror from the pin list alone.
- Window structure recount: 2 commits / 23 paths from the embedded
  pagination-aware collection; addsSum == stats.additions 2/2
  exact; 0 commits with an absent stats.additions; 0 raw-null file
  entries; the 1 non-kit commit touches 18 paths, 0 of which
  contains 'n11'; the 1 kit commit (21bdd46e) touches exactly its
  own namespace (4 files) plus its own session log; every commit
  fits on a single collection page (max 18 files < the 30-entry
  first page cap).
- Timestamp audit: 2/2 strictly increasing in list_commits chain
  order (21bdd46e 2026-12-05T06:57:24Z -> 334b38aa 07:35:31Z); no
  exception this window.
- Unchanged re-execution: the 124th kit script re-runs once from
  the repo root, rc=0, byte-identical to its published output (md5
  eb888261... / 67 lines). Single embedded re-run by design (the
  124th script costs ~105 s per run on this profile and the
  sandbox 300 s bash cap makes an embedded x2 the documented reset
  failure mode); the x2 determinism evidence is the 124th host's
  original four runs plus this host's two session runs (~104.6 s /
  ~104.5 s, both rc=0, byte-identical), recorded in
  output/audit-logs.txt Section C.
- Delegation recount: the 124th kit's five published files recount
  exactly (output md5 eb888261... / 67 lines, script md5
  ba4158bd... / 444 lines, README 11bafbf8... / 164 lines,
  audit-logs 4fc09ae5... / 114 lines, session log de62a19e... /
  142 lines); its script's embedded self-claims recount exactly:
  146 PINS (sha-exact subset of this kit's 151), 11-commit /
  89-path RECOL, 11 DATES with 0 non-monotonic pairs, 1 RAW_NULL
  content-matched to the known 2150a4fe census_m9_s19.jsonl entry,
  window bounds (7c2d793c, e8b07790], the 123rd kit commit
  485761ff carried in its KITS with matching namespace / session
  log / addsSum 867 and every KITS addsSum matched against its
  RECOL, PUB123 5 entries each re-verified against the pinned
  123rd-kit bytes, the 123rd delegation constants carried inside
  it (136/9/76/9/0/0, window (adf63123, 7c2d793c], 122nd kit sha
  206f2b90, 131-25-174-25-0-23, window (414f8f24, adf63123] with
  kit sha c2c3e5a9, PUB121 5, kit-4 arithmetic 5+46=51 with 43
  unique, 118th k6 md5/line claims), 118th k6 module BLOBS 46/43
  by import, all audited prose phrases found in its README.
- Negative controls A-E all fire; no-op guards in place.

## Instrument observations

- No raw-null file entries this window. One disclosure: the
  non-kit commit 334b38aa carries stats.deletions = 9 (the two
  modified knowledge items K1663 and K1687); the additions-only
  RECOL recount by design does not cover deletions, and no
  previous closeout window contained a commit with non-zero
  deletions, so this is the first window where that boundary of
  the recount is exercised. addsSum == stats.additions still
  holds 2/2 exactly.
- Delegation adaptations (disclosed): the 124th script's
  delegation constants are named A123_* and are read under those
  names; and this is the first delegation recount whose target
  script carries a non-empty RAW_NULLS list, which is
  content-matched rather than only counted.

## Parallel-lane state at push time

At the pre-push check the branch HEAD had advanced past the
window's upper bound to b54339af (the 124th host kit 2: the
second-host verification of the 122nd kit 2, 5 paths, addsSum
1245). Machine-checked: its 5 paths and this kit's 5 published
paths are disjoint, the 125th-host namespace is untouched, and no
commit duplicates this window's closeout audit. The window
(e8b07790, 334b38aa] is a fixed historical interval, so the kit's
embedded data is unaffected; b54339af belongs to the next closeout
window (334b38aa, new HEAD] together with this kit's own commit.
The 122nd kit 2's ~8-minute script second-host verification, the
oldest carried-over verification debt, is thereby closed by the
parallel session; that publication is only disclosed here.

## Result

FAILURES: 0. Four consecutive runs of the kit script
byte-identical (md5 607e038eaaa5f4c9b7a4e1816baafe16, 67 lines;
~105 s per run; all data embedded, no network at run time).

## Verdict-neutral statement

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity only; no
measurement was made.

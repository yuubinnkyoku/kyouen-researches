# 2026-12-05 n11 126th host: session closeout chain audit, window (334b38aa, 0836487e]

126th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Closeout chain audit of the 4-commit window (334b38aa, 0836487e],
which contains four kit commits and zero non-kit commits -- the
first all-kit closeout window: the parallel session's 124th host
kit 2 (b54339af, second-host verification of the 122nd kit 2),
this chain's own 125th host kit (71bbb84e), and the parallel
session's 124th host kits 3 and 4 (656c2e3b, 0836487e, fifth-host
verifications of the 121st kits 3 and 2). The session chain
125th -> 126th is closed at this window; the next closeout window
starts after 0836487e.

- Input integrity: the 126th-host mirror of the 125th kit's
  re-execution closure is git-blob-sha1-exact at the repo root:
  156 pins (the 151 pins embedded in the 125th script -- the
  124th kit's re-execution closure down to the 110th-host chains
  -- plus the 125th kit's five published files), 156/156 exact.
  All 156 pins are published in the kit script so any future
  host can rebuild the exact mirror from the pin list alone.
- Window structure recount: 4 commits / 20 paths from the
  embedded pagination-aware collection; addsSum ==
  stats.additions 4/4 exact (1245, 909, 675, 718); 0 commits
  with an absent stats.additions; 0 raw-null file entries;
  0 non-kit commits (the first all-kit closeout window, 20/20
  paths in kit namespaces); each of the 4 kit commits touches
  exactly its own namespace (4 files) plus its own session log;
  every commit fits on a single collection page (max 5 files <
  the 30-entry first page cap).
- Timestamp audit: 4/4 strictly increasing in list_commits chain
  order (b54339af 2026-12-05T08:13:22Z -> 71bbb84e 08:20:22Z ->
  656c2e3b 08:21:07Z -> 0836487e 08:27:13Z); no exception this
  window.
- Unchanged re-execution: the 125th kit script re-runs once from
  the repo root, rc=0, byte-identical to its published output (md5
  607e038e... / 67 lines). Single embedded re-run by design (the
  125th script costs ~107 s per run on this profile and the
  sandbox 300 s bash cap makes an embedded x2 the documented reset
  failure mode); the x2 determinism evidence is the 125th host's
  original four runs plus this host's two session runs (~107.3 s /
  ~107.3 s, both rc=0, byte-identical), recorded in
  output/audit-logs.txt Section C.
- Delegation recount: the 125th kit's five published files recount
  exactly (output md5 607e038e... / 67 lines, script md5
  73f6e37a... / 456 lines, README 9f547632... / 161 lines,
  audit-logs 68ef43bc... / 117 lines, session log 61263d81... /
  108 lines); its script's embedded self-claims recount exactly:
  151 PINS (sha-exact subset of this kit's 156), 2-commit /
  23-path RECOL, 2 DATES with 0 non-monotonic pairs, 0 RAW_NULLS,
  window bounds (e8b07790, 334b38aa], the 124th kit commit
  21bdd46e carried in its KITS with matching namespace / session
  log / addsSum 931 and every KITS addsSum matched against its
  RECOL, PUB124 5 entries each re-verified against the pinned
  124th-kit bytes, the 124th delegation constants carried inside
  it (146/11/89/11/0/1 with the raw-null content-matched to the
  2150a4fe census_m9_s19.jsonl entry, window (7c2d793c,
  e8b07790], 123rd kit sha 485761ff, 136-9-76-9-0-0, window
  (adf63123, 7c2d793c], 122nd kit sha 206f2b90,
  131-25-174-25-0-23, window (414f8f24, adf63123] with kit sha
  c2c3e5a9, PUB121 5, kit-4 arithmetic 5+46=51 with 43 unique,
  118th k6 md5/line claims), 118th k6 module BLOBS 46/43 by
  import, all audited prose phrases found in its README.
- Negative controls A-E all fire; no-op guards in place.

## Instrument observations

- No raw-null file entries this window; no commit carries a
  deletions field (all four are additions-only kit publications),
  so the deletions boundary exercised by the previous window is
  not exercised here. First all-kit closeout window: 0 non-kit
  commits, 20/20 paths in kit namespaces.
- Delegation adaptation (disclosed): the 125th script's KITS list
  references its own NS124 / LOG124 names, so the literal-only
  loader inherited from the 125th design raised KeyError; the
  loader was upgraded to resolve name references and string
  concatenations against the target script's own constants (at
  most 8 passes), with the resolved namespace / session log
  cross-checked against this kit's independently defined paths.
- Session incidents (all pre-publication, caught by the script's
  own runs, disclosed in output/audit-logs.txt Section G): the
  loader KeyError on KITS, a node.value.args vs node.args bug in
  the resolver's json.loads branch, and a RAW_NULL check that
  char-split the sha string with tuple(x). Two of the 151 batch
  mirror downloads returned an empty payload silently and were
  caught by the full-pin blob verification before any kit run.
  The published output is from the final script only.

## Parallel-lane state at push time

The window's upper bound 0836487e is the collection HEAD at
collection time (the parallel session's 124th host kit 4). A
final HEAD re-fetch is done immediately before the push; any
commit landing after that check lands on top of this kit and
belongs to the next closeout window (0836487e, new HEAD] together
with this kit's own commit. Machine-checked before push: new
paths and this kit's 5 published paths are disjoint, the
126th-host namespace is untouched, and no commit duplicates this
window's closeout audit.

## Result

FAILURES: 0. Four consecutive runs of the kit script
byte-identical (md5 4003cbfad88bf2f2243e0db56764ab2c, 70 lines;
~108 s per run; all data embedded, no network at run time).

## Verdict-neutral statement

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity only; no
measurement was made.

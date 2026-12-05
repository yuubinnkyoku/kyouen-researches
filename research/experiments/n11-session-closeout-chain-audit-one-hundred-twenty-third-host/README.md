# n11 123rd host (audit-only): session closeout chain audit, window (adf63123, 7c2d793c]

Experiment date: 2026-12-05. Long-term lane, 123rd host execution,
single kit of the session. Audit-only profile identical to hosts
104-122 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 9-commit window (adf63123, 7c2d793c],
which contains five kit commits (the 121st host kits 1-4 and the
122nd host kit); the other 4 commits are non-n11 parallel-lane
work (coplanar (5,5,6)/(5,6,6) T=14 witnesses, the K(5,5,6)=14
capacity exclusion, and the K1687 m=5 direct exact-5 cover
attack). The window enumeration, non-n11 isolation, kit
structure, timestamp audit, single embedded re-execution of the
122nd kit script, and delegation recount of the 122nd kit's five
published files and its script's embedded self-claims (including
its PUB121 record re-verified against the pinned 121st-kit
bytes). All pinned inputs were fetched byte-exact via
get_file_contents and pinned before any check ran. All data is
embedded in the kit script; no network is used at run time.

## Layers

- **[0] Input integrity**: the 123rd-host mirror of the 122nd
  kit's re-execution closure is git-blob-sha1-exact at the repo
  root: 136 pins (the 131 pins embedded in the 122nd script --
  the 121st kit's re-execution closure down to the 110th-host
  chains -- plus the 122nd kit's five published files), 136/136
  exact. All 136 pins are published in the kit script (not only
  the 131 the 122nd script embeds), so any future host can
  rebuild the exact mirror from the pin list alone.
- **[1] Window structure recount**: 9 commits / 76 paths recount
  from the embedded pagination-aware live collection with addsSum
  == stats.additions 9/9 exact; 0 commits with an absent
  stats.additions; 0 raw-null file entries; 4 non-kit commits
  touch 51 paths, 0 of which contains 'n11'; the 5 kit commits
  (the 121st host kits 1-4 and the 122nd host kit) each touch
  exactly their own namespace (4 files) plus their own session
  log; every commit fits on a single collection page (max 26
  files < the 30-entry first page cap).
- **[2] Timestamp audit**: 9 of 9 commit timestamps are strictly
  increasing in list_commits chain order (7ce6afc6
  2026-12-05T04:29:47Z -> 7c2d793c 05:00:06Z); no exception this
  window.
- **[3] Unchanged re-execution**: the 122nd kit script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `3a5a1093...` / 58 lines). The embedded
  re-execution is single by design: the 122nd script costs ~2
  minutes per run on this profile (its own embedded 121st
  re-execution dominates) and the sandbox 300 s bash cap makes an
  embedded x2 the documented reset failure mode; the x2
  determinism evidence is the 122nd host's original two runs plus
  this host's two session runs, all byte-identical to the
  published output and recorded in `output/audit-logs.txt`.
- **[4] Delegation recount**: the 122nd kit's five published
  files recount exactly (output md5 `3a5a1093...` / 58 lines,
  script md5 `6ff6ebf7...` / 379 lines, README `29e22fbc...` /
  145 lines, audit-logs `e75f372f...` / 98 lines, session log
  `9c80133c...` / 133 lines); its script's embedded self-claims
  recount exactly: 131 PINS (each also a 123rd-host pin with the
  same sha), 25-commit / 174-path RECOL, 25 DATES with 0
  non-monotonic pairs, 23 RAW_NULLS, window bounds (414f8f24,
  adf63123] with kit commit c2c3e5a9, PUB121 5 entries each
  re-verified against the pinned 121st-kit bytes (md5 and line
  count), the 121st delegation constants (30 PINS / 32 commits /
  306 paths / 32 dates / 2 raw-nulls / 6 kit shas, kit-4
  arithmetic 5 + 46 = 51 with 43 unique, 118th k6 output md5
  `616bac18...` / 49 lines and script md5 `21ab265a...` / 919
  lines); the 118th k6 module (pinned) imports and carries 46
  BLOBS / 43 unique; all audited prose phrases found in its
  README.
- **[5] Negative controls**: a tampered pin, a tampered
  re-collection entry, a swapped timestamp pair and a tampered
  published-output byte are all detected; no-op replace guards
  hold.

## Result

FAILURES: 0. Four consecutive runs byte-identical
(deterministic; ~112 s per run, dominated by the single embedded
re-execution of the 122nd kit script; all data embedded, no
network at run time).

## Provenance note

No new connector-instrument anomalies this window: addsSum ==
stats.additions 9/9 exact, 0 absent-additions commits, 0 raw-null
file entries, and every commit fits on a single collection page
(max 26 files < the 30-entry first page cap). The pagination-aware
collection and the absent-additions disclosure protocol were
exercised but not stressed this window.

The 136-file mirror of the 122nd kit's re-execution closure was
rebuilt byte-exact from the connector on this host (131 embedded
pins verified git-blob-sha1-exact, the five published files
verified md5-exact against the 122nd kit's own published record)
and every pin re-verified before this kit was generated.

One implementation incident, disclosed: the 122nd script's PUB121
constant is a dict literal whose keys are Name references, which
ast.literal_eval cannot resolve; the first version of this kit's
delegation recount raised KeyError: 'PUB121' at layer [4]. The
loader was replaced with a Name-resolving parser that
additionally verifies each PUB121 entry (md5 and line count)
against the pinned 121st-kit bytes -- a strictly stronger check
than a length-only recount.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-third-host/scripts/session-closeout-chain-audit-one-hundred-twenty-third-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `8f6501d98a416f6e9ddf2976923161e7`, 60 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The next closeout window (after 7c2d793c) remains unaudited until
the following closeout chain audit. The 122nd kit's re-execution
determinism rests on its host's original two runs, this host's
two session runs (recorded in `output/audit-logs.txt`) and this
kit's byte-exact pins. The heavy cascade kits (118th k6, 120th
kit 4) are pinned and recounted here transitively through the
122nd script's embedded claims but not re-executed. The 117th kit
7 (6ea5319d) second-host rerun still awaits a host with a
119-path mirror, and the measurement rows (13758 gate battery 50,
14103 WIN 11, 14103 LOSS+fresh 648/650, 16513 651-703) still await
a measurement host. The sandbox 300 s bash cap keeps the
one-heavy-run-per-command rule mandatory.

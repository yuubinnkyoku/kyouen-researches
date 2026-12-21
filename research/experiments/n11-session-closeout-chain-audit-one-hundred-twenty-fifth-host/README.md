# n11 125th host (audit-only): session closeout chain audit, window (e8b07790, 334b38aa]

Experiment date: 2026-12-05. Long-term lane, 125th host execution,
single kit of the session. Audit-only profile identical to hosts
104-124 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 2-commit window (e8b07790, 334b38aa],
which contains one kit commit (the 124th host kit); the other
commit is non-n11 parallel-lane work (the K1689/K1690/K1691
signed-incidence m-ovoid publication: the uniform-point theorem,
the search calibration and the Q9.1 literature status). The window
enumeration, non-n11 isolation, kit structure, timestamp audit,
single embedded re-execution of the 124th kit script, and
delegation recount of the 124th kit's five published files and its
script's embedded self-claims (including its PUB123 record
re-verified against the pinned 123rd-kit bytes). All pinned inputs
were fetched byte-exact via get_file_contents and pinned before any
check ran. All data is embedded in the kit script; no network is
used at run time.

## Layers

- **[0] Input integrity**: the 125th-host mirror of the 124th
  kit's re-execution closure is git-blob-sha1-exact at the repo
  root: 151 pins (the 146 pins embedded in the 124th script -- the
  123rd kit's re-execution closure down to the 110th-host chains
  -- plus the 124th kit's five published files), 151/151 exact.
  All 151 pins are published in the kit script, so any future
  host can rebuild the exact mirror from the pin list alone.
- **[1] Window structure recount**: 2 commits / 23 paths recount
  from the embedded pagination-aware collection with addsSum ==
  stats.additions 2/2 exact; 0 commits with an absent
  stats.additions; 0 raw-null file entries; the 1 non-kit commit
  (the K1689/K1690/K1691 signed-incidence m-ovoid work) touches 18
  paths, 0 of which contains 'n11'; the 1 kit commit (the 124th
  host kit) touches exactly its own namespace (4 files) plus its
  own session log; every commit fits on a single collection page
  (max 18 files < the 30-entry first page cap).
- **[2] Timestamp audit**: 2 of 2 commit timestamps are strictly
  increasing in list_commits chain order (21bdd46e
  2026-12-05T06:57:24Z -> 334b38aa 07:35:31Z); no exception this
  window.
- **[3] Unchanged re-execution**: the 124th kit script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `eb888261...` / 67 lines). The embedded
  re-execution is single by design: the 124th script costs ~105 s
  per run on this profile (its own embedded 123rd re-execution
  dominates) and the sandbox 300 s bash cap makes an embedded x2
  the documented reset failure mode; the x2 determinism evidence
  is the 124th host's original four runs plus this host's two
  session runs, all byte-identical to the published output and
  recorded in `output/audit-logs.txt`.
- **[4] Delegation recount**: the 124th kit's five published files
  recount exactly (output md5 `eb888261...` / 67 lines, script md5
  `ba4158bd...` / 444 lines, README `11bafbf8...` / 164 lines,
  audit-logs `4fc09ae5...` / 114 lines, session log `de62a19e...`
  / 142 lines); its script's embedded self-claims recount exactly:
  146 PINS (each also a 125th-host pin with the same sha),
  11-commit / 89-path RECOL, 11 DATES with 0 non-monotonic pairs,
  1 RAW_NULL content-matched to the known 2150a4fe
  census_m9_s19.jsonl entry, window bounds (7c2d793c, e8b07790],
  the 123rd kit commit 485761ff carried in its KITS with matching
  namespace / session log / addsSum 867 and every KITS addsSum
  matched against its RECOL, PUB123 5 entries each re-verified
  against the pinned 123rd-kit bytes (md5 and line count), the
  123rd delegation constants carried inside it (136 PINS / 9
  commits / 76 paths / 9 dates / 0 raw-nulls / window (adf63123,
  7c2d793c] / 122nd kit sha 206f2b90 / 131-25-174-25-0-23 /
  window (414f8f24, adf63123] with kit sha c2c3e5a9 / PUB121 5 /
  kit-4 arithmetic 5 + 46 = 51 with 43 unique / 118th k6 output
  md5 `616bac18...` / 49 lines and script md5 `21ab265a...` / 919
  lines); the 118th k6 module (pinned) imports and carries 46
  BLOBS / 43 unique; all audited prose phrases found in its README.
- **[5] Negative controls**: a tampered pin, a tampered
  re-collection entry, a swapped timestamp pair and a tampered
  published-output byte are all detected; no-op replace guards
  hold.

## Result

FAILURES: 0. Four consecutive runs byte-identical
(deterministic; ~105 s per run, dominated by the single embedded
re-execution of the 124th kit script; all data embedded, no
network at run time).

## Provenance note

No raw-null file entries this window; both commits fit on a single
collection page (max 18 files < the 30-entry first page cap). One
disclosure: the non-kit commit 334b38aa carries stats.deletions = 9
(the two modified knowledge items K1663 and K1687); the
additions-only RECOL recount by design does not cover deletions,
and no previous closeout window contained a commit with non-zero
deletions, so this is the first window where that boundary of the
recount is exercised. addsSum == stats.additions still holds 2/2
exactly (931 and 2312).

The 151-file mirror of the 124th kit's re-execution closure was
rebuilt byte-exact from the connector on this host (146 embedded
pins verified git-blob-sha1-exact, the 124th kit's five published
files verified against their GitHub listing blob shas -- matching
the 124th host's published fetch-back shas exactly -- with
md5/line counts recomputed here) and every pin re-verified before
this kit was generated.

Two structural notes, disclosed in `output/audit-logs.txt` Section
G: the 124th script's delegation constants are named A123_* (they
carry the 123rd script's self-claims) and are read under those
names; and this is the first delegation recount whose target
script carries a non-empty RAW_NULLS list (the 2150a4fe
census_m9_s19.jsonl entry), which is content-matched against the
known raw-null rather than only counted -- a strictly stronger
check than the previous length-only comparisons.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fifth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `607e038eaaa5f4c9b7a4e1816baafe16`, 67 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The next closeout window (after 334b38aa) remains unaudited until
the following closeout chain audit; it already contains the
parallel session's 124th host kit 2 (b54339af, the second-host
verification of the 122nd kit 2) and will contain this kit's own
commit. The 124th kit's re-execution determinism rests on its
host's original four runs, this host's two session runs (recorded
in `output/audit-logs.txt`) and this kit's byte-exact pins. The
heavy cascade kits (118th k6, 120th kit 4) are pinned and
recounted here transitively through the 124th script's embedded
claims but not re-executed. The 122nd kit 2's ~8-minute script
has now been second-host verified by the parallel session's
124th host kit 2 (b54339af), closing the oldest carried-over
verification debt; that publication belongs to the next window
and is only disclosed here. The measurement rows (13758 gate
battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
651-703) still await a measurement host. The sandbox 300 s bash
cap keeps the one-heavy-run-per-command rule mandatory.

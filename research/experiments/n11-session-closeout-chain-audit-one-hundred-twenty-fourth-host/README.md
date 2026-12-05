# n11 124th host (audit-only): session closeout chain audit, window (7c2d793c, e8b07790]

Experiment date: 2026-12-05. Long-term lane, 124th host execution,
single kit of the session. Audit-only profile identical to hosts
104-123 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 11-commit window (7c2d793c, e8b07790],
which contains two kit commits (the 123rd host kit and the 122nd
host kit 2, the second-host verification of the 117th kit 7); the
other 9 commits are non-n11 parallel-lane work (the K1688 even-q
census, the K1689 q=8 F(m) table, the q=7 mu-level census m=10..12
and its m=7..9 extension, the q=7 mu+1 level census m=10,11, the
m=10 s22 full solution list, the m=11 s23 solution list parts 1/2
and 2/2, and the 2-part publication doc). The window enumeration,
non-n11 isolation, kit structure, timestamp audit, single embedded
re-execution of the 123rd kit script, and delegation recount of
the 123rd kit's five published files and its script's embedded
self-claims (including its PUB122 record re-verified against the
pinned 122nd-kit bytes). All pinned inputs were fetched byte-exact
via get_file_contents and pinned before any check ran. All data is
embedded in the kit script; no network is used at run time.

## Layers

- **[0] Input integrity**: the 124th-host mirror of the 123rd
  kit's re-execution closure is git-blob-sha1-exact at the repo
  root: 146 pins (the 136 pins embedded in the 123rd script -- the
  122nd kit's re-execution closure down to the 110th-host chains
  -- plus the 123rd kit's five published files and the 122nd kit
  2's five published files), 146/146 exact. All 146 pins are
  published in the kit script, so any future host can rebuild the
  exact mirror from the pin list alone.
- **[1] Window structure recount**: 11 commits / 89 paths recount
  from the embedded pagination-aware live collection with addsSum
  == stats.additions 11/11 exact; 0 commits with an absent
  stats.additions; 1 raw-null file entry (2150a4fe,
  four-row-q7-mu-level-census census_m9_s19.jsonl, status added)
  matching the RECOL nulls exactly, with that commit's non-null
  addsSum still equal to its stats.additions; 9 non-kit commits
  touch 79 paths, 0 of which contains 'n11'; the 2 kit commits
  (the 123rd host kit and the 122nd host kit 2) each touch exactly
  their own namespace (4 files) plus their own session log; every
  commit fits on a single collection page (max 21 files < the
  30-entry first page cap).
- **[2] Timestamp audit**: 11 of 11 commit timestamps are strictly
  increasing in list_commits chain order (419eb59c
  2026-12-05T05:18:48Z -> e8b07790 06:15:23Z); no exception this
  window.
- **[3] Unchanged re-execution**: the 123rd kit script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `8f6501d9...` / 60 lines). The embedded
  re-execution is single by design: the 123rd script costs ~108 s
  per run on this profile (its own embedded 122nd re-execution
  dominates) and the sandbox 300 s bash cap makes an embedded x2
  the documented reset failure mode; the x2 determinism evidence
  is the 123rd host's original four runs plus this host's two
  session runs, all byte-identical to the published output and
  recorded in `output/audit-logs.txt`.
- **[4] Delegation recount**: the 123rd kit's five published files
  recount exactly (output md5 `8f6501d9...` / 60 lines, script md5
  `254dd3ad...` / 427 lines, README `9181f698...` / 148 lines,
  audit-logs `9cc7368c...` / 102 lines, session log `0c03fb8e...`
  / 130 lines); its script's embedded self-claims recount exactly:
  136 PINS (each also a 124th-host pin with the same sha),
  9-commit / 76-path RECOL, 9 DATES with 0 non-monotonic pairs, 0
  RAW_NULLS, window bounds (adf63123, 7c2d793c], the 122nd kit
  commit 206f2b90 carried in its KITS with matching namespace /
  session log / addsSum 813 and every KITS addsSum matched against
  its RECOL, PUB122 5 entries each re-verified against the pinned
  122nd-kit bytes (md5 and line count), the 122nd delegation
  constants (131 PINS / 25 commits / 174 paths / 25 dates / 23
  raw-nulls / window (414f8f24, adf63123] with kit sha c2c3e5a9 /
  PUB121 5 / kit-4 arithmetic 5 + 46 = 51 with 43 unique / 118th
  k6 output md5 `616bac18...` / 49 lines and script md5
  `21ab265a...` / 919 lines); the 118th k6 module (pinned) imports
  and carries 46 BLOBS / 43 unique; all audited prose phrases
  found in its README.
- **[5] Negative controls**: a tampered pin, a tampered
  re-collection entry, a swapped timestamp pair and a tampered
  published-output byte are all detected; no-op replace guards
  hold.

## Result

FAILURES: 0. Four consecutive runs byte-identical
(deterministic; ~108 s per run, dominated by the single embedded
re-execution of the 123rd kit script; all data embedded, no
network at run time).

## Provenance note

One connector-instrument observation this window: commit 2150a4fe
carries one file entry with a null additions field
(census_m9_s19.jsonl, status added) -- the first raw-null entry
since the 23 raw-nulls of the (414f8f24, adf63123] window. The
commit's non-null addsSum (14297) still equals its
stats.additions, so the addsSum == stats.additions recount holds
11/11 with the null disclosed rather than normalized. Otherwise
no anomalies: 0 absent-additions commits, and every commit fits on
a single collection page (max 21 files < the 30-entry first page
cap).

The 146-file mirror of the 123rd kit's re-execution closure was
rebuilt byte-exact from the connector on this host (136 embedded
pins verified git-blob-sha1-exact, the ten published files
verified against their GitHub listing blob shas with md5/line
counts recomputed here) and every pin re-verified before this kit
was generated.

No loader incident this time: the 123rd script's PUB122 constant
is a plain string-keyed dict literal that the standard
ast.literal_eval loader resolves directly (unlike the 122nd
script's Name-keyed PUB121). One structural adaptation, disclosed:
the 123rd script carries no KIT_SHA constant; its window
kit-commit identity is carried by its KITS list instead, and this
kit's delegation recount verifies the 122nd kit commit 206f2b90
there (namespace, session log, addsSum 813) and additionally
matches every KITS addsSum against its own RECOL -- a strictly
stronger check than the previous KIT_SHA equality.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fourth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-fourth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `eb888261bd7e85b6cc2b9644331beaac`, 67 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The next closeout window (after e8b07790) remains unaudited until
the following closeout chain audit. The 123rd kit's re-execution
determinism rests on its host's original four runs, this host's
two session runs (recorded in `output/audit-logs.txt`) and this
kit's byte-exact pins. The heavy cascade kits (118th k6, 120th
kit 4) are pinned and recounted here transitively through the
123rd script's embedded claims but not re-executed. The 122nd kit
2 (the 117th-kit-7 second-host verification) is pinned and
namespace-checked in this window but its ~8-minute script is not
re-executed on this host; its determinism rests on its host's
published runs. The measurement rows (13758 gate battery 50,
14103 WIN 11, 14103 LOSS+fresh 648/650, 16513 651-703) still await
a measurement host. The sandbox 300 s bash cap keeps the
one-heavy-run-per-command rule mandatory.

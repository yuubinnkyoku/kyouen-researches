# n11 122nd host (audit-only): session closeout chain audit, window (414f8f24, adf63123]

Experiment date: 2026-12-05. Long-term lane, 122nd host execution,
single kit of the session. Audit-only profile identical to hosts
104-121 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 25-commit window (414f8f24, adf63123],
which contains the single kit commit c2c3e5a9 (the 121st-host kit);
the other 24 commits are non-n11 parallel-lane work (q5/mu/m19, a
coplanar 3d box experiment, the K1685 spectrum item, and the
K1686/K1687 renumbering). The window enumeration, non-n11
isolation, kit structure, timestamp audit, single embedded
re-execution of the 121st kit script, and delegation recount of
the 121st kit's five published files and its script's embedded
self-claims. All pinned inputs were fetched byte-exact via
get_file_contents and pinned by git blob sha1 before any check
ran. All data is embedded in the kit script; no network is used
at run time.

## Layers

- **[0] Input integrity**: the 122nd-host mirror of the 121st
  kit's re-execution closure is git-blob-sha1-exact at the repo
  root: 131 pins (the 121st kit's five published files, the 30
  pins embedded in its script, and the remaining cascade closure
  down to the 110th-host chains), 131/131 exact. All 131 pins are
  published in the kit script (not only the 30 the 121st script
  embeds), so any future host can rebuild the exact mirror from
  the pin list alone.
- **[1] Window structure recount**: 25 commits / 174 paths recount
  from the embedded pagination-aware live collection with addsSum
  == stats.additions 21/25 exact; the 4 remaining commits carry an
  absent stats.additions with all per-file additions null
  (0-normalized and disclosed: the four byte-exact re-push commits
  6f19e76e/b36c50e41/7d375a2c/13f27ca61); 23 raw-null file entries
  disclosed; 24 non-kit commits touch 169 paths, 0 of which
  contains 'n11'; the one kit commit c2c3e5a9 touches exactly its
  own namespace (4 files) plus its own session log; the 31-file
  commit 1f74cbe6b7 spans collection pages [30, 1] (the first page
  caps at 30 entries; the addsSum deficit of 154 exposed the
  truncation and page 2, holding the K1685 item with
  additions=154, closed it).
- **[2] Timestamp audit**: 25 of 25 commit timestamps are strictly
  increasing in list_commits chain order (21e0be34
  2026-12-05T02:31:44Z -> adf63123 04:25:08Z); no exception this
  window (the previous window's da8a847d non-monotonicity remains
  recorded there).
- **[3] Unchanged re-execution**: the 121st kit script re-runs once
  from the repo root, exits 0 and is byte-identical to its
  published output (md5 `5ae02715...` / 56 lines). The embedded
  re-execution is single by design: the 121st script costs ~108 s
  per run on this profile and the sandbox 300 s bash cap makes an
  embedded x2 the reset failure mode documented by the
  118th/120th/121st hosts; the x2 determinism evidence is the
  121st host's original two runs plus this host's two session
  runs, all byte-identical to the published output and recorded
  in `output/audit-logs.txt`.
- **[4] Delegation recount**: the 121st kit's five published files
  recount exactly (output md5 `5ae02715...` / 56 lines, script md5
  `db6c7ab5...` / 380 lines, README `293f564e...` / 126 lines,
  audit-logs `a379c8ea...` / 94 lines, session log `26ab39ba...` /
  108 lines); its script's embedded self-claims recount exactly:
  30 PINS (each also a 122nd-host pin with the same sha),
  32-commit / 306-path RECOL, 32 DATES with the one da8a847d
  non-monotonic pair, 2 RAW_NULLS, 6 KIT_SHAS, kit-4 pin arithmetic
  5 + 46 = 51 (43 unique), 118th k6 output md5 `616bac18...` / 49
  lines and script md5 `21ab265a...` / 919 lines; the 118th k6
  module (pinned) imports and carries 46 BLOBS / 43 unique; all
  audited prose phrases found in its README.
- **[5] Negative controls**: a tampered pin, a tampered re-collection
  entry, a swapped timestamp pair and a tampered published-output
  byte are all detected; no-op replace guards hold.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~108 s per run, dominated by the single embedded re-execution of
the 121st kit script; all data embedded, no network at run time).

## Provenance note

Two new connector-instrument observations, disclosed: (a) four
commits (6f19e76e, b36c50e41, 7d375a2c, 13f27ca61) return an
absent stats.additions with every per-file additions entry null;
all four are byte-exact re-pushes of already-published bytes, and
they are recorded as 0-normalized with full disclosure instead of
being silently counted as exact; (b) the 31-file commit 1f74cbe6b7
spans collection pages [30, 1]: the first page caps at 30 entries,
the addsSum deficit of 154 exposed the truncation, and page 2
(the K1685 item, additions=154) closed it -- a concrete
demonstration of the value of the pagination-aware collection
this and prior window kits use.

The 131-file mirror of the 121st kit's re-execution closure (the
dependency closure of the 29 cascade scripts down to the
110th-host chains, plus the published files) was rebuilt
byte-exact from the connector on this host and every pin
re-verified before this kit was generated. The first
reconstruction attempt was incomplete (three missing closure
files, FAILURES: 3 on the 121st script's verification run); the
closure was extended until the prereg BLOBS .py closure was
complete and the run came back FAILURES: 0.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-one-hundred-twenty-second-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `3a5a10932d5aa816f4837592a5de84af`, 58 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The next closeout window (after adf63123) remains unaudited until
the following closeout chain audit. The 121st kit's re-execution
determinism rests on its host's original two runs, this host's
two session runs (recorded in `output/audit-logs.txt`) and this
kit's byte-exact pins. The heavy cascade kits (118th k6, 120th
kit 4) are pinned and recounted here transitively through the
121st script's embedded claims but not re-executed. The 117th kit
7 (6ea5319d) second-host rerun still awaits a host with a
119-path mirror, and the measurement rows (13758 gate battery 50,
14103 WIN 11, 14103 LOSS+fresh 648/650, 16513 651-703) still await
a measurement host. The sandbox 300 s bash cap keeps the
one-heavy-run-per-command rule mandatory.

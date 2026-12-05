# n11 121st host (audit-only): session closeout chain audit, window (b77e442a, 414f8f24]

Experiment date: 2026-12-05. Long-term lane, 121st host execution,
single kit of the session. Audit-only profile identical to hosts
104-120 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 32-commit window (b77e442a, 414f8f24],
which contains the six kit commits 4a19f22b (119th kit 3), d993d032
(118th kit 6), 0fb6b713 (120th kit 1), 2d979183 (120th kit 2),
143e550a (120th kit 3) and 414f8f24 (120th-host kit 4, the
second-host verification of the 118th kit 6 published by a parallel
lane instance mid-session). The window enumeration, non-n11
isolation, kit structure, timestamp audit, re-execution of the
three cheap window kit scripts, and delegation-recount of the two
cost-exponential window kits. All pinned inputs were fetched
byte-exact via get_file_contents and pinned by git blob sha1
before any check ran. All data is embedded in the kit script; no
network is used at run time.

## Layers

- **[0] Input integrity**: the six window kit commits' 30 published
  files (6 kits x (namespace 4 + own session log)) are
  git-blob-sha1-exact at the repo root (30/30 pins).
- **[1] Window structure recount**: 32 commits / 306 paths recount
  from the embedded pagination-aware live collection with addsSum
  == stats.additions 32/32 (2 raw-null additions entries recorded
  as 0 and disclosed: 974220de's K1669 knowledge item and
  da8a847d's w37 step3.log); 26 non-kit commits touch 276 paths, 0
  of which contains 'n11'; the 6 kit commits each touch exactly
  their own namespace (4 files) plus their own session log.
- **[2] Timestamp audit**: 31 of 32 commit timestamps are strictly
  increasing; the one exception is da8a847d (K1664 lane,
  2026-12-04T19:03:33Z), which sits between d0627bf7 (00:28:21Z)
  and 974220de (00:35:13Z) in list_commits chain order -- a
  late-pushed commit with a non-monotonic timestamp, recorded as
  an observed instrument fact (the connector exposes no parent
  SHAs, so chain position is list_commits order, consistent with
  every prior window audit of this linear history).
- **[3] Unchanged re-execution**: the 120th host kits 1, 2 and 3
  re-run twice each from the repo root, all exit 0 and are
  byte-identical to their published outputs (kit 3 internally
  re-executes the 119th kit 3 twice, which internally re-executes
  the five (6ea5319d, b77e442a] window kit scripts).
- **[4] Delegation recount**: the 118th kit 6 published output
  (md5 `616bac18...`, 49 lines, FAILURES: 0) and script (md5
  `21ab265a...`, 919 lines), and the in-window 120th-host kit 4
  that second-host-verified it (own script md5 `cb5ee23b...`, 338
  lines; 5 own PINS on the 118th kit 6's five published files plus
  the 46-entry / 43-unique BLOBS imported from the 118th k6 module
  = 51 pins; output md5 `9258e15d...`, 63 lines; FAILURES: 0, all
  audited prose phrases found) recount exactly from their pinned
  bytes. Neither heavy script is re-executed here: the RNG-chain
  re-execution cost is exponential, T(n) = 2 T(n-1) per chain
  level (118th k6 ~155 s per run, the 120th kit 4 ~310 s), a
  disclosed deviation from the 119th kit 3 pattern that re-executed
  all five of its (cheap) window kits.
- **[5] Negative controls**: a tampered re-collection entry, a
  tampered pin, a swapped timestamp pair and a tampered
  published-output byte are all detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~2 min per run, dominated by the re-execution of the three cheap
window kits x2; all data embedded, no network at run time).

## Provenance note

This host's execution environment suffered a full workspace reset
mid-session: two ~155 s executions of the 118th kit 6 script were
launched in a single bash command, hit the 300 s sandbox cap, and
the reset wiped the workspace (the same failure mode the 118th host
documented). The repo mirror (21 scripts, 100 pinned files, the
window kits' published files) was rebuilt byte-exact from the
connector afterwards and every pin re-verified before this kit was
generated. Lesson recorded: one heavy run per bash command.

A parallel lane instance published the 120th-host kit 4 (commit
414f8f24, 2026-12-05T03:20:40Z) while this host worked. The
planned third-host rerun of the 118th kit 6 was dropped as a
would-be duplicate and this closeout audit of the window that now
contains kit 4 was produced instead; kit 4 is audited here by
delegation recount (layer [4]).

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11 empty
board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-one-hundred-twenty-first-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `5ae02715081b8d3ec4a4ffcacebe5259`, 56 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The next closeout window (after 414f8f24) remains unaudited until
the following closeout chain audit. The two cost-exponential kits
are pinned and self-claim-recounted here but not re-executed on
this host; their re-execution determinism rests on the 120th-host
kit 4's own two-run byte-identical treatment plus this kit's
byte-exact pins. The 117th kit 7 (6ea5319d) second-host rerun
still awaits a host with a 119-path mirror, and the measurement
rows (13758 gate battery 50, 14103 WIN 11, 14103 LOSS+fresh
648/650, 16513 651-703) still await a measurement host. The
sandbox 300 s bash cap makes any future re-execution of the heavy
cascade kits require one run per command, detached or split.

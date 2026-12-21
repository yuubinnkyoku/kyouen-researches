# 2026-12-05 n11 121st host kit 4: second-host verification of the 120th kit 3 (session closeout chain audit, window (6ea5319d, b77e442a], fourth host)

121st long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements.

## What was done

Second-host verification of the 120th host's kit 3 (namespace
n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host,
commit 143e550a), which third-host verified the 119th kit 3
(closeout chain audit of the 22-commit window (6ea5319d,
b77e442a]). With the 120th kit 3's own chain this makes the
window chain-audit content fourth-host verified.

Closure work: making the 120th kit 3's internal re-execution
chain runnable on this host required mirroring the prereg
chain 112th-118th (the 118th prereg kit re-executes the 117th,
..., down to the 112th base kit); all 25 prereg-chain blob
pins verify exact and the whole chain re-executes rc=0 /
FAILURES: 0 on this host.

- Input integrity: the 120th kit 3's five published files are
  git-blob-sha1-exact at the repo root (5/5 pins, fetched
  byte-exact via the connector), and its own 30-pin check (its
  5 pins of the 119th kit 3's published files plus the 119th
  kit 3's 25 kit-file pins) recounts exact (30/30).
- Unchanged re-execution: the published script re-run twice
  from the repo root exits 0 both times; both runs
  byte-identical to the published output (md5
  dfff782d94d98b127618a11ffa998ed3, 39 lines) and to each
  other (~105 s per run; each run internally re-executes the
  119th kit 3 script, the five window kit scripts, and
  transitively the prereg chain 112th-118th). Fourth host;
  determinism holds.
- Prose-vs-data: the 119th kit 3's claims recount exactly (22
  window commits / 88 paths, addsSum == stats.additions 22/22,
  17 non-kit commits / 63 paths / 0 n11 paths, 5 kit commits
  each exactly 5 files, 25 kit-file pins, 5 re-execution
  entries, 22 timestamps strictly increasing); all audited
  prose phrases are found in the 120th kit 3's published
  bytes.
- Fourth live re-collection: all 22 window commits
  re-collected pagination-aware at the 121st-host verification
  HEAD match the 120th kit 3's embedded window exactly (22/22:
  page sizes, stats.additions, complete file lists) and all 22
  commit timestamps match; 0 raw-null additions entries this
  time.
- Negative controls: tampered re-collection entry, swapped
  timestamp pair, tampered pin, tampered published-output byte
  all detected; no-op guards.

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
all data embedded, no network at run time).

## Files

- scripts/session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host.py
- output/second-host-verification.txt (md5 1f8d9000d33649bb16a7fba740ee79b0, 41 lines)
- output/audit-logs.txt
- README.md
- this session log

## Epistemic status

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No
verdict is consumed; all rows are adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner; nodes/wall_s
are df-pn bookkeeping. This kit audits session-chain integrity
and observation-instrument integrity only; no measurement was
made.

# n11 119th host (audit-only), kit 3: session closeout chain audit of the window (6ea5319d, b77e442a]

Experiment date: 2026-12-04. Long-term lane, 119th host execution,
third kit of the session. Profile identical to hosts 104-118:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

Closeout audit of the session-chain window from the 117th closeout
HEAD 6ea5319d (117th kit 7) through the 119th kit 2 b77e442a,
covering the 118th session's two pagination-audit kits, the
parallel session's prereg-verification kit, and this session's
kits 1 and 2. All commit metadata was collected pagination-aware
(the get_commit 30-files-per-page truncation found by the 118th
kit 1); the largest window commit has 13 files, so page 1 was
already complete for every commit, and the collection procedure
paged regardless.

## Layers

- **[0] Window enumeration**: 22 distinct commits, timestamps
  strictly increasing 2026-12-04T22:15:50Z -> 23:30:09Z, 88 paths
  total, addsSum == stats.additions 22/22.
- **[1] Non-n11 isolation**: the 17 non-kit commits touch 63
  paths, 0 of which contains 'n11'.
- **[2] Kit structure**: the 5 kit commits (118th k1 41af6af0,
  118th k2 9e0b941a, parallel f1ed8f1c, 119th k1 2947c45e, 119th
  k2 b77e442a) each touch exactly 5 files: 4 inside their own
  namespace plus their own session log; all 25 kit files are
  blob-sha1-exact at the repo root and additions == local line
  counts (25/25).
- **[3] Re-execution**: all five kit scripts re-run from the repo
  root exit 0 and are byte-identical to their published outputs
  (md5s fdfe014d / 769c6ad0 / 198e2662 / c69da347 / d93bb2f5).
- **[4] Negative controls**: injected n11 path, broken timestamp
  order, tampered kit blob, tampered stats all detected; no-op
  replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~26 s per run; all data embedded, no network at run time). The
session chain 114th -> 119th is closed at this window; the next
closeout window starts after b77e442a.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-nineteenth-host/scripts/session-closeout-chain-audit-one-hundred-nineteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `081952b0cb93b00cd89a9a3645f58d8a`, 35 lines), deterministic
across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The parallel session may push further kits after b77e442a; they
belong to the next closeout window. The 117th kit 7 (6ea5319d)
second-host re-execution carried over from the 118th session
remains deferred (its 119 pinned paths make the mirror rebuild
heavy); it does not block this window's closeout because the 117th
closeout already verified that window and this kit re-verifies the
window boundary commit's blob-exact presence.

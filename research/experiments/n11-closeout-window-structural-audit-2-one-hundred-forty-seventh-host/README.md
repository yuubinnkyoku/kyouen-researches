# n11 147th host kit 3 (audit-only): structural closeout chain audit of the window (a630ca6c, 451ff71a] - 9 commits

Experiment date: 2026-12-06. Long-term lane, 147th host execution, third
kit of the session (kit 1: the heavy window (2f90acb9, a630ca6c], commit
572b55bd; kit 2: the 139th kit 1 second-host verification + payload
repair, commits 105e91b0 + 451ff71a). Audit-only profile identical to
hosts 104-146. No game-theoretic measurement was made in this kit and
none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The next closeout window after the 147th kit 1 audit: the 9-commit
first-parent chain (a630ca6c, 451ff71a] on main, collected live on
2026-12-06 (~06:26Z to ~06:48Z commit dates). Every commit fit on a
single get_commit stats page (max 29 files; perPage=100 pagination
available but unneeded - no pagination-30 truncation fact arises in this
window, unlike the previous one).

## Window contents (9 commits, 97 path-instances, addsSum 29,830 / delsSum 17)

| # | Commit | Lane | Paths | adds/dels |
|---|---|---|---|---|
| 1 | 998ed63f | K1728 math (six-row mod-9 occupied-row bound) | 16 | 1013/2 |
| 2 | 80e3be10 | 146th host kit 1 (138th kit 5 second-host) | 6 | 5299/0 |
| 3 | 14c627ca | K1728 correction (relations + QR0 addendum) | 9 | 300/0 |
| 4 | 572b55bd | 147th host kit 1 (closeout audit of (2f90acb9, a630ca6c]) | 5 | 7829/0 |
| 5 | 23fcffd4 | K1728 addendum 3 (curated modulus hunt) | 10 | 213/14 |
| 6 | 8aed7501 | omp worker logs W46-W56 (log-only) | 11 | 3482/0 |
| 7 | 33dea4eb | (1,1,3) split-run receipts + LRAT records (A(2647) <= 1321) | 29 | 8237/0 |
| 8 | 105e91b0 | 139th kit 1 payload repair (147th host, disclosed) | 2 | 2636/1 |
| 9 | 451ff71a | 147th host kit 2 (139th kit 1 second-host verification) | 9 | 821/0 |

## Verified structure (all offline-re-derivable from the embedded data)

- Arithmetic 9/9: per-file additions/deletions sums equal the recorded
  stats on every commit; window aggregates re-derived (97 path-instances,
  addsSum 29,830, delsSum 17).
- Date monotonicity: committer dates strictly increasing 06:26:16Z ->
  06:48:33Z; author == committer date on all 9.
- Parent adjacency 9/9: linear first-parent chain, bound link
  998ed63f -> a630ca6c, no merges in the walk.
- Ancestry: the head walk contains the bound walk as an exact prefix -
  35/35 positions compared at offset 9, zero mismatches, deepest
  compared 837be1b9 (head walk perPage=45 vs bound walk perPage=35).
- Kit separation: every experiment-touching commit stays inside a single
  experiment dir; the 3 K1728 commits (998ed63f, 14c627ca, 23fcffd4)
  share the six-row-occupied-row-bound-mod9-20261206 namespace as
  disclosed in-place updates; 105e91b0 touches exactly 2 files inside the
  139th kit dir (the disclosed repair); 8aed7501 is log-only; 33dea4eb
  adds 29 files under one experiment output dir.
- Blob pins (git blob sha1, collected live via get_file_contents):
  146th kit README 203471b7..., 147th kit 1 README 3d0bffdb... (equal to
  the pin published inside that kit itself), 147th kit 2 README
  1448a48d..., six-row mod-9 experiment README 536db3e7..., K1728 item
  64763443... (5 pins).

## Negative controls

T1 tampered per-file addition, T2 removed path-instance, T3 swapped
dates, T4 broken parent link, T5 tampered ancestry position, T6 wrong
blob pin, T7 duplicated commit sha, T8 tampered window aggregate - all
eight detected by the same mechanisms that produce the PASS results.

## Files

| Path | Role |
|---|---|
| `scripts/closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py` | offline verifier (embedded live-collected window data, checks [0]-[9], negative controls T1-T8) |
| `output/structural-audit.txt` | the verifier's output (three runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py
```

Offline, no dependencies. A future host re-collects the window from main
(get_commit detail=stats perPage=100 for the 9 shas, sha-scoped
list_commits perPage=2 walks for parents, perPage=45/35 walks for the
ancestry comparison, get_file_contents for the 5 blob pins) and compares
against the embedded constants; the verifier itself re-derives every
aggregate from the embedded per-file data.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain UNKNOWN
at every point.

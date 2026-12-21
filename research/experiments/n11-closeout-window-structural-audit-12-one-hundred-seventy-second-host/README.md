# Closeout window structural audit 12 (172nd host kit, nominal at build time)

Structural audit of the closeout window **(337bffb8, c05e2e41]** on
`yuubinnkyoku/kyouen-researches` main: **265 commits** landed between
2026-12-06T10:32:00Z (eecc03d3, n11 150th host kit 3) and 2026-12-07T05:55:17Z
(c05e2e41, n11 170th host). The previous audited boundary is 337bffb8
(151st host kit 1 audited (63976e47, 337bffb8]); this kit closes the
accumulated backlog window named in the 161st-168th and 170th session
resume notes. Audit-only: no measurement, no verdict consumption; the
standard 11x11 empty board remains UNKNOWN.

## Collection (2026-12-07 ~06:06Z, this host)

- `list_commits` (date order) walked back from the window end to the
  boundary commit 337bffb8 (excluded): 265 commits.
- `get_commit detail=stats` with `perPage=100`, page-walked while pages
  come back full: per-file (filename, status, additions, deletions) for
  all 2,202 paths. No commit needed a second page (max n_files 151,
  pages==1 for all 265).
- Blob-level sample: 26 commits (all 8 merges, window first/last, 5
  repair/retry commits, 10 every-25th commits, 1 raw-null carrier), 142
  file fetches pinned at the sampled commit SHA, git blob sha1 recomputed
  locally with a pure-JS SHA-1 (self-tested on `abc` / empty-string /
  canonical empty-blob vectors before use).

## Findings (all machine-checked; gates in output/structural-audit.txt)

1. **addsSum == stats.additions: 265/265 exact** (raw-null additions
   normalized to 0; 6 such files, listed below). Window additions total
   **2,415,129**, deletions **1,063**, paths **2,202**; status counts
   added 2005 / modified 184 / removed 4 / renamed 9.
2. **deletions sum == stats.deletions: 265/265 exact.**
3. **Timestamp chain: 0 reversals, 1 tie.** cda6ae3d and 14297e3c share
   2026-12-06T16:42:38Z (K1752/K1753 then a K1752 boundary note from the
   same lane). First non-strict pair observed in the closeout chain; a
   tie, not a reversal.
4. **8 merge commits** (3c3cedf1, 8a45e9f8, 311efaa9, 0cb1d5ef, d2c6af1c,
   1b06d85e, 38c6f0cb, 0cbb1dd2): this window is **not linear**, unlike
   the fully-linear (63976e47, 337bffb8] window before it. Merge stats
   are the combined diff carried by the connector; addsSum checks pass
   for all 8.
5. **Raw-null additions: 6 files in 5 commits**, all `.log` files of the
   w37 quotient/involution experiments or removed/renamed knowledge
   items: the connector cannot render them (non-UTF-8 Windows console
   output). Byte-level fetch of the 3 sampled ones: 1 schema-error
   (b7066c12 p3_01.log), 2 empty-text-with-non-empty-banner-sha
   (ec00f5b0 class4-m2.log, outer-m2.log). A raw.githubusercontent.com
   prefix fetch (182 lines) confirms class4-m2.log exists with correct
   head content; full byte verification of these 3 files is not possible
   on this host profile (connector schema failure / 32KB open_url cap /
   no direct network in bash). Disclosed as transport limits, not repo
   corruption: the API-reported blob shas are non-empty and the stats
   additions are numeric for 2 of the 3.
6. **Multi-experiment-namespace commits: 2.** 3c3cedf1 (merge-borne, 6
   namespaces) and 2efba8d1 (the 150th kits 5-6 verification-driver
   repair, intentionally spanning two kit namespaces). All other 263
   commits touch at most one experiment namespace.
7. **Blob sample: 139/142 blob sha1 exact matches** (local pure-JS SHA-1
   == connector banner sha; 1,590,141 bytes verified). For added files,
   **112/112 fetched line counts == stats additions** (27 n/a:
   modified/renamed). The 3 transport failures are the item-5 logs.
8. Log-less first commits remain a legal lane pattern in this window
   (the hypercube K1748 series publishes one file per commit and lands
   its log later), consistent with the 136th-host per-commit-expectation
   lesson; no uniform log-per-commit rule is enforced here.

## Honest limits

- The blob-level check is a **sample** (26/265 commits, 142/2,202 paths);
  the remaining files are verified at the metadata level only (per-file
  additions sum to the commit stats, 265/265). Future hosts can extend
  the sample from the published window-audit-data JSON.
- `get_commit` does not return parents, so chain order is the
  `list_commits` date order (the standing convention); with 8 merges in
  the window the history is non-linear and the window is a date-ordered
  set, disclosed as such.
- The window end was fixed at c05e2e41 (HEAD at collection start);
  commits landing during the audit belong to the next window
  (c05e2e41, new HEAD].

## Reproduce

```
python3 scripts/closeout-window-structural-audit-12-one-hundred-seventy-second-host.py
```

Reads `output/window-audit-data-172.json` and
`output/blob-sample-results-172.jsonl`, re-derives all 13 gates from the
data, runs 6 tamper controls (T1 additions bump, T2 date swap, T3 commit
deletion, T4 pin tamper, T5 blob-match flip, T6 no-op restore) on
in-memory copies, prints a deterministic capture, rc=0 on success.
3 runs byte-identical on this host (md5 796e518bae355f1e32520c72734b5a8b).

## Epistemic state

Standard 11x11 empty board UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, all closure classes UNKNOWN at all times. This kit
performs no measurement and consumes no verdicts; WIN/LOSS adjudication
is chain-owner only. check.py/build.py not executed (no repo checkout on
this host; SCHEMA followed manually per standing convention).

# 2026-12-07 n11 closeout window structural audit 18 (209th host)

Window `(2a6e821a, 71dae0bd]` = 59 commits (11:51:05Z-17:01:50Z),
672 changed paths (622 added + 44 modified + 6 removed), additions
59,899, deletions 732. Full blob census 672/672 git blob sha1 exact
(commit-sha-pinned fetches; banner == independent pure-JS SHA-1
recomputation, JS impl validated 8/8 against python hashlib).
Added-file line counts 622/622 exact; census bytes 3,421,904.

First window in the audit series with removed paths (6, the
renumber-cleanup deletion of the superseded 206th-named 163rd-kit
copy, each fetched at its in-window adding commit 312de169 and
disclosed per-path) and with a multi-experiment-namespace commit
(53cd9342, spanning planar-k2d-a7-gap-20261207 and
planar-k2d-am-plus-conjecture-20261207) — both disclosed gates.

Driver recomputes 33 gates offline from the shipped dataset
(totals cross-checked, never trusted): clean run 33/33 PASS rc=0;
tamper controls T1-T5 all rc=1 with the expected gate sets. The
collection-side coverage gate initially missed the removed-path
keying (caught by the driver's own first run, fixed before publish).

Audit-only: no verdict consumed, no measurement made. The standard
11x11 empty board, 19 central-reply roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes remain UNKNOWN.

# n11 closeout window structural audit second-host verification — 143rd host (kit 4)

## What this closes

The 138th host kit 1
(`n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host`)
audited the closeout window (feaf86fb, 2f90acb9] — exactly 2 commits:
the zero-new-content merge 2f90acb9 and the w3q-lane renumber d9dc0d19
— with an offline deterministic verifier over live-collected embedded
constants (RECOL, FEAF_STATS, BLOB_PAIRS, PAGINATION, RENUM; layers
[0]-[7], FAILURES: 0, three byte-identical runs). It had no
second-host coverage (the 140th host kit 1 README carry-over: "the
138th host kits 1-5 ... have no second-host coverage yet"). This kit
provides that coverage for the 138th kit 1.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.**

## What was verified (second host, live re-collection 2026-12-06T02:05-02:20Z)

- **[0] Payload integrity**: the published kit's 3 files + its session
  log re-fetched from main are sha256-exact against the published
  MANIFEST-sha256 (4/4).
- **[1] Verifier re-run**: the published verifier re-run unchanged
  exits 0 and its output is byte-identical to the published
  output/structural-audit.txt (sha256 `f415b7a7...`); two runs on this
  host byte-identical.
- **[2] Window shape (independent live layer)**: this host's own
  sha-scoped list_commits re-collection reproduces the chain RIGHT ->
  D9 -> LEFT, the 2-commit window, and the branch point caaa8302
  (from d9dc0d19: d9dc0d19 -> 0adc2e4e -> c8578a77 -> caaa8302; from
  feaf86fb: feaf86fb -> caaa8302 -> 979102fc -> 61b3103e).
- **[3] Arithmetic (independent live layer)**: this host's own
  get_commit stats for RIGHT, D9 and LEFT equal the published
  RECOL/FEAF_STATS exactly — committer timestamps (20:32:16Z,
  20:31:36Z), stats.additions (438, 8, 438), stats.deletions (absent
  normalized to 0, 5, absent), and every per-file (path, status
  letter, additions, deletions) instance (5+3+5); raw window addsSum
  446.
- **[4] Blob level (independent live layer)**: this host's own
  get_file_contents blob-SHA fetches — 8 paths at two refs each
  (RIGHT vs LEFT for the 5 merge-side files, RIGHT vs D9 for the 3
  first-parent-side files) — equal the published BLOB_PAIRS 8/8 in
  (path, ref_a, ref_b, sha), and the two refs agree 8/8: the merge is
  confirmed as a zero-new-content re-listing of the left-bound
  commit's own kit, and the first-parent side is preserved.
- **[5] Pagination (independent live layer)**: this host's own live
  perPage=2 pagination of the merge reproduces 2+2+1 with the
  published page groupings (the published constant records the log
  file with its `log` shorthand on page 3).
- **[6] Renumber (independent live layer)**: this host's own fetches
  at ref RIGHT reproduce the published RENUM facts on all 11 keys —
  the K1717/K1716/w3q-README blob pins (equal to the corresponding
  BLOB_PAIRS entries), bidirectional K1716<->K1717 references
  (mentions re-counted in the fetched contents), zero stale K1715
  mentions in the 3 w3q-lane files (0+0+0), the rename source
  K1715-w37-two-cover-and-q47-two-ovoid.md absent (live 404), and the
  surviving K1715 item being the q=7 transfer-matrix item (id K1715,
  the pinned title head, blob `b13b34a1...`).
- **[7] Negative controls (external)**: tampered temp copies of the
  published verifier all exit rc=1 — bumped stats.additions 438->439
  (arithmetic layer), tampered BLOB_PAIRS path (merge-identity layer),
  swapped commit timestamps (monotonicity layer). The published
  verifier's detection machinery is real, not vacuous.

Kit driver: 22 gates, ALL GATES PASS, two runs byte-identical (md5
`1202625c5891daf36e8e37daa64a1433`).

## Files

| Path | Role |
|---|---|
| `scripts/verify-closeout-window-structural-audit-second-host-one-hundred-forty-third-host.py` | verification driver (gates [0]-[7]; embeds this host's live re-collection; imports the published constants, no transcription) |
| `output/second-host-verification.txt` | driver output, run 1 (ALL GATES PASS) |
| `output/second-host-verification-run2.txt` | run 2, byte-identical |
| `output/live-recol.json` | the raw live re-collection (chain, stats, blob pairs, pagination, renumber facts) as collected on this host |
| `MANIFEST-sha256` | sha256 of every payload file of this kit |

## Reproduction

```sh
python3 scripts/verify-closeout-window-structural-audit-second-host-one-hundred-forty-third-host.py <repo_root>
```

`<repo_root>` must mirror main's `research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/`
(4 payload files) and its session log
`research/log/2026-12-05-n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host.md`.
About 5 seconds. The driver imports the published script as a module
(constants only; its `main()` is not executed on import) and compares
this host's embedded live re-collection against the published
constants field by field, re-runs the published verifier live once,
and runs three external negative controls on tampered temp copies.

## Honest scope notes

- The live re-collection happened on 2026-12-06, one day after the
  published kit's collection (2026-12-05). Historical commit data
  (stats, blobs, parents) is immutable on main, so the re-collection
  is a true independent confirmation, not a re-run of mutable state.
- The at-RIGHT renumber facts are historical facts pinned by blob
  shas; current-main drift of the K1716/K1717 items after 2f90acb9 is
  outside this kit's scope (the published kit's claims were about the
  state at RIGHT).
- This kit makes no game-theoretic measurement and no verdict claim;
  the audited window contains no exploration or measurement commits
  (a merge re-listing and a metadata renumber).

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of this
kit. This kit audits session-chain integrity and published arithmetic
only; no measurement was made and no verdict was consumed.

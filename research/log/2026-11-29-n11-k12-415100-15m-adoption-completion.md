# Completion: n11 k12 415100 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute chain completed on main:

- declaration commit `09c11c88` (HEAD pin `c5708906`, the k12
  LOSS-adoption premeasure; all pre-registered shas recorded there).
- kit commit `4dce7a04` (12 files,
  research/experiments/n11-k12-415100-15m-adoption-20261129/).
- fix commit `2d9356a2` (merged cache republished in full, see
  ERRATUM below).

## What was adopted

Exactly ONE row: k12 `1152921504606852129:0` (s5 index 415100,
legal 78, serving class 12264), LOSS(2) nodes 2,367,729 = 15.8% of
the 15M budget - the FOURTH worklist-head LOSS row of the k01-k12
chain (WIN-stop did NOT fire; WIN-specific mechanism).  The
canonical head of record advances dd36b1df (6,919 rows WIN 234 /
LOSS 6,685) -> ad76f552
merged-exact-s5-chain-plus-k12-415100-15m-20261129.cache (6,920
rows WIN 234 / LOSS 6,686), byte-identical to the published
premeasure SCEN scratch cache (commit `c5708906`), as pre-registered.

## Fresh post-declaration execution (all pre-registered shas matched,
ZERO deviation)

- Maker `make_adoption_k12_415100.py` (sha `ac937239`) run x2
  fresh post-declaration: MAKER-PASS both times, identical
  increment `32ad8aee` / merged `ad76f552` /
  adoption-manifest `3a9beab6` / merge-audit x3
  (`9d35ce97`/`7307f810`/`f159e1cf`), G1 live gate GATE-PASS
  `78,15000000,2,2367729` each run (raws byte-identical
  `e317c1e0` to the k12 reescalation kit 9b652393).
- Battery `battery_k12.py` (sha `bf7f9e00`) clean control re-PASS
  with kitout byte-identical.  Pre-declaration full battery
  (10 cases N1/N2/N3/T1/T2/T3/T4/T5/T6 + clean control) ALL
  fail-closed / PASS, disclosed (scripts/tamper-battery-stdout.log
  sha `d637a4a2`).
- Clean-control CANON scope note: the byte-identity comparison
  covers the maker-regenerated kitout (adoption-manifest.json +
  output/); the kit authoring files (DECLARATION.md, README.md,
  MANIFEST-sha256.txt, scripts/) are excluded from CANON by
  construction.  Two intermediate post-declaration clean-control
  runs printed "kitout byte-identical: False" purely because the
  authoring files had meanwhile been staged inside kitout
  (comparison-scope artifact, maker-output shas identical in all
  runs); the final clean control with authoring files excluded
  re-PASSed byte-identical.  Recorded as an experimental fact.

## Fetch-back verification: 12/12 byte-exact

- 11 files byte-exact at kit commit `4dce7a04` (DECLARATION.md
  `1f2b2ad8`, README.md `f6297e6e`, MANIFEST-sha256.txt,
  adoption-manifest.json `3a9beab6`, increment `32ad8aee`,
  merge-audit x3, maker `ac937239`, battery `bf7f9e00`,
  tamper log `d637a4a2`).
- merged cache byte-exact at fix commit `2d9356a2` (git blob
  `430e41ed`, 290,073 bytes, sha256
  `ad76f55218f8556f56f972fa568e983cd51dc35543295d6e9f467d51e1a27864`),
  verified via the git blob API AND the raw URL pinned at
  `2d9356a2`.

## ERRATUM: publishing-side 64KB file-read cap truncated the first
merged-cache push

The initial kit push (`4dce7a04`) published the merged cache
TRUNCATED at 63,966 of 290,073 bytes: the sandbox file-read helper
silently caps single-file reads at ~64KB, so the 290KB cache passed
to the GitHub API was short.  Detected immediately by the fetch-back
cmp loop (11/12 byte-exact, merged cache mismatch).  Fixed in
`2d9356a2` by chunked reads (6 x 55,000B) joined in-memory and
republished as a single file; blob verified full and byte-identical.
Lesson recorded: any future publication of a file >~60KB MUST use
chunked reads (or the artifacts route), and fetch-back must compare
the git blob (authoritative), not only raw/contents endpoints which
may serve stale CDN cache.  No pre-registered sha was affected; the
truncated intermediate never became a head of record.

## Census-side expectations (inherited from premeasure c5708906, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 30 -> 29 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415100 [12264, 12267,
12268, 34880] (only 12264 inside the current 796-row closure ladder;
co-owner drops 12267 96->95, 12268 103->102, 34880 99->98); worklist
64,235 -> 64,234 (new head s5 415101, key 1152921504611042337:0,
legal 87; second s5 415102, key 1152921504615236641:0, legal 92);
update8 resolved 305 -> 306 at index 121 (between 415099 and 423887)
inside baseline; joint greedy 43,172 -> 43,171; exactly 1 per-root
reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264 included): UNKNOWN.
Nodes and wall_s are bookkeeping.  This lane runs without access to
the user's computer (scheduled task); publication is via the GitHub
API only.  Next Part: k12 flip-census reaudit at head ad76f552
(template: k11 reaudit kit 2c261504).

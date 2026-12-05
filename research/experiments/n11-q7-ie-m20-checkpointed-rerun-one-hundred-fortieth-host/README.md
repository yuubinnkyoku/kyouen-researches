# n11 q7 IE m=20 checkpointed rerun — 140th host (kit 1)

Long-term lane, 140th host execution, first kit. Audit-only; no
game-theoretic measurement; standard 11x11 empty board UNKNOWN at all
times; no verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

The carried-over item "the m=20 fixed-IE rerun needs a host with a
longer command cap (or a split/checkpointed runner)" (139th host kit 2
log, open after two 300 s cap resets on that host): the last open cell
of the two-algorithm determination of the q=7 4xm all-full wall count
N(m,24) is closed on this host.

The published repaired script
(`orders_allfull_repaired_published.js`, git blob
`56ae6e9dd47dc964e756dfe58f62960312b0b369`, published by the 139th host
kit 2) is not executable as committed at m=20 within a single 300 s
command on this host class either (the whole computation is ~450 s of
1-core Node here). Instead of a longer cap, this kit builds the
suggested split/checkpointed runner:

- `make_ckpt.py` regenerates `orders_allfull_ckpt.js` from the published
  repaired script with its trailing `main();` call stripped plus
  `ckpt_append.js`. The search core (generateCircles / buildSplit /
  subsets6 / rowOverlaps / the per-(a,b) inner block and the final IE
  loop) is byte-derived from the published file by construction; the
  verifier re-derives and sha256-compares the runner.
- The runner's `side` mode processes the outer row index `a` in
  wall-clock-budgeted chunks, writing one JSON partial per chunk
  (entries are additive BigInt counts keyed by the fixed Number key
  `Smask * 2^NC + packed`) and a resumable state file. The `ie` mode
  merges the partials of both sides and runs the published IE loop
  verbatim. Chunk boundaries cannot affect the result: every sum is
  exact BigInt/Number-key arithmetic.
- All state was written under the persistent knowledge mount, so a cap
  reset between chunks loses nothing (the lane lesson from the 136th
  host kit 9).

## Results (all gates PASS, verifier 2x byte-identical)

- **m=20 fixed IE reproduced on a second host**:
  N(20,24) = 2,222,301,771,651,513,197, S histogram
  [0, 34877912573088000, 161597806080000, 178082887970, 127665157,
  15990, 0, ...], subsets_used = 3606, dropped_orders = 0 —
  byte-identical to the published record `orders_m20_published.jsonl`
  (blob `93786315...`, publishing lane commit 979102fc), ms excluded.
- **Cross-algorithm agreement**: the reproduced IE value equals the
  K1715 transfer-matrix value for m=20 (third independent algorithm;
  K1715 itself second-hosted as the 137th host kit 3). With this kit the
  two-algorithm determination of N(m,24) for m=7..20 is second-host
  verified end to end (139th host: m=7..19; this host: m=17/19
  calibration + m=20).
- **Determinism / chunk-boundary independence**: two full m=20 runs
  with different chunk boundaries (1 chunk per side vs 2 chunks per
  side) produce byte-identical IE output. m=17 full checkpointed cycle
  (3 chunks per side) and unchanged direct run both byte-match the
  published m=17 record. m=19 checkpointed run (sides ~113 s each)
  byte-matches the published m=19 record.
- **Published Bonferroni stack**: the assembled 14-line input
  (published m=7..16,18 lines + this kit's m=17/19/20 lines) passes the
  published `bonferroni_check.py` (blob `98af1b0a...`) unchanged:
  TOTAL 118 PASS, OVERALL PASS — including the m=20 closed form
  S_1 == (m-3)*V1cf(m) with V1cf(20) = 2,051,641,916,064,000, the
  first/second/third-order bracketing, and the proved S_2 upper bound.
- **Negative controls T1-T5** all fire: tampered partial count, missing
  partial, incomplete state, tampered pin comparator, tampered append.

## Hazards and honesty

- The m=20 side enumerations are ~223 s (side A) and ~220 s (side B)
  on this host; each fit a single 230 s budget call, and the second run
  used 150 s budgets (2 chunks per side). The verifier does NOT re-run
  the m=19/m=20 side enumerations live; it re-runs the m=17 direct run
  and the full m=17 checkpointed cycle live, validates the shipped
  partials' tiling, and re-executes the ie merge (the complete IE
  arithmetic) from the shipped partials. Anyone can re-run the sides
  from the shipped runner (~8 min) or re-merge from the shipped
  partials (~5 s).
- The 139th host's finding F1 stands: the publishing lane's committed
  "fixed" orders_allfull.js remains non-executable (POW scoping); the
  in-place repair of that experiment directory stays with the
  publishing lane or the owner per AGENTS.md. This kit's repaired-copy
  pin is the 139th kit's published repaired script, blob-verified.
- Wall times are host-dependent bookkeeping only; all cross-host
  claims are byte/exact-value claims.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of this
kit. This kit audits reproducibility of a q=7 wall-counting IE
experiment only; no game-theoretic measurement was made and no verdict
was consumed.

## Artifacts

- `scripts/` — published repaired script (blob-pinned), ckpt append,
  generator, generated runner, published bonferroni_check.py
  (blob-pinned), kit verifier.
- `output/` — m=17 direct + m=17/19/20 checkpointed IE outputs (m=20 in
  two independent runs), checkpoint side log, assembled Bonferroni
  input, Bonferroni capture, published records reference, verifier
  output.
- `output/partials/` — the raw side-table partials for m=19 and both
  m=20 runs (with state files), so the IE merge is independently
  re-runnable without the side enumeration.

## Next resume

- The 138th host kits 1-5 and the 139th host kits 1-2 have no
  second-host coverage yet; the closeout window is
  (2f90acb9, next HEAD].
- Re-fetch latest main before any push; hourly parallel-run caution.

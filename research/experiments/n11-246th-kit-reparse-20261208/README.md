# n11 246th kit second-host re-parse (r5919/r5931 third-60M replication battery): ALL PASS, 2 cosmetic errata

Read-only independent re-parse of the 246th host kit
(`research/experiments/n11-third60m-battery-r5919-r5931-replication-two-hundred-forty-sixth-host`,
main commits `a38ba62e`/`04da0c6f`/`cd901882`, published
2026-12-09 00:24:59Z-00:25:33Z by the long-term-lane session that
completed the battery; this session is a DIFFERENT host and is NOT
the publisher and NOT the 14170 lane owner). No exploration was
re-run; every verdict was re-derived from primary transcripts by a
from-scratch parser with no code shared with the kit's assembler or
the kit's own verifier (never executed here; its published
verify-output.txt is cross-checked as data).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14170) are UNKNOWN at all times. No verdict is consumed by this
re-parse; r5919 and r5931 remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: REPARSE_BAD=0 (120 ok checks, 2 runs byte-identical)

- **Pins**: all 14 kit MANIFEST pins verified. The 5 kit-only
  editorial files (README.md, scripts/third60m_r5919_r5931.sh,
  scripts/third_impl.js, scripts/verify-third60m-246th.py,
  scripts/verify-output.txt) were fetched from main via the GitHub
  API and sha256-verified directly (5/5; the engine re-verified as
  the fleet pin `08ea958ff59c3234...`, byte-exact local copy from the
  237th kit re-parse workspace). The 9 evidence files (battery.log +
  8 raws/errs) were verified through the knowledge-mount battery dir
  `_r5919-r5931-third60m-battery/` (second transport path): each
  mount copy's sha256 equals its kit MANIFEST pin (9/9), and each
  published kit file was separately fetched from main and its sha256
  compared against the mount copy (9/9 equal) - so the published kit
  files equal their pins and equal the mount primaries.
- **Verdicts re-derived independently**:
  - r5919 third = **WIN(1) @30,483,305** (second 15,459,509,
    ttOverwrites 26,289,001, clean) @60M, A/B pair node-identical
    (fields 1-8,10-; wall 545.94 vs 481.85 excluded).
  - r5931 third = **WIN(1) @31,921,560** (second 16,071,825,
    ttOverwrites 27,727,256, clean) @60M, A/B pair node-identical
    (wall 542.62 vs 573.91 excluded).
  - quads=95670 and memoPower=22 re-derived on all four sides.
- **Cross-kit node-identity**: every side of this battery is
  node-identical (fields 1-8,10-) to the corresponding published
  237th (r5919) / 239th (r5931) host-kit raw (mount copies of the
  external batteries, 4/4 sides; walls differ, load). This is the
  third and fourth independent 60M confirmation of both rows, as
  the kit README claims.
- **Lane side re-derived from the 14170 lane raws** (mount,
  `_n11-178th-class14170-lane/output/`): r5919 gate 30M WIN(1)
  @24,981,947 4/4 pp replays node-exact (`r5919.done` = `1 24981947
  30000000`); r5931 gate 30M WIN(1) @26,656,768 4/4 node-exact
  (`r5931.done` = `1 26656768 30000000`); third A-side runlimit:cap
  at both caps for both rows (r5919: 15,000,001/7,687,768 @15M and
  30,000,001/15,222,405 @30M; r5931: 7,556,348 @15M and
  15,069,742 @30M); both third.done markers `0 30000001 30000000
  indef`. All pp replay keys/legal match the pinned worklist rows.
- **Two-impl agreement**: third WIN(1) == gate WIN(1) on both rows
  (third ~1.22x gate nodes, consistent with the escalation family
  pattern).
- **Worklist cross-check**: pinned fleet probe-worklist (sha
  `202992f5434aeeaa...`) rows 5919/5931: keys
  1152921504606847009:68719476738 (legal 97) and
  1152921504606851104:68719476738 (legal 104), class 14170, ids
  417869/442274.
- **Battery log**: two generations exactly as disclosed - gen-1
  BATTERY_START 2026-12-08 23:17:49Z pid 1057 (engine pin echoed,
  prereg=acc00d42), r5919 A/B and r5931 A done 23:26:59/23:35:02/
  23:44:07Z with verdict strings equal to the raws (120-char
  truncation re-derived); gen-2 BATTERY_RESUME 2026-12-09 00:09:44Z
  pid 936 (claim 04f5c9e1 lineage acc00d42), 3 SKIP lines, r5931 B
  done 00:19:22Z, summary block equal to the raws, single
  BATTERY_END 00:19:24Z. Exactly one START / one RESUME / one END /
  4 done / 3 SKIP.
- **Prereg consistency**: prereg `acc00d42` (23:17:34Z, before
  battery START 23:17:49Z) numeric claims all machine-agree with the
  lane raws (gate values, both third runlimits per cap, keys/legal,
  third.done marker).
- **Duplication disclosure machine-verified**: the kit's honest
  stale-premise claim is correct - the 237th kit commit `59b7128c`
  (GitHub API author=committer **18:54:19Z**) and the 239th kit
  commit `69f265d7` (**19:46:34Z**) both precede the prereg
  `acc00d42` (**23:17:34Z**), so both rows were already resolved on
  main hours before the prereg was written; the battery is a
  replication only, exactly as disclosed.
- **Kit's own verify-output.txt** agrees with every value
  re-derived here (checked as data; VERIFY_BAD=0, 34 gates).

## Errata found (2, both cosmetic, non-verdict-affecting)

1. **Kit verify script GATE pin typo (display-only)**:
   `scripts/verify-third60m-246th.py` pins
   `GATE = {5919: (1, 24981947), 5931: (1, 266656768)}` - the r5931
   gate node count has a spurious extra digit (266,656,768 vs the
   machine-derived lane value **26,656,768**, from `r5931.done` and
   the 4/4 node-exact 30M pp replays). The script's comparison logic
   uses only the verdict field (`gv`); `gn` appears solely in the
   ok/fail display string, so `VERIFY_BAD=0` and every gate outcome
   are unaffected. The typo is echoed in the published
   `verify-output.txt` V3 r5931 line ("@ 266656768"). The kit README
   and the prereg both carry the correct value.
2. **Kit README 237th commit time (7s off)**: the README cites the
   237th kit commit as `59b7128c, 18:54:26Z`; the GitHub API
   author=committer date is **18:54:19Z**. The duplication timeline
   is unaffected (still ~4.4h before the prereg).

No other discrepancy: every claim in the kit README was checked
against the primaries.

## Files

- `reparse_246th.py` - from-scratch verifier (py_compile clean, exit
  0, 2 runs byte-identical). Local input paths documented inside:
  kit editorial copies under the local re-parse workspace `kit/`
  (fetched from main), battery primaries at
  `_r5919-r5931-third60m-battery/`, published 237th/239th external
  battery raws at `_n11-r5919-third60m-battery-20261208/output/` and
  `_n11-r5931-third60m-battery-20261208/output/`, lane raws at
  `_n11-178th-class14170-lane/output/`, pinned worklist at the 2345Z
  census staging input.
- `output/reparse-output.txt` - full output, REPARSE_OK=120
  REPARSE_BAD=0.
- `MANIFEST-pins-verified` - 14-pin verification record.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed. User's computer unreachable (scheduled task run).

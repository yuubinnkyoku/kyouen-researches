# n11 99th-publications independent verification + two-host convergence (101st host, 2026-12-04)

Audit-only host (direct network 403, no compiler toolchain, node +
python3 only, GitHub via the connector API). No new measurements;
every claim below is machine-verified from published bytes only.
Standard 11x11 empty board: **UNKNOWN**. Nothing here adopts a
verdict, flips a class status, or claims a board outcome. All rows
are adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping.

## Provenance and renumbering

This session began the same hourly task in parallel with another
execution. Both hosts independently ran the 97th r528-end kit
replay and the 520-528 audits; the parallel session published
first as the 99th host (`8ec89fea`, `7e0a7aca`, 2026-12-04
03:16Z); while this host was renumbering to 100th and preparing
its push, a second parallel session published as the 100th host
(`6d76fffc`, 2026-12-04 03:27Z: class-16513 battery kit rows
651-703 + row 651 smoke WIN(1) gate 4/4, adoption-pending).
Following the 94th-host precedent twice, this host renumbers to
**101st** and does not duplicate either session's outputs. This
kit publishes only genuinely new verification work on top of
their publications, plus the convergence record.

## What this kit is

1. **Two-host convergence on the r528-end replay and the 520-528
   audits.** Both audit-only hosts independently fetched the
   published bytes via the connector API and ran
   `replay-r528-end-ninetyseventh.py` unchanged: identical
   results (all pins byte-exact k20 head -> r519-end `a68681dc`
   (7,735) -> r528-end `cc44c7c6` (7,744), frontier 529, census
   12643:16 / 13758:53 / 14103:53 / 16513:53). My independent
   cross-publication audit (third pairs vs recovered premeasure
   pairs, 9/9 rows all decision fields; gate 4/4 fresh parse;
   input-manifest sha256; gate-raw key fields) agrees with their
   `verify-r528-raws` / `verify-r528-vs-premeasure` on every
   point. Recorded here as convergence, not re-published.

2. **Unchanged run of the 99th host's three scripts on this
   host** (first cross-host replay of their audit kit): all three
   PASS (`verify-r528-raws`, `verify-r528-vs-premeasure`,
   `build-coverage`), and the build script regenerates their
   coverage map, summary json, and all 17 next-battery input
   files **byte-identical** (map + summary + 17/17 inputs).

3. **Independent verification of the 99th publications**
   (`reaudit/scripts/verify-k99-publications-onehundredfirst.py`,
   the new script published here):
   - rebuilds the r528-end chain from the same published inputs
     (own implementation, pin read from the kit scen json, no
     hand transcription) and re-asserts the r528-end pin;
   - **next-battery inputs 529-544**: manifest sha256 16/16,
     format identical to the 97th kit input CSVs, keys/legal match
     the r528end facts CSV, and **all 16 keys are ABSENT from the
     r528-end chain** (fresh-row precondition; the 97th replay
     asserted absence only for rows 520-528, so this closes the
     precondition for the next segment);
   - **frontier-inputs-529-703.csv**: 175 rows, one `target,...`
     line per remaining worklist row, 1:1 with the facts CSV, all
     keys absent from the chain; the single duplicate key is
     exactly the known cross-class duplicate 580 == 628 (one
     measurement closes both rows) - 174 distinct keys;
   - **coverage map 520-703 at r528end**: rows 520-528
     gate_confirmed_loss_in_chain with verdicts equal to the
     rebuilt chain rows; per-status counts equal the published
     summary (9 gate_confirmed_loss_in_chain / 3
     gate_confirmed_win_unpinned (574/582/585) / 101
     premeasure_pair / 1 premeasure_single_pass (529) / 70 none);
   - **value-level verification of the carried premeasure
     verdicts** (new, not in the 99th scripts): 13758 rows
     545-597 vs the 96th premeasure results CSV **53/53 rows**
     key/legal/verdict match; 14103 rows 598-649 vs the recovered
     96th premeasure CSV **51/51 rows** match (648 absent from
     the CSV and correctly "none"); row 529 single-pass LOSS
     (verdict 2, nodes 10,897,398, ttOv 6,703,094) confirmed from
     the recovered 12643 premeasure CSV.

4. **Full verification of the 100th host's class-16513 battery
   kit inputs** (`6d76fffc`, rows 651-703; all 53 input files
   fetched from main and checked by
   `reaudit/scripts/verify-k100-16513-battery-inputs.py`):
   manifest sha256 53/53, format `target,0,5,...` identical to
   the 97th kit input CSVs, lo/hi/legal match the r528end facts
   CSV on every row, serving class 16513 on every row, and every
   row fresh (absent from the r528-end chain). The kit's
   measurement inputs are now fully second-host-verified
   ready-to-run; measurement results remain unpublished.

## Reproduction

```sh
python3 reaudit/scripts/verify-k99-publications-onehundredfirst.py \
  <repo_root> <k99-kit> <k97-r528-kit> <k97-r519-kit> <k98-kit> <k96-13758-kit>
```

Full audit log (their scripts unchanged + rebuild byte-identity +
replay + this verification + the 16513 input verification):
`output/audit-logs.txt` (sections A-D). FAILURES: 0 in every
section.

## Next candidates (unchanged from the 99th host, now
second-host-verified as ready-to-run)

1. rows 529-544 (class 12643; 529 re-pair, 530-544 fresh) using
   `next-battery-inputs-529-544/` - closes the 12643 segment;
2. 13758 gate batteries (50 premeasure-LOSS rows; 574/582/585
   gate-confirmed WIN unpinned; 597 promotion candidate);
3. 14103 WIN candidates (608@30M largest third); 648/650 no
   premeasure;
4. 16513 (651-703): the 100th host published the battery kit
   (inputs fully verified above, 53/53); measurement results
   are not yet published.

11x11 UNKNOWN. check.py/build.py not run (no knowledge items
changed; n11-lane convention).

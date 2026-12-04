# n11 101st host (audit-only): 99th publications independently verified (next-battery inputs 529-544 chain-absence closed, frontier inputs 175 rows, coverage map value-level premeasure check 13758 53/53 + 14103 51/51) + two-host convergence on the r528-end replay

Date: 2026-12-04. Host: 101st long-term-lane execution, audit-only
(direct network 403, no compiler toolchain, node + python3 only,
GitHub via the connector API). No new measurements; everything
below is machine-verified from published bytes only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## 0. Parallel-run event and renumbering

This session and a parallel hourly execution of the same task both
started from main `75b15db0` (w136 envelope repair) with the n11
lane at the 97th host's third log `870f1702` (r528-end, frontier
529). Both independently performed the r528-end kit cross-host
replay and the 520-528 cross-publication audits. The parallel
session published first as the **99th host** (`8ec89fea` +
`7e0a7aca`, 2026-12-04 03:16Z: cross-host replay PASS, raw-level +
corroboration audits, coverage map 520-703 at r528end,
next-battery inputs 529-544, frontier inputs 529-703). Discovered
at push-preparation time by re-fetching latest main (per the
standing rule); this host renumbered to 100th. A second
re-fetch immediately before push found a **100th host**
publication (`6d76fffc`, 2026-12-04 03:27Z: class-16513 battery
kit rows 651-703 + row 651 smoke WIN(1) gate 4/4,
adoption-pending), so the number was ceded again. Following the
94th-host precedent twice, this host renumbers to **101st**,
publishes no duplicate outputs, and records the first overlap as
convergence (section 1) and the 100th kit as spot-checked
(section 3.6).

## 1. Two-host convergence (recorded, not re-published)

Both audit-only hosts, independently and from published bytes
only:

- ran `replay-r528-end-ninetyseventh.py` unchanged: k20 head
  `a6dfdd15` -> k314-end `81bd431e` -> r434-end `1ba11d8e` ->
  r438-end `ebc95cf6` -> r445-end `ae5ad88e` -> r452-end
  `fb84de4d` -> r464-end `62788b97` -> r491-end -> r519-end
  `a68681dc` (7,735 rows) -> r520-end..r528-end `cc44c7c6`
  (7,744 rows), **all pins byte-exact**, facts CSV consistent,
  frontier 529 (`1188967893811856384:4` legal 88), census
  12643:16 / 13758:53 / 14103:53 / 16513:53;
- verified rows 520-528: gate 4/4 node-exact @15M (max 9,046,833),
  third pairs node-identical to the recovered premeasure pairs on
  all fields (9/9), input manifest sha256, gate-raw key fields.

The 520-528 rows are now two-host two-implementation confirmed
LOSS(2), in-chain and pinned (adoption still owner-pending).

## 2. 99th kit scripts, unchanged, on this host

All three PASS: `verify-r528-raws-ninetyninth.py` (raw-level,
FAILURES: 0), `verify-r528-vs-premeasure-ninetyninth.py`
(corroboration, FAILURES: 0), `build-coverage-r528end-`
`ninetyninth.py` (FAILURES: 0). The build script regenerates their
coverage map, summary json, and all 17 next-battery input files
**byte-identical** to the published bytes (map + summary + 17/17).

## 3. Independent verification of the 99th publications (primary new result)

New script `verify-k99-publications-onehundredfirst.py` (published in
the kit), from published bytes only, FAILURES: 0:

1. **Chain rebuild with own implementation**: k20 head + 55th/90th
   increments + 91st/94th/95th/97th extension rows + the two 94th
   log row sets + the 97th r528 extension rows -> **r528-end pin
   `cc44c7c6...` MATCH (7,744 rows)**; the pin is read from the kit
   scen json (no hand transcription). First run of this script
   omitted the 94th log rows and produced 7,732 rows / a different
   sha - caught by the pin assertion, fixed, and retained as a
   lesson (the pin ladder discipline catches incomplete rebuilds).
2. **Next-battery inputs 529-544 (16 files)**: manifest sha256
   16/16; format identical to the 97th kit input CSVs
   (`target,0,5,lo,hi,legal,...`); keys/legal match the r528end
   facts CSV; **all 16 keys ABSENT from the r528-end chain**. This
   closes the fresh-row precondition for the next measurement
   segment: the 97th replay asserted key-absence only for rows
   520-528, and no published check had asserted it for 529-544.
3. **frontier-inputs-529-703.csv**: 175 rows, 1:1 with the facts
   CSV rows 529-703, all keys absent from the chain; exactly one
   duplicate key, and it is the known cross-class duplicate
   **580 == 628** (174 distinct keys; one measurement closes both
   rows).
4. **Coverage map 520-703 at r528end**: rows 520-528
   gate_confirmed_loss_in_chain with verdicts equal to the rebuilt
   chain rows; per-status counts equal the published summary
   (9/3/101/1/70).
5. **Value-level verification of carried premeasure verdicts**
   (not covered by the 99th scripts, which checked static fields
   against the 98th map): 13758 rows 545-597 vs the 96th premeasure
   results CSV **53/53 rows** key/legal/verdict match (574/582/585
   gate-confirmed WIN also match their premeasure WIN; 597
   premeasure LOSS @30M escalation); 14103 rows 598-649 vs the
   recovered 96th premeasure CSV **51/51 rows** match (648 absent
   from the CSV, correctly "none"); row 529 single-pass LOSS
   (verdict 2, nodes 10,897,398, ttOv 6,703,094) confirmed from
   the recovered 12643 premeasure CSV.

3.6. **Full verification of the 100th host's class-16513
battery kit inputs** (`6d76fffc`, rows 651-703, published while
this host was assembling its push). Initially spot-checked
(r651/r677/r703 key/legal match + manifest count), then
upgraded in the same session to a full check: all 53 input
files fetched from main and verified by the kit script
`verify-k100-16513-battery-inputs.py` - manifest sha256 53/53,
format `target,0,5,...` identical to the 97th kit input CSVs,
lo/hi/legal match the r528end facts CSV on every row, serving
class 16513 on every row, every row fresh (absent from the
r528-end chain). FAILURES: 0. The 16513 measurement inputs are
now fully second-host-verified ready-to-run; the kit's
measurement results (including its row-651 smoke WIN(1) gate
4/4) remain unpublished and adoption-pending.

Full log: kit `output/audit-logs.txt` (sections A: 99th scripts
unchanged + rebuild byte-identity; B: 97th replay unchanged;
C: this verification; D: the 16513 input full verification; all
sections re-run under the final 101st numbering after the
renumbering, FAILURES: 0 throughout).

## 4. Next candidates (second-host-verified ready-to-run)

1. rows 529-544 (class 12643): use the 99th kit's
   `next-battery-inputs-529-544/` (529 re-pair + 530-544 fresh);
   completing them closes the class-12643 segment (16 rows).
2. 13758: gate batteries for the 50 premeasure-LOSS rows;
   574/582/585 gate-confirmed WIN (pins deferred); 597 promotion
   candidate.
3. 14103: 11 WIN candidates first (608@30M largest third);
   648/650 no premeasure.
4. 16513 (651-703): the 100th host published the battery kit
   (inputs fully verified in 3.6, 53/53); measurement results
   are not yet published.

## 5. Lessons

- Re-fetch latest main immediately before push even mid-session:
  the parallel publication landed while this host was assembling
  its own (duplicate) publication. The standing rule saved a
  duplicate publish; renumber + convergence record is the correct
  landing (94th-host precedent).
- An independent chain rebuild that omits even one row source
  (here: the 94th-host log rows 453-464) still runs to completion
  and only the pin assertion catches it - never trust a rebuild
  without asserting the terminal pin.
- Frontier-input distinct-key counts must account for the known
  cross-class duplicate (580 == 628): 175 rows, 174 distinct keys.
  A naive uniqueness check would have mis-flagged a correct file.
- run_typescript 60 s time budget interrupts fetch loops
  mid-write; batch small and re-count files on disk after each
  run (one fetch completed without its write, caught by `ls`).
- When re-running a published audit kit from a mirror, reconstruct
  the invocation from each script's own path expectations, not
  from the kit naming: verify-r528-raws takes the 97th r528 kit
  (its input/ manifest), verify-r528-vs-premeasure takes the r519
  kit's output/ dir for the premeasure raws, and build-coverage
  takes the 98th r519end map as its baseline - passing the 99th
  kit's own r528end outputs as the baseline produces 9 spurious
  FAILs (status already transitioned). A traceback or FAIL count
  in a regeneration is an argument error until proven otherwise.
- Renumbering must propagate into captured audit logs: headers
  written under the provisional number were regenerated by
  re-running every section under the final 101st numbering
  (FAILURES: 0), rather than edited in place - logs are run
  outputs, not prose.

## 6. Disclosure

- check.py/build.py not run (sandbox has no repo-wide uv
  environment; no knowledge items changed - n11-lane convention).
- This host made no measurements and changed no chain state.

**11x11 empty board UNKNOWN. All rows adoption-pending. WIN rows
(574/582/585 gate-confirmed; 11 premeasure WIN candidates in
14103: 598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649)
remain owner-pending.**

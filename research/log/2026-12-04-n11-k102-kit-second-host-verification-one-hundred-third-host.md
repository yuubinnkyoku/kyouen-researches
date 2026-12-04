# n11 103rd host (audit-only): 102nd-host next-battery input kits independently verified - all four segments now second-host-verified

Date: 2026-12-04. Host: 103rd long-term-lane execution, audit-only
(no compiler toolchain, direct network 403, python3 only, GitHub via
connector API). Session started from main `ab69ff47`; fast-lane
commits (w137 relocation `34c58652` + deletions, w139 registration
`d90b84cb`) landed during the session, no n11-lane commits
interleaved, no renumbering needed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.**

## What was verified and how

The 102nd host's publication (class 13758 gate battery, 50
premeasure-LOSS rows; class 14103 battery 598-650, 53 rows) was
single-host verified. This host closes the gap with
`research/experiments/n11-k102-kit-second-host-verification-one-hundred-third-host/`
(two layers, FAILURES: 0 in every section):

1. **Unchanged cross-host replay** of the 102nd's
   `build-and-verify-k102-next-battery-inputs.py` (first replay
   outside the publishing host): r528-end chain rebuild 7,744 rows
   pin `cc44c7c6...` MATCH, both kits fully verified.
2. **Independent implementation**
   (`verify-k102-kits-one-hundred-third-host.py`):
   - independent chain rebuild with a **full pin ladder**: k20 head
     (`a6dfdd15...`) -> r519-end 7,735 rows (`a68681dc...` MATCH) ->
     per-row pins r520-end..r528-end all MATCH -> r528-end
     `cc44c7c6...` (stronger than the 102nd's single end-pin; third
     host to reproduce the chain byte-exactly);
   - 103 inputs re-verified from evidence (format, manifest sha256 +
     s5 index, facts CSV, chain absence, premeasure
     key/legal/verdict, coverage-map values, byte-identity with the
     99th frontier-inputs lines, notes regeneration 50+53 lines,
     cross-class duplicate 580==628 byte-identical);
   - negative control (in-chain row 520 detected; facts in_chain flag
     vs rebuilt-chain membership agrees on rows 492..528) and coverage
     summary recount (per-status 9/3/101/1/70, tally LOSS 91 / WIN
     14);
   - **value-level raws-vs-CSV, a layer the 102nd script does not
     check**: 13758 passA/passB vs results CSV 53/53 (node-identical
     pairs, cap/runlimit consistency, ttOverwrites agree); 14103 A/B
     raws vs recovered CSV 51/51 (escalation structure: capped A@15M
     + clean A@30M exactly on the flagged rows); the 30M advisory
     numbers in the 102nd README/log prose all match the evidence
     (572 near-cap 14,975,367 @15M; 597 30M LOSS; escalated set
     exactly {606, 608, 611, 616, 617, 618, 644}; 608 largest third
     28,316,904 nodes WIN).

Fetch-back integrity: all 128 fetched files git-blob-sha1-identical
to main's listings; all 111 kit files end with their final LF (the
102nd's transport repair confirmed at blob level by an outside host).

**With this, all four next-battery segments (12643 529-544, 13758
545-597, 14103 598-650, 16513 651-703) have published,
second-host-verified, ready-to-run inputs.** The next measurement
host can run any segment without further preparation; suggested order
unchanged (529-544 first to close 12643, then 14103 WIN candidates,
13758 gate battery, 14103 LOSS + fresh, 16513).

## Lessons

- `get_file_contents` returns the file body at
  `result.content[1].resource.text` (content[0] is only a success
  message with the git blob SHA; `result.resource` does not exist) -
  misreading this produced silent empty fetches; the blob SHA in
  content[0] doubles as a free fetch-back check.
- A check helper that appends to FAIL without printing must still be
  counted: the verify script's first draft silently skipped the 9
  per-row pin comparisons (pin-key `r520` vs `r520-end` mismatch) and
  reported FAILURES: 9 with no printed FAIL line. Fixed before
  publication; the published script asserts all 9 per-row pins.
- run_typescript's 60 s budget allows ~15 connector fetches per call;
  fetching the 112-file kit took 8 batches, with files persisting on
  disk between calls.

## Disclosure

- check.py/build.py not run (sandbox has no repo-wide uv environment;
  no knowledge items changed - n11-lane convention).
- This host made no measurements and changed no chain state.

**11x11 empty board UNKNOWN. All rows adoption-pending. WIN rows
(574/582/585 gate-confirmed; the 11 premeasure WIN candidates in
14103) remain owner-pending.**

## Addendum (same session): cross-host --build regeneration + battery cost preview

- **Section F**: the 102nd script's `--build` path was re-run on this
  host into a scratch kit directory; the regenerated input tree (103
  inputs + 2 manifests + 2 notes) is byte-identical to the published
  kit (`diff -r` clean). The 102nd kit is now second-host-verified in
  both verify and build modes.
- **Section G / `output/battery-cost-preview.txt`**
  (`reaudit/scripts/battery-cost-preview.py`, arithmetic from
  published premeasure evidence only): observed third-impl
  clean-pass throughput 146,204 nodes/s (1,156,866,361 nodes /
  7,912.7 s over both premeasure raw files); 13758 gate battery
  third-side total 289,939,989 nodes (~0.55 h at rate, largest row 597
  15,109,428); 14103 WIN candidates 136,446,993 nodes (~0.26 h,
  largest row 608 28,316,904) and LOSS rows 282,001,931 (~0.54 h).
  Gate-side 4-pass fresh-cold counts are not in the premeasure
  evidence (budget from the 97th gate raws, 2.0M-9.0M @15M per row);
  fresh segments (12643 530-544, 14103 648/650, 16513 651-703) have
  no premeasure and no estimate. The two premeasured batteries are
  cheap on the third side; the next measurement host's binding cost
  is the gate side plus the fresh segments.

**11x11 empty board UNKNOWN. All rows adoption-pending.**

## Addendum 2 (same session): frontier-identity of the 99th and 100th kit inputs (section H)

The 102nd script verified byte-identity of its own inputs (rows
545..650) with the 99th frontier-inputs lines, but rows 529..544
(99th kit) and 651..703 (100th kit) had not been checked at that
level by any host. `verify-frontier-identity-99-100-kits.py` closes
this: 71/71 fetched files git-blob-sha1-identical to main's directory
listings; 99th kit rows 529..544 16/16 and 100th kit rows 651..703
53/53 byte-identical to the corresponding frontier-inputs lines,
manifest sha256 (+ s5 index for the 100th format) agree, facts-CSV
key/legal/serving-class agree, and every row is absent from the
pinned r528-end chain. **All 175 frontier rows 529..703 now have kit
inputs verified byte-identical to the single frontier-inputs source
across all four next-battery kits.** FAILURES: 0.

**11x11 empty board UNKNOWN. All rows adoption-pending.**

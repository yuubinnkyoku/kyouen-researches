# n11 102nd host (audit-only): ready-to-run next-battery input kits for class 13758 (50 premeasure-LOSS gate battery rows) and class 14103 (full segment 598-650: 11 WIN candidates + 40 LOSS + 2 fresh) - all four next-battery segments now have published verified inputs

Date: 2026-12-04. Host: 102nd long-term-lane execution, audit-only
(no compiler toolchain, direct network 403, python3 only, GitHub via
the connector API). No new measurements; everything below is
machine-verified from published bytes only. Session started from
main `3690d768` (w138 pre-registration) with the n11 lane at the
101st host's addendum `2aadd0ee`.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was missing and what this host did

The 101st host's next-candidate list had four segments; two already
had published, second-host-verified ready-to-run inputs (12643 rows
529-544 via the 99th kit; 16513 rows 651-703 via the 100th kit,
inputs fully verified 53/53 by the 101st). The 13758 gate battery
and the whole 14103 segment had **no published input kit**. This
host closes that gap with
`research/experiments/n11-next-battery-input-kits-one-hundred-second-host/`:

- `input/13758-loss-gate-battery/`: 50 input files + manifest +
  premeasure notes. Rows 545..597 minus the three already
  gate-confirmed WIN rows 574/582/585. The third-impl side is
  published and audited (96th premeasure, 98th raw-vs-CSV, 101st
  value check 53/53); the missing side for two-implementation
  agreement is the gate 4-pass.
- `input/14103-battery-598-650/`: 53 input files + manifest +
  premeasure notes. 11 premeasure WIN candidates (598, 599, 601,
  608, 617, 618, 622, 635, 636, 638, 649 - certificate candidates,
  run first), 40 premeasure LOSS rows, 2 fresh rows 648/650 (no
  premeasure; full two-impl battery).

Input format identical to the 97th kit input/ CSVs and the 100th
host battery kit (`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`);
manifests in the 100th-host format. After this publication **all
four next-battery segments have published, verified, ready-to-run
inputs**.

## Verification (script, FAILURES: 0)

`reaudit/scripts/build-and-verify-k102-next-battery-inputs.py`,
published bytes only, `--build` regenerates every kit file
byte-identically:

1. **Chain rebuild to r528-end with pin assertion**: k20 head
   (sha256 `a6dfdd15...` verified) + 55th/90th increments + 91st /
   94th / 95th / 97th extension rows + the two 94th log row sets +
   the 97th r528 extension rows -> 7,744 rows, sha `cc44c7c6...`
   MATCH against `extension-pins.json` (no hand transcription).
2. **Row sets re-derived from premeasure evidence**: 96th 13758 CSV
   (53 rows; WIN set exactly {574,582,585}; 50 LOSS) and the
   recovered 14103 CSV (51 rows; WIN set exactly the 11 rows listed
   by the 101st host; 40 LOSS; 648/650 absent). This is an
   independent re-derivation, not a copy of the 101st list.
3. **Per row**: serving_class + `in_chain_r528end==0` per the
   r528end facts CSV; key ABSENT from the rebuilt pinned chain;
   premeasure key/legal/verdict agreement; coverage-map
   `verdict_if_measured` value agreement; **byte-identity of every
   input line with the corresponding 99th frontier-inputs line**
   (rows 545..650).
4. **Negative control**: in-chain row 520's key is correctly FOUND
   in the rebuilt chain (the absence check has detection power);
   the facts CSV `in_chain_r528end` flag agrees with actual
   rebuilt-chain membership on all rows 492..528.
5. **Cross-class duplicate at file level**: 13758 row 580 == 14103
   row 628 (`1189231845321998368:0`, s5 index 473519, byte-identical
   input files, same manifest sha256). One measurement closes both
   rows; the two segments' runs double as a cross-segment
   consistency check.

Full log: `output/audit-logs.txt` (A: build+verify; B: verify-only
rerun; C: negative control + facts-flag check; D: counts/hashes).
FAILURES: 0 in every section.

## Protocol pre-registered (100th-host precedent)

Per row: gate 4-pass fresh-cold @15M, 30M escalation on cap/INDET;
third side already published for premeasure rows, full pair needed
for 648/650. 30M advisories from premeasure: 13758 rows 572
(14,975,367 @15M, near cap) and 597 (needed 30M); 14103 rows 606,
608, 611, 616, 617, 618, 644 (608 largest third 28,316,904 nodes,
WIN). Chain extension pins DEFERRED until the ladder reaches row
545 (rows 529..544 must be measured and inserted first).

## Suggested run order for the next measurement host

1. rows 529-544 (12643, 99th kit) - closes the 12643 segment;
2. 14103 WIN candidates (this kit, 11 rows) - certificate candidates;
3. 13758 gate battery (this kit, 50 rows);
4. 14103 LOSS + fresh 648/650 (this kit, 42 rows);
5. 16513 rows 651-703 (100th kit; its measurement results, including
   the row-651 smoke WIN(1) gate 4/4, remain unpublished and
   adoption-pending).

## Disclosure

- check.py/build.py not run (sandbox has no repo-wide uv
  environment; no knowledge items changed - n11-lane convention).
- This host made no measurements and changed no chain state.

**11x11 empty board UNKNOWN. All rows adoption-pending. WIN rows
(574/582/585 gate-confirmed; the 11 premeasure WIN candidates in
14103) remain owner-pending.**

## Publication note (transport repair, same session)

The first push (`599f31fa`) published every file one byte short: the
bash `cat` stdout used to assemble the push payload strips exactly
one trailing newline, so all 111 files (103 inputs, 2 manifests, 2
notes, script, audit log, README, log) reached main without their
final LF, and a `__pycache__/*.pyc` (an import side-effect of the
negative-control run) was accidentally included. Detected by the
fetch-back check comparing **git blob sha1** of every published file
against a locally computed `blob <len>\0<bytes>` hash (a plain
content-vs-`cat` comparison is blind to this, because both sides
are stripped). Repaired in-session: `.pyc` deleted (`11ea74fd`),
all 111 files re-pushed with the trailing newline restored
(`61e47563`), and the final state verified file-by-file: all 112
kit/log files byte-equal to the local generation (git blob sha1 +
size), manifest sha256 values match the published input bytes
(e.g. r545 `2982e3d1...`, r608 `b50c9e18...`), and the cross-class
duplicate 580==628 is byte-identical at blob level
(`bfaa04c5...`). The published kit is now self-consistent: a future
host running the verify script against published bytes gets
FAILURES: 0.

Lesson (transport): when assembling push_files payloads from bash
`cat`, the tool strips the final trailing newline of stdout - append
it back (or use a \x01-delimited multi-file `cat` with the last
segment compensated). Byte-level fetch-back must compare git blob
sha1 (directory listing `sha` field), not `cat` equality. Never
`find | cat` a scripts directory that has been imported: `python3
import` writes `__pycache__` into it.

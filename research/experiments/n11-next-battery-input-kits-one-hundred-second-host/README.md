# n11 next-battery input kits: class 13758 gate battery + class 14103 segment battery (102nd host, 2026-12-04)

Audit-only host (no compiler toolchain, direct network 403, python3
only, GitHub via the connector API). No new measurements; everything
below is machine-verified from published bytes only.

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS adjudication
belongs to the chain owner, nodes/wall_s are df-pn bookkeeping.

## What this kit is

The 101st host's next-candidate list had four segments. Two of them
already had published, second-host-verified ready-to-run inputs
(12643 rows 529-544: the 99th kit; 16513 rows 651-703: the 100th kit,
fully verified by the 101st). The other two had none. This kit closes
that gap, so after this publication **all four next-battery segments
have published, verified, ready-to-run inputs**:

1. **`input/13758-loss-gate-battery/`** - rows 545..597 minus the
   three already gate-confirmed WIN rows 574/582/585, i.e. the **50
   premeasure-LOSS rows** (96th-host third-impl premeasure). The
   third-implementation side is already published and audited (96th
   premeasure pairs node-identical; 98th raw-vs-CSV audit; 101st
   value-level check 53/53). What is missing for two-implementation
   agreement is the **gate 4-pass** side: this is the gate battery.
2. **`input/14103-battery-598-650/`** - the full class-14103 segment,
   rows 598..650 (53 rows): **11 premeasure WIN candidates**
   (598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649 - the
   coordinator's certificate candidates, run these first), **40
   premeasure LOSS rows**, and the **2 fresh rows 648/650** that have
   no premeasure (full two-implementation battery needed).

Input format is identical to the 97th kit `input/` CSVs and the 100th
host battery kit: one line per file,
`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, LF-terminated. Manifests
follow the 100th-host format
(`rNNN.input.csv sha256=... s5=... lo=... hi=... legal=...`).
`premeasure-notes-*.txt` files carry the per-row premeasure
verdict/nodes/cap so the measurement host can plan 30M escalations.

## Derivation and verification (script, FAILURES: 0)

`reaudit/scripts/build-and-verify-k102-next-battery-inputs.py`
(from published bytes only; `--build` regenerates every kit file
byte-identically):

1. Rebuilds the s5 chain from the k20 head cache
   (sha256 `a6dfdd15...` verified) through the published
   increment/extension row sets to **r528-end and asserts the
   published pin** (`extension-pins.json`, 7,744 rows, sha
   `cc44c7c6...` MATCH). Every freshness check below is anchored to
   the pinned chain state.
2. Re-derives both row sets from the published premeasure evidence:
   96th 13758 results CSV (53 rows, WIN set exactly {574,582,585},
   50 LOSS) and the recovered 14103 premeasure CSV (51 rows, WIN set
   exactly the 11 rows above, 40 LOSS, 648/650 absent).
3. Per row: serving_class and `in_chain_r528end==0` per the r528end
   facts CSV, key **absent from the rebuilt r528-end chain**,
   premeasure key/legal/verdict agreement, coverage-map
   `verdict_if_measured` agreement (value level), and **byte-identity
   of every input line with the corresponding 99th
   `frontier-inputs-529-703.csv` line** (rows 545..650).
4. Negative control: the in-chain row 520 key is correctly FOUND in
   the rebuilt chain (the absence check has detection power), and the
   facts CSV `in_chain_r528end` flag agrees with actual rebuilt-chain
   membership on all rows 492..528.
5. Cross-class duplicate: 13758 row 580 == 14103 row 628
   (`1189231845321998368:0`, same s5 index 473519, byte-identical
   input files). One measurement closes both rows; the two segments'
   runs of this key double as a free cross-segment consistency check.

## Protocol pre-registered (following the 100th-host precedent)

- Per row: gate 4-pass (pp1..pp4, fresh-cold, budget 15M, escalation
  to 30M on cap/INDET). For 13758 rows and 14103 rows with published
  premeasure pairs, the third-impl side is already published; for
  648/650 run the third pair as well (cap 15M, 30M escalation).
- 30M escalation advisories from premeasure: 13758 - 572 (14,975,367
  nodes @15M, near cap) and 597 (needed 30M in premeasure); 14103 -
  606, 608, 611, 616, 617, 618, 644 all needed 30M (608 is the
  largest third at 28,316,904 nodes, WIN).
- Chain extension pins are DEFERRED until the ladder reaches row 545
  (rows 529..544 must be measured and inserted first). This kit
  publishes measurement inputs only; insertion/pinning is a later
  host's step.
- All rows adoption-pending scratch; WIN/LOSS adjudication belongs to
  the chain owner.

## Reproduction

```sh
python3 reaudit/scripts/build-and-verify-k102-next-battery-inputs.py \
  <repo_root> <this-kit-dir>          # verify published bytes
# add --build to regenerate every input file + manifest byte-identically
```

Full audit log: `output/audit-logs.txt` (sections A: build+verify;
B: verify-only rerun; C: negative control + facts-flag value check;
D: file counts and manifest hashes). FAILURES: 0 in every section.

## Suggested run order for the next measurement host

1. rows 529-544 (class 12643, 99th kit) - closes the 12643 segment;
2. 14103 WIN candidates (this kit, 11 rows) - certificate candidates;
3. 13758 gate battery (this kit, 50 rows) - closes the 13758 segment's
   two-impl agreement (574/582/585 already gate-confirmed WIN);
4. 14103 LOSS rows + fresh 648/650 (this kit, 42 rows);
5. 16513 rows 651-703 (100th kit, inputs fully verified by the 101st;
   measurement results, including its row-651 smoke WIN(1), remain
   unpublished).

11x11 UNKNOWN. check.py/build.py not run (sandbox has no repo-wide uv
environment; no knowledge items changed - n11-lane convention).

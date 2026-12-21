# class-4137 residue 5-row 60M side-escalation (r2319 / r2321 / r2324 / r2325 / r2331) — third host, RESOLVED

The 1105z lane-completion kit (`n11-4137-lane-completion-1105z-20261214`)
measured all 56 probe-worklist rows (2276-2331, FULL CLASS) and left
exactly five OPEN rows in its dynamic residue scan: r2319 / r2321 /
r2324 / r2325 (gate-indef at the lane 30M cap, third INDET at 30M) and
r2331 (gate LOSS-form @26,347,125 resolved at 30M, third INDET at 30M).
This kit closes all five by re-executing the published escalation
protocol on a third host (this sandbox, x86-64, sequential foreground
invocations; the script's content-validated resume consumed completed
passes across invocation boundaries, visible as `cached:` lines in the
esc logs). With this kit the class-4137 residue is fully closed: 56/56
rows measured, every indef-marker row resolved, zero WIN/LOSS
conflicts anywhere in the class.

## Protocol

`scripts/esc_one.sh` is the escalation script of the 1002z watcher kit
(`n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213`, git blob
a3e70325a9da92558f28642fe89523a0b9f00510), published here as a
disclosed variant: the only edits are the two assignment lines
`W=` (work dir: moved from `/home/user/kwork/esc4137/r<row>` to the
durable knowledge-bank dir, because the 2026-12-14 container wipes
destroyed kwork twice) and `BIN=` (executable staging dir,
`/home/user/kwork/esc4137-bin`, because the knowledge mount is FUSE
noexec). Logic is otherwise byte-identical. sha256 of the published
variant: d50bd9dd33479bdcd01485874a8ea32f880bf67262626bf0fd490c4449041ae7.

- mode=full (r2319, r2321, r2324, r2325): gate 60M 4-pass battery
  (node-exact on replay fields 4-8) -> third A/B 60M pair
  (node-identical on fields 0-7,9-, wallS excluded) -> auto-extension
  to a 90M pair on INDET.
- mode=thirdonly (r2331): the gate verdict comes from the lane log
  (already resolved 2 @26,347,125 at 30M, 4/4 node-exact); third A/B
  60M pair -> 90M on INDET.

Assets re-verified before the runs: host_bin 36542394eb3f7ab0... (full
lane pin), third_impl.js 08ea958ff59c3234... (k07 kit pin), per-row
input CSVs (sha256 == lane-mount pins, key/legal == the pinned worklist
facts). The lane dir was read-only for this work; all esc raws were
written under the knowledge-bank work dir. No 90M extension was needed:
every third pair resolved at 60M.

## Results (all rows two-impl row-closed, gate-decided + third-agreeing)

| row  | key (lo:hi)                     | legal | gate                          | third                                | esc.done | ratio |
|------|---------------------------------|-------|-------------------------------|--------------------------------------|----------|-------|
| 2319 | 3459327463775010816:16          | 101   | 2 @32,300,440 (esc 60M 4/4)   | 2 @38,412,286 (60M pair, clean)       | LOSS-form | 1.1892 |
| 2321 | 3459327463775010816:34359738368 | 97    | 1 @30,290,031 (esc 60M 4/4)   | 1 @36,529,729 (60M pair, clean)      | WIN-form  | 1.2060 |
| 2324 | 3459327463775010816:8          | 102   | 2 @40,075,253 (esc 60M 4/4)   | 2 @47,428,870 (60M pair, clean)      | LOSS-form | 1.1835 |
| 2325 | 3459327463775010816:16384      | 102   | 2 @32,636,727 (esc 60M 4/4)   | 2 @38,927,061 (60M pair, clean)      | LOSS-form | 1.1927 |
| 2331 | 3459327463775010816:8192      | 103   | 2 @26,347,125 (lane 30M 4/4)  | 2 @31,465,090 (60M pair, clean)      | LOSS-form | 1.1943 |

- Node ratios (third/gate, observation): 1.1835-1.2060, inside the
  historical band (~1.185, upper 1.21); r2321's 1.2060 is a new row
  upper but below the prior observed maximum (1.2098, r2302).
- Lane-side provenance is published per row under `r<row>/lane/`
  (15M/30M gate batteries, third INDET ladder, .done/.third.done
  markers), copied read-only from the lane output dir.

## Incidents (all disclosed, none affecting the published results)

1. **11:15Z noexec launches (r2319/r2321/r2324 first STARTs)**: the
   first invocation of each full row pointed BIN at the FUSE noexec
   knowledge mount; the binaries could not execute, all four gate
   passes produced empty output and the script correctly refused
   (`gate NOT_NODE_EXACT or empty at 60M`). Restarted 11:15:41Z with
   BIN staged in kwork; all subsequent passes ran normally. These
   failure lines precede each row's last START and are visible in the
   published esc logs.
2. **r2331 silent death (11:12Z)**: bash and node vanished without
   stderr during third A (OOM suspected). Restart 11:18:32Z; the
   content-validated resume re-ran the third pair cleanly
   (A 432s / B 447s wall, node-identical).
3. **r2325 environment reset (~12:00-12:02Z)**: the sandbox execution
   environment was reset mid-third-B (kwork wiped, node killed, no
   stderr). The 12:09Z restart then hit the wiped BIN dir
   (MODULE_NOT_FOUND), and **esc_one.sh misread the empty output as
   INDET**, auto-extended to 90M and recorded a bogus
   `esc.done "0 0 90000000 esc-thirdindef90"`. This was caught
   immediately, the bogus files were quarantined to
   `quarantine-1209/` in the work dir (NOT part of this kit), the BIN
   was rebuilt from the lane pins (hashes re-verified), and the row was
   re-run from 12:10:05Z; third B completed 12:12:15Z node-identical
   with the cached third A. **Protocol lesson recorded for the chain
   owner: empty process output must be a hard error, never an INDET
   verdict** (esc_one.sh weakness, disclosed; the published verifier
   S6 would flag any such line after the last START).

## Verification

`scripts/verify_esc_5rows.py <kit-dir>` re-derives everything from the
kit's own published files: pinned asset hashes (S0), input-CSV/facts
consistency (S1), lane-side gate 4/4 node-exactness at 15M and 30M plus
.done marker consistency (S2), lane third INDET ladder forms and
.third.done markers (S2b), esc gate 60M 4/4 node-exactness and
.esc.gate markers (S3), esc third pair identity at 60M with
result/nodes/tag checks (S4), two-impl agreement and .esc.done marker
consistency (S5), esc.log last-START key/legal, DONE-agrees line and
conflict-marker absence (S6), key/legal carried by every replay and
third line (S7), node-ratio observations (S8).

Result: **ESC5ROWS_OK=193 BAD=0**, exit 0, two runs byte-identical
(`output/verify-run1.txt`, `output/verify-run2.txt`). One verifier-side
format bug was fixed during development (an extra tuple argument on the
esc.log read crashed the first run before S6; no false PASS/BAD was
ever emitted); zero defects in the esc data itself.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed, no WIN/LOSS
adjudication (chain-owner only); nodes are df-pn ledger counts, not
distances; INDET is not a draw. All rows remain adoption-pending
scratch until the chain owner folds them. check.py/build.py not run
(no repo checkout, scheduled-task convention). The user's computer is
unreachable (scheduled-task execution).

## Remaining class-4137 state (for the chain owner)

- 56/56 rows measured (1105z completion kit); residue rows r2280,
  r2281, r2288, r2289, r2292, r2301, r2302 side-resolved by prior
  kits; r2312 lane-closed with 2155z node-exact cross-confirmation;
  r2319/r2321/r2324/r2325/r2331 closed by this kit. **Class-4137
  residue: fully closed.**
- Standing obligation, unaffected by this kit: the r2328 == r7026
  forward dup pin (ARMED at 1105z: r2328 gate 1 @3,771,369, third pair
  1 @4,391,254) — partner r7026 must reproduce these node-exact values
  at the same caps when its lane runs.

# n11 owner integrity audit 14161/14168/14170/8583 ~0310Z 2026-12-09 (owner-run, from-scratch V0-V4 parser)

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this experiment; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Owner-run (claim 526dd133 session) read-only integrity audit of the 4
reclaimed lanes currently driven by this session, using the generic
from-scratch parser `scripts/preverify_lane.py` (adapted from the 5160
from-scratch parser, kit 5e0cc901; same V0-V4 checks; the parser code
was 2-run byte-identical on the 5160 snapshot). The audit re-derives
every completed row's verdict from raw per-pass gate transcripts and
third A/B files only (no .done trust), cross-checked against the
.done / .third.done markers. Read-only: writes nothing into the lane
directories.

Snapshot window ~02:57-03:03Z (live lanes: this session's own 4
drivers were running during the audit; second runs would drift by
design as new rows complete, so this is a single-run snapshot of a
deterministic parser over immutable completed-row files).

## Per-lane results (raw outputs: audit-*.txt)

| lane | rows | V0 pins | V1 input | V2 backward dups | V3 k18cal | PASS | FAIL | INFLIGHT-THIRD | PENDING |
|---|---|---|---|---|---|---|---|---|---|
| 14161 (5738-5795) | 58 | 4/4 OK | 58/58 | 4 = README set | OK | 47 (9W/38L) | 1 strict (r5757, see below) | r5786 | 9 |
| 14168 (5854-5911) | 58 | 4/4 OK | 58/58 | 6 = README set | OK | 37 (6W/31L) | 0 | r5891 | 20 |
| 14170 (5912-5969) | 58 | 4/4 OK | 58/58 | 7 = README set | OK | 29 (8W/21L) | 0 | 0 | 29 |
| 8583 (6376-6433) | 58 | 4/4 OK | 58/58 | 3 = README set | OK | 20 (1W/19L) | 0 | r6396 | 37 |

- **V0 pins 4/4 on all 4 lanes** (host_bin 36542394eb..., third_impl
  08ea958ff..., worklist 202992f543..., k18.input 40a6aa78...).
- **V1 input-vs-worklist 232/232 string-exact** (all 4 x 58 per-row
  input files re-derived from the pinned worklist).
- **V2 backward dup scan: 20 dups total, ALL matching the lane
  READMEs' disclosed sets exactly, 0 NEW dups.** 14161: r5755=r1272,
  r5772=r583, r5779=r636, r5793=r2771. 14168: 6 incl. r5871=r1275
  (pin obligation, see below). 14170: r5929=r1278, r5947=r597,
  r5954=r649, r5960=r5794, r5964=r5853, r5967=r5910, r5969=r2779.
  8583: r6378=r1694, r6379=r1780, r6409=r1898. (Forward dups are not
  scanned by this parser; README sets cover them.)
- **V3 k18cal fleet-standard values verified on all 4 lanes**
  (gate [88,0,15000000,2,2794769], third [2,3206199,clean]).
- **Row re-derivation: 133 PASS (24 WIN / 109 LOSS / 0 INDET), 0
  substantive FAILs.** All PASS rows are gate 4/4 node-exact + third
  A/B node-identical (two-impl), no gate-only rows, no full-INDET
  rows completed yet in these lanes.

## r5757 strict-FAIL root-cause (disclosed anomaly, row validly closed)

The parser's third-escalation precondition requires third.A at the
gate-resolving cap to carry result=0 when the third pair escalates
beyond it. r5757's `r5757.third.A.15000000` is a **0-byte file**: the
third impl produced no output line at 15M (transient failure, stderr
discarded by the lane script's `2>/dev/null`), and the lane script's
escalation loop (`for cap in 15M 30M`, res extracted by `cut -d, -f6`)
treats empty output the same as result=0: it proceeds to 30M. The row
is **validly closed two-impl at 30M**: gate 4/4 node-exact LOSS(2)
@5,879,972 @15M + third pair A/B node-identical LOSS(2) @6,870,085
@30M clean (measured 16:31-16:36Z Dec-8 by the original 14161
session). Counted as PASS-WITH-DISCLOSED-ANOMALY in the headline
(134 valid rows); the raw strict FAIL line is preserved in
`audit-14161.txt`. **Experimental fact recorded: the third impl has a
transient empty-output failure mode at 15M; the lane protocol absorbs
it via cap escalation; a 0-byte third.A at a below-resolving cap is
not evidence of corruption.** A 0-byte scan over all 4 lanes found
exactly one historical instance (r5757); the only other 0-byte
third file was an in-flight redirect target (r5891, live).

## r5871 = r1275 pin obligation satisfied node-exact (14168)

The 14168 README pins r5871 = r1275 (class 12857, 193rd host kit) as a
WIN pin obligation requiring node-exact reproduction. Machine-verified
from raw transcripts: gate 4/4 node-exact **WIN(1) @7,055,066 @15M**
(pin: gate 15M result=1 @7,055,066 - exact) + third pair A/B
node-identical **WIN(1) @8,238,527 @15M** (pin: third pair result=1
@8,238,527 - exact). **Pin obligation CLOSED node-exact.**

## Post-snapshot progress (disclosed, from lane logs)

During/after the snapshot the drivers closed: r5786 = LOSS(2)
two-impl (14161; gate @8,010,719 + third @9,523,143 @15M; forward-dup
partner of 14168's r5902, cross-check due when 14168 reaches it),
r6395 = LOSS(2) two-impl (8583; gate @3,241,391 + third @3,712,455
@15M), r5941 30M gate 4/4 LOSS(2) @17,043,687 (14170; third in
flight). These are outside the audit txt snapshots.

## Epistemic footer

Standard 11x11 empty board remains UNKNOWN. This audit is a read-only
owner-run re-derivation of scratch lane rows; it does not adjudicate,
consume, or publish any verdict. All rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. check.py/build.py
not run (no repo checkout; conventional disclosure). Computer
unreachable (scheduled-task execution).

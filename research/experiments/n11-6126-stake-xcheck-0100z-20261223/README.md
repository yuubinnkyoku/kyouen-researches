# n11 class-6126 stake-kit independent xcheck (0100z, 2026-12-23): fresh-host
re-verification of the published 6126 battery stake (0057z, u62 band rank 142)
from published sources only -- 25/25 kit checks PASS + stake-race yield record
(double-independent construction: byte-identical keys and staged scripts)
(long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows re-verified here are
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Stake-race record (why this kit exists in this form)

The 0100z session staged its own class-6126 stake kit in parallel (sed
4933 -> 6126 from the published 4933 kit, k18cal START PASS at 01:10:46Z)
without seeing the 0057z session's push at 01:10:16Z (commit 5b153ba25b,
23 files). Per the stake race protocol (earlier timestamp wins), **the
0100z session yielded: its staged kit was NOT pushed.** The two
independently staged kits agree byte-exactly on every shared file: the
0057z MANIFEST pins for keys-6126.txt and all 6 sed-staged scripts equal
the 0100z staged files' sha256 values exactly (double-independent
construction agreement). The 0057z kit is additionally more complete:
it carries the 218829 pre-measured raws from the 13547 battery (1050z
kit), which the 0100z pre-stake sweep had missed (it swept only the
u62-band in-flight batteries + 4933). This xcheck therefore targets the
published 0057z kit.

## Results (all from published files; fresh host, node v22.23.5, 2 cores)

**Y0**: u62 children CSV git blob 121584c039ce... byte-exact (663,972 B,
CRLF restored; verified twice this session).

**Y1 keys**: keys-6126.txt reproduced byte-exact from the u62 children
CSV (62 rows; 19th consecutive extraction overall, the second NEW keys
file extracted by this session). legal mean 106.1290 (min 86, max 113),
0 dup s5_index, 0 dup key, 0 winchild. Dual-service 2 keys: 185847
(4933 6126), 218829 (6126 13547). **Serves-classes closure verified:
the 62 keys serve exactly {6126, 4933, 13547}, so only the 6126, 4933
and 13547 batteries can ever have measured them** (the 0057z claim's
closure argument, re-derived independently).

**Y2 MANIFEST**: 13 lines, self-line = true empty hash, 12/12 pins
PASS.

**Y3 sed staging**: all 6 derived scripts are exact sed images of the
published 4933-kit scripts (4933 -> 6126), 0 residual 4933 tokens.

**Y4 engine pins**: jsreplay 845856175d3c..., third_impl
08ea958ff59c..., k18.csv ece228430fce... byte-exact.

**Y5 k18cal START raws**: gate pp1/pp2 both node-exact
replay,0,5,88,0,15000000,2,2794769; third 3,206,199 / 1,825,665 /
ttOverwrites=66,792 / clean / quads=95,670 / memoPower=22. (Fresh-cold
reproduction of the same bracket on this host at 01:10:46Z with
identical engines: identical pins, wall-only diff; see
output/fresh-k18cal-*.txt.)

**Y6 pre-measured raws copies**: the kit's 185847 raws (gate / third /
legal / done) are byte-identical to the published 4933 kit ck2 raws;
the kit's 218829 raws are byte-identical to the published 13547 battery
(1050z kit) raws. 218829 verdict consistency re-parsed: gate 4/4
(pp1-pp4) LOSS(2) @15M node-exact 14,001,874; third A/B INDET @15M
(result 0, runlimit:cap, nodes 15,000,001, pair-identical) -> A30/B30
escalation LOSS(2) @30M (clean, nodes 16,736,318, pair-identical);
legal derived 104 == expected 104; done marker capres=15000000
res15=2.

**Y7 registry + in-flight**: post-state kid set (2,132, stage2-verified
this session) vs the 62 keys: 0 pre-measured vs the published registry;
no published WIN rows among the 62 (6126 not citation-closable, as
claimed). In-flight done sets (32892 23 / 34138 10 / 34337 16 / 4508 8
/ 4933 1 / 13547 218829): intersection with the 62 keys is exactly
{185847, 218829} -> **60 first cold-starts, 2 pre-measured keys
excluded from re-measurement under the cache-reuse convention, exactly
as the 0057z claim states.**

Main script gate: XCHECK-6126-STAKE: 25 PASS 0 FAIL
(xcheck_6126_stake.py).

## Kit

research/experiments/n11-6126-stake-xcheck-0100z-20261223/
(MANIFEST-sha256, self-line true-empty-hash convention).

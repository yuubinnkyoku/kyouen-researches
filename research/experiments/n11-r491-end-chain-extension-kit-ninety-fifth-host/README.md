# n11 r491-end chain extension kit (ninety-fifth host)

Standard 11x11 empty board: **UNKNOWN**. This kit extends the
solver-trusted s5 chain cache from r464-end (7,681 data rows,
94th host) to **r491-end (7,707 data rows; 7,708 lines with
header)** by inserting the 26 class-5687 worklist rows
465..470, 471..482, 483..488, 490, 491 measured by this host
(row 489 is skipped: cross-class duplicate already in chain as
WIN 2,715,037, re-verified at r488-end). Nothing here adopts a
verdict, flips a class status, or claims a board outcome; all
rows are adoption-pending scratch and WIN/LOSS adjudication
belongs to the chain owner (r423-end `c5054f33` remains head of
record until adoption). Node counts are df-pn bookkeeping.

## Contents (sha256 prefix, byte-exact, LF endings)

- `scen/chain-r491-end-extension-rows.json` `989ec457` - the 26
  inserts as `["rNNN",[lo,hi,result,nodes]]` (result 1=WIN,
  2=LOSS; nodes = 4-pass gate node count; r470 and r483 are the
  30M-escalated rows 16,026,237 / 15,364,096).
- `scen/extension-pins.json` `4e18f1e4` - the 26 state pins
  r465-end..r491-end with the log file that publishes each.
- `output/worklist-facts-492-703-r491end.csv` `33adf009` - the
  212-row worklist facts snapshot at r491-end (frontier 492 =
  s5 23431 `1152921504741064816:0` legal 82, class 12643;
  in_chain_r491end = 0 on all 212 rows; per-class census 53 rows
  each for classes 12643 / 13758 / 14103 / 16513).
- `reaudit/scripts/replay-r491-end-ninetyfifth.py` `50f404c5` -
  logs-only ladder replay (see below).

## Reproduction

`python3 reaudit/scripts/replay-r491-end-ninetyfifth.py <repo_root>`
rebuilds the ladder from published bytes only: k20 head pin ->
k314-end -> r434-end -> r438-end, the 89th-host facts CSV, the
91st kit (r441..r445), the 94th kit (r446..r452), the 94th-host
second/third log chain rows (r453..r464), then this kit's 26
inserts, verifying every state pin byte-exact through
**r491-end `81f3592c2da0536e3e8d33faf2ca3a5d4e7be7d5dc709c8400b03138efae7872`**
(7,707 data rows), the r489 skip claim, and this kit's facts
CSV in one pass. Serialization rule (published, 55th kit):
header line + rows sorted by `(len(lo), lo, len(hi), hi)`,
`\n`-joined with trailing newline; row
`s5verdict,{lo},{hi},5,{result},{nodes}`.

On this host a partial replay from the published r445-end base
(18 published 94th rows + this kit's 26 rows) reproduced all 44
pins byte-exact and the facts CSV before pushing.

## Machine facts (this host, class 5687 rows 465..491)

21 LOSS(2) / 5 WIN(1); WIN rows 483, 485, 486, 490, 491 - exactly
the five WIN candidates the 93rd-host premeasure (commit
`20b5315f`) predicted. All 26 rows: gate 4/4 node-exact
fresh-cold passes (r470 and r483 escalated to 30M) + third-impl
pair (r0/r1 node-identical), and third results node-identical to
the 93rd premeasure on all 26 rows (machine comparison 26/26).
With the 94th host's 446..464 this closes the two-host,
two-implementation confirmation of premeasure segment 446..491
(46 rows). Lane tally 441..491: 44 LOSS / 5 WIN (adoption
pending). k18 calibration byte-exact (gate 2,794,769; third
3,206,199 / exp 1,825,665 / ttOv 66,792; csv `40a6aa78`).

Known correction carried in this publication: the first and
second 95th-host logs originally printed line counts (data rows
+ 1) in some row-count parentheticals; both are republished
corrected alongside this kit. Pins and sha256 values were
unaffected.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the measurement sandbox, per convention). 11x11
empty board UNKNOWN; no verdict consumed.

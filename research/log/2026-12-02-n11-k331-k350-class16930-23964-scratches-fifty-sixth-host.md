# n11 k331..k350 scratch measurements (k331..k340 class 16930 probe_order 17..26, k341..k350 class 23964 probe_order 27..36; gate 4/4 + third pairs, two-impl agree, 19 LOSS + 1 WIN) + full k315..k330-end pin-ladder cross-host verification - FIFTY-SIXTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964 included) remain UNKNOWN. Nothing in
this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

## Environment rebuilt and verified (56th host, fresh sandbox)

Latest main re-fetched before work (HEAD at session start 8f22c7cf =
the K1533 fast-lane third commit; the long-lane head of record is the
55th-host third log e9a0b474, k330 is the last measured row).
Everything rebuilt from published bytes only:

- zig 0.13.0 tarball sha256 d45312e6... verified, pinned gate source
  trio at repo commit 154f3b7a (cpp/solvers: root 9193f5b6 / micro
  5976935d / quarantine 2e36d694, all shas verified), `zig c++
  -std=c++20 -O2` host build,
- gate_runner 9e483210 and third_impl 08ea958f sha-verified from the
  published k08 / k07 kits,
- **k18 calibration BYTE-EXACT**: input csv sha256
  40a6aa78... (machine-generated
  `target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`), gate raw
  sha **04975a19 x2** (2-pass determinism), replay row
  `0,5,88,0,15000000,2,2794769,5,...` node-exact vs the published k18
  raw (nodes 2,794,769, result 2, wall_s 5). Gate trusted on this
  host.

## k314-end chain cache rebuilt + FULL k315..k330 extension pin ladder verified byte-exact

Rebuilt the canonical k314-end chain cache from published bytes only
(repo k20 head cache a6dfdd15 + the 294 published increment rows,
taken verbatim from the 55th-host kit's
`scen/chain-k314-end-increment-rows.json`):
**81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26,
7,222 data rows, one-shot.** Fourth independent logs-only rebuild of
this pin (51st, 53rd, 55th, this host).

Then appended the sixteen published k315..k330 rows (values taken from
the publishing hosts' logs) and reproduced ALL SIXTEEN published
extension pins byte-exactly in one pass:

k315-end a2fa6123, k316-end c1d6ffc0, k317-end 94372aa9,
k318-end d8376e4b, k319-end e9fa61c0, k320-end 1cac9d0b,
k321-end add58a04, k322-end 982cb776, k323-end 05e8a60e,
k324-end de5d2f95, k325-end 50a6a1c8, k326-end f8a7cdc5,
k327-end b5656698, k328-end 15544ea9, k329-end 4739c29b,
**k330-end 4ff238ada88f470fcf893a15f199f6a3104331530986276e1c8f2cdd78af4980
(7,238 rows)** - every pin matches the publishing hosts' values
(53rd/54th/55th-host logs). This is the first host to reproduce the
complete k315..k330 extension ladder logs-only; serialization rule
(header + rows sorted by (len(lo),lo,len(hi),hi), trailing newline)
re-confirmed over the whole ladder.

## k314-end refresh worklist regenerated (byte-identical, third host)

Ran the published 55th-host refresh script
(f306885e-lineage, CACHE pin 81bd431e verified, 5 input pins
verified: 54f9c364 / b658290a / 954d3a10 / 78655e94 / 81d23160)
against the rebuilt cache. All four outputs BYTE-IDENTICAL to the
published kit outputs:

- probe-worklist.csv sha256 202992f5... , 63,758 rows,
- closure-classes.csv 96140035, per-root-coverage.csv b7ba6fc1,
- refresh-summary.json 377f7600 (census: unknown 34,037 /
  excluded_now 483 / free 39; probe_order 1..16 = k315..k330
  previously measured).

## Measurements k331..k350 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`, FOUR fresh-cold
passes (one process per pass) + third_impl.js pair (`--cap=400000000
--wallcap=260 --memo-power=22`, r0/r1). Input csvs machine-generated
(`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`). Zero 15M truncations in
any run; legal derived == legal input in every third run (clean).

Rows k331..k340 are worklist probe_order 17..26, serving class 16930
(the remaining class-16930 worklist head; probe_order 27 onward serves
class 23964, unknown_now 51). Rows k341..k350 are probe_order 27..36,
serving class 23964.

| row | order | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | third exp | csv sha |
|-----|-------|-----------|-------|---------|------------------------------|--------------------------|-----------|---------|
| k331 | 17 | 1152921504942391296:272 (s5 560932) | 88 | **LOSS(2)** | 5,246,173 | 6,063,206 / 6,063,206 | 3,457,950 | 5bf7bd61 |
| k332 | 18 | 1152921642314235904:272 (s5 560956) | 89 | **LOSS(2)** | 2,793,209 | 3,134,223 / 3,134,223 | 1,931,230 | 646ac158 |
| k333 | 19 | 1152921504875282440:272 (s5 560963) | 97 | **LOSS(2)** | 4,801,275 | 5,626,537 / 5,626,537 | 3,095,136 | bb434034 |
| k334 | 20 | 1152921504875282436:272 (s5 560982) | 87 | **LOSS(2)** | 4,030,919 | 4,632,529 / 4,632,529 | 2,609,294 | 7dba11fa |
| k335 | 21 | 1152921504875282434:272 (s5 561006) | 97 | **LOSS(2)** | 4,036,448 | 4,765,506 / 4,765,506 | 2,633,044 | 8bd18837 |
| k336 | 22 | 1152921504875298816:272 (s5 561040) | 94 | **LOSS(2)** | 3,155,007 | 3,617,826 / 3,617,826 | 2,034,468 | 2944b3cf |
| k337 | 23 | 1152921504875290624:272 (s5 561059) | 91 | **LOSS(2)** | 4,070,533 | 4,657,093 / 4,657,093 | 2,673,061 | 95082da6 |
| k338 | 24 | 1152921504875286528:272 (s5 561076) | 82 | **WIN(1)** | 4,030,154 | 4,624,143 / 4,624,143 | 2,621,990 | 6d67a792 |
| k339 | 25 | 1152921504908836864:272 (s5 561102) | 90 | **LOSS(2)** | 8,072,929 | 9,312,630 / 9,312,630 | 5,147,428 | 9e408c25 |
| k340 | 26 | 1152921573594759168:272 (s5 561141) | 80 | **LOSS(2)** | 2,989,035 | 3,365,088 / 3,365,088 | 2,051,538 | 2555be81 |
| k341 | 27 | 1157425104368435201:268435456 (s5 3867) | 98 | **LOSS(2)** | 2,260,608 | 2,581,351 / 2,581,351 | 1,487,591 | 00e25949 |
| k342 | 28 | 1157988054187638785:268435456 (s5 118987) | 88 | **LOSS(2)** | 1,817,009 | 2,045,618 / 2,045,618 | 1,241,579 | d19a3b2b |
| k343 | 29 | 3463268113447911425:268435456 (s5 184123) | 96 | **LOSS(2)** | 8,909,525 | 10,311,824 / 10,311,824 | 5,628,007 | 53f2b44e |
| k344 | 30 | 1157425379112124417:268435456 (s5 227547) | 98 | **LOSS(2)** | 2,589,686 | 2,981,250 / 2,981,250 | 1,659,929 | 809d3849 |
| k345 | 31 | 5769111122661605377:268435456 (s5 288693) | 90 | **LOSS(2)** | 2,436,655 | 2,784,115 / 2,784,115 | 1,615,630 | 79c9c78b |
| k346 | 32 | 1157425104234283009:268435456 (s5 327377) | 84 | **LOSS(2)** | 1,348,152 | 1,533,480 / 1,533,480 | 910,215 | 63d2cc38 |
| k347 | 33 | 1157425104234217473:268435457 (s5 382275) | 92 | **LOSS(2)** | 2,197,383 | 2,495,641 / 2,495,641 | 1,456,683 | 79376361 |
| k348 | 34 | 1157425104234217505:268435456 (s5 417409) | 95 | **LOSS(2)** | 1,921,340 | 2,181,217 / 2,181,217 | 1,294,613 | 210d84ab |
| k349 | 35 | 1158551004141060097:268435456 (s5 526492) | 88 | **LOSS(2)** | 1,413,852 | 1,595,420 / 1,595,420 | 972,068 | e19ebfb0 |
| k350 | 36 | 1157425241673170945:268435456 (s5 565599) | 92 | **LOSS(2)** | 3,016,245 | 3,447,950 / 3,447,950 | 1,965,449 | dac6a83f |

Gate raw sha notes (16-hex prefixes, wall_s-only diffs where they
differ): k331 9306f560 x4; k332 9e3e0311 x4; k333 709d9efb x4;
k334 b079d604 x4; k335 dcb5a475/406e7be3 x2/x2 (wall straddle);
k336 f349e27e/d2dec8df x2/x2; k337 59e9f9b2 x4; k338 724eb94e x4;
k339 2afb4e45 x4; k340 156cc5ab x4; k341 be571bc7 x4;
k342 8e3d976c x4; k343 362325d5 x4; k344 c091f42a/54045d73 + x2
(wall straddle); k345 7ba58ad4 x4; k346 37ba59b4 x4;
k347 bc39b6a5 x4; k348 54cc0359 x4; k349 ca1d6525 x4;
k350 0d2dd0c9 x4. Third-pair output shas differ only in wall fields
(pair node-identical) in every row; third tt state clean in every run.

Two independent implementations (pinned gate + third_impl.js) agree on
all twenty rows. **k338 is a WIN(1) row** (the third WIN row of the
class-16930 lane after k320/k321/k323); WIN-row adjudication rests
with the chain owner, as for all WIN rows. All rows
adoption-pending; no verdict adopted, no class status flipped, no
WIN/LOSS row consumed. Class 16930 and class 23964 both remain
UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Appending this session's twenty rows to the canonical k314-end chain
under the published serialization rule (hypothetical until the chain
owner adopts; k33 precedent; k314-end remains head of record):

- k331-end e8f4ad151c0ae956ac21577f0eb99f09a2729ce99993514fc80426cf7a395b03
  (7,239 rows)
- k332-end abec0c6da2368cd34ca5e1c21bffd80afa2a2f65b61850ae777e74cd6d6d1ad4
  (7,240)
- k333-end 47158713734f8dd7165c886d866125ed99dbdbe0a1263d67f9fdf806193f7359
  (7,241)
- k334-end fb165c4b5a6084be83f24629125f75792eab972585b096cf788f25768feac850
  (7,242)
- k335-end 1321727f1bea2f33fb90dc5c0ea0812ef3dd2961e8ba944468cbdda96c2cfe06
  (7,243)
- k336-end 32e167226b1dd6bf6630387bd92f2a44dc63bf3a2775140aabfe51c760b568e5
  (7,244)
- k337-end 743d7472787b474f14617930fac5bbc0f1841d280e5f7df56a9baa81cca6429d
  (7,245)
- k338-end df403de0b75129936b7b851677c107483ac09652e638d093110dc166a951d52e
  (7,246)
- k339-end bf50118a6f0f366f2f58d2d9b36d020e24a82e550b365b44073737a04774b68f
  (7,247)
- k340-end 411ed0c320eac02e10f5e36809ffb17f0ccfcb809215aa5ae15ba2cecdca7fe2
  (7,248)
- k341-end d3c0db134544e16456292170ad1fdb29420cd874813af726a2c31599a2fc4b29
  (7,249)
- k342-end b66fdfaeb4ca7e29879c8e75c46aa27a27fbbf2a0ada12ed55e0bd91b6851855
  (7,250)
- k343-end 80a059242541600737025928556174195d5c2d67a66aa6047a7da3a574ee2966
  (7,251)
- k344-end 720e67eddf95a2da659fc489cb3a9d117290a4f45dfc7012a2a5e2f830a9743a
  (7,252)
- k345-end c7a1eb879b83322c6138169e0328dddea5764739836e816b69b0388694a0c981
  (7,253)
- k346-end 10dc710ff94d9db8d68d62fbaf649797771c0b5aea2e55f118a1d305ed2264a5
  (7,254)
- k347-end e588f846e131637223a171d976fda58ddc7162bc0a643c41df2d7bef1bbfd0b6
  (7,255)
- k348-end 921a899df00a77c02b3f322ad7c52fadd3e290a174b035f6bf356383aa1852a4
  (7,256)
- k349-end 5de70d40371fd71cbfc7a95966efdc26052f83b6b493c684d71e5e82a2e1d348
  (7,257)
- **k350-end 8f473f504c7c55ce9f40d8ccbe272d31883f8c43460ab7b3378f437d745ebe45
  (7,258 rows)**

Chain rows appended this session (all adoption-pending, gate-node
counts):

```
s5verdict,1152921504942391296,272,5,2,5246173   (k331)
s5verdict,1152921642314235904,272,5,2,2793209   (k332)
s5verdict,1152921504875282440,272,5,2,4801275   (k333)
s5verdict,1152921504875282436,272,5,2,4030919   (k334)
s5verdict,1152921504875282434,272,5,2,4036448   (k335)
s5verdict,1152921504875298816,272,5,2,3155007   (k336)
s5verdict,1152921504875290624,272,5,2,4070533   (k337)
s5verdict,1152921504875286528,272,5,1,4030154   (k338, WIN row)
s5verdict,1152921504908836864,272,5,2,8072929   (k339)
s5verdict,1152921573594759168,272,5,2,2989035   (k340)
s5verdict,1157425104368435201,268435456,5,2,2260608   (k341)
s5verdict,1157988054187638785,268435456,5,2,1817009   (k342)
s5verdict,3463268113447911425,268435456,5,2,8909525   (k343)
s5verdict,1157425379112124417,268435456,5,2,2589686   (k344)
s5verdict,5769111122661605377,268435456,5,2,2436655   (k345)
s5verdict,1157425104234283009,268435456,5,2,1348152   (k346)
s5verdict,1157425104234217473,268435457,5,2,2197383   (k347)
s5verdict,1157425104234217505,268435456,5,2,1921340   (k348)
s5verdict,1158551004141060097,268435456,5,2,1413852   (k349)
s5verdict,1157425241673170945,268435456,5,2,3016245   (k350)
```

## Next worklist entries (probe_order 37.., class 23964, unmeasured)

k351 1157425653990031361:268435456 legal 92 (s5 599029), k352
1157425104234217473:268435968 legal 92 (s5 640914), k353
1157425104236314625:268435456 legal 102 (s5 687214).

## Status guards

11x11 empty board: **UNKNOWN**. All measurements are
adoption-pending scratch rows only. Refresh outputs are read-only
planning artifacts. No verdict adopted, no class flipped, no board
outcome claimed by this log.
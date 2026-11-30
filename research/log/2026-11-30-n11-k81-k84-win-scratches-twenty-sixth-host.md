# n11 k81..k84 (4228-block continuation) WIN pre-adoption scratches - TWENTY-SIXTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of the four worklist rows
pinned by the published twenty-fifth-host k78-end refresh worklist
(805c2828...) after its k79/k80 rows: k81 = `1152921504615235584:4228`
legal 87 (s5 199733), k82 = `1152921504623624192:4228` legal 83 (s5
199734), k83 = `1152921504640401408:4228` legal 94 (s5 199735), k84 =
`1152921504673955840:4228` legal 87 (s5 199736, pinned by the same
worklist after the k81..k83 rows). Same non-commit format as k43..k80.
NOTHING here adopts a row, consumes a verdict, or claims a board outcome;
the k42..k84 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

This host (twenty-sixth) started after the published twenty-fifth-host
log (21ef59e2 / fix fbdd5645). Latest main re-fetched immediately before
this push; none of k81..k84 was published by any host at push time.
Parallel fast-lane finite-geometry commits (K1475..K1478 etc.) have
paths non-overlapping with this log.

## Measurements (all two-implementation, all WIN)

- k81 input csv `target,0,5,1152921504615235584,4228,87,0,0,0,0,0`
  sha256 3f544138... . 15M: ALL FOUR
  `replay,0,5,87,0,15000000,1,10553343,<wall>,1152921504615235584,4228` -
  **WIN(1), nodes 10,553,343 = 70.4% of budget**, 4/4 node-exact, wall_s
  23/22/22/23 straddle (raws ceb749bd... x2 / f01404fe... x2 - wall_s
  variant). **GATE-PASS `87,15000000,1,10553343`** (runner 9e483210,
  fresh 2-pass determinism inside the runner). third_impl.js
  (08ea958f) pair: both WIN(1), nodes 12,498,855, expansions 6,532,546,
  ttOverwrites 8,304,551, legal 87 == 87 clean, pair node-identical
  (wall 38.74/39.04 s).
- k82 input csv sha256 4c9dd91c... . 15M: ALL FOUR raw byte-identical
  (all four raws ab154659..., wall_s 15 on all four)
  `replay,0,5,83,0,15000000,1,7272703,15,1152921504623624192,4228` -
  **WIN(1), nodes 7,272,703 = 48.5%**. **GATE-PASS
  `83,15000000,1,7272703`**. third pair: both WIN(1) nodes 8,597,449 /
  expansions 4,605,709 / ttOverwrites 4,403,171 / legal 83 == 83 clean
  (wall 26.43/27.44 s).
- k83 input csv sha256 cc5e405a... . 15M: ALL FOUR result 0, nodes
  15,000,000 - budget cutoff (k44/k58/k63..k66/k69/k80 precedent), raws
  263f5521... x3 / 64996228... x1 (wall 32/33). 30M reescalation: ALL
  FOUR `replay,0,5,94,0,30000000,1,25541199,<wall>,1152921504640401408,4228` -
  **WIN(1), nodes 25,541,199 = 85.1% of the 30M budget**, 4/4
  node-exact, wall_s 57/56/57/56 straddle (raws 30cbd42c... x2 /
  6ad81882... x2). **GATE-PASS `94,30000000,1,25541199`**. third pair:
  both WIN(1) nodes 30,555,413 / expansions 15,366,197 / ttOverwrites
  26,361,109 / legal 94 == 94 clean (wall 95.02/93.75 s).
- k84 input csv sha256 9e46be8b... . 15M: ALL FOUR raw byte-identical
  (all four raws 2b85ae33..., wall_s 16 on all four)
  `replay,0,5,87,0,15000000,1,7662388,16,1152921504673955840,4228` -
  **WIN(1), nodes 7,662,388 = 51.1%**. **GATE-PASS
  `87,15000000,1,7662388`**. third pair: both WIN(1) nodes 9,042,907 /
  expansions 4,686,686 / ttOverwrites 4,848,612 / legal 87 == 87 clean
  (wall 27.09/26.73 s).

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at commit
  154f3b7a: root 9193f5b6... (kyouen_dfpn_root.cpp), micro 5976935d...
  (kyouen_residual_micro.hpp), quarantine 2e36d694...
  (n11_s5_quarantine.hpp), sha256-verified after raw fetch; built
  `zig c++ -std=c++20 -O2` (host binary f1e1cffd... bookkeeping).
  gate_runner.sh 9e483210... (from the published k08 cppgate kit) and
  third_impl.js 08ea958f... (from the published k06 thirdimpl kit)
  sha-verified; runner sits in `scripts/` so `dirname $0/..` resolves
  to the kit root (fifteenth-host lesson).
- k18 calibration replayed byte-exactly: input csv 40a6aa78...
  regenerated from the published k18 key 1152921504606848033:268435456
  legal 88; full stdout sha256 04975a19... including wall_s 5; k18
  result 2 / nodes 2,794,769 reproduced (first attempt; no env reset
  occurred during this session).
- hand-merge: k16 head a0aeb868... (repo k16 adoption kit merged cache,
  6,924 data rows, byte-identical raw fetch) + the 25 published
  k17..k41 rows (k17..k20 verbatim from the published adoption-kit
  increment cache files, k21..k41 verbatim from the published
  adoption-premeasure scratch logs, per-row unique (lo,hi) regex
  extraction; the k25 log quotes the k24 row and was filtered by its
  own key) inserted in (lo,hi) sorted order: **ALL 25 intermediate
  chain pins reproduced byte-exactly** (k17 5d4106a5 / k18 0efa02ca /
  k19 eb147098 / k20 a6dfdd15 / k21 30db3ff3 / k22 f8691176 / k23
  18c12d75 / k24 f2db44e2 / k25 887ba409 / k26 b5ed6863 / k27 7a457795 /
  k28 cc2e24be / k29 ddb09867 / k30 2b6031d6 / k31 6c68bb53 / k32
  27064e3a / k33 18ae9db2 / k34 6fab65dc / k35 d326c729 / k36 86c87f57 /
  k37 f6535c2d / k38 ee8f01a7 / k39 47b17ff0 / k40 4abc60ee) and k41
  SCEN c49c0eb1... (6,949 rows) byte-identical.
- the published hypothetical WIN rows k42..k80 (k42..k45 verbatim from
  the published reescalation scratch logs, k46..k80 constructed as
  `s5verdict,<lo>,<hi>,5,1,<gate-nodes>` from the published lane-log
  measurements) then reproduce the published chain-end serialization
  pins EXACTLY on this host: **all 31 pins reproduced byte-exactly**
  (k50 4b8af76b / k51 bc2da539 / k52 16318bd3 / k53 c7f90498 / k54
  8419b6b5 / k55 91b2bc3a / k56 1885680f / k57 cdbac394 / k58 79971174 /
  k59 eeedd47f / k60 99534435 / k61 b9e8f01b / k62 909e9149 / k63
  03ba1ce8 / k64 fd840327 / k65 9f06f4f8 / k66 fe933ba1 / k67 3b8b7468 /
  k68 4b226b01 / k69 d3181d36 / k70 3d6eea35 / k71 4f2e3155 / k72
  237310c6 / k73 5f326b68 / k74 fd96d6bb / k75 fa366389 / k76 96597542 /
  k77 a22c2b47 / k78 97a75fbc / k79 d49f6f89 / k80 0095b862, 6,988 rows)
  - 56 published pins in total reproduced byte-exactly (cross-host
  serialization consistency PASS).

## Offline measurer (calibrated, owner-pending)

Reimplemented from the frozen graph 54f9c364... (raw fetch sha-verified):
owner union = s4_cost membership (NOT mask containment - the
nineteenth-host lesson); the known-verdict filter = merged-chain cache
rows UNION the frozen update8 receipt verdicts (b658290a... -
the twentieth-host rem definition that was missing from the naive
cache-only filter); rem = cost children with verdict None, includes the
measured key itself (before = len(rem), after = len(rem)-1); direct
frame = mask-contained cost child (combined 121-bit mask containment,
Python int keeps the >2^53 mask literals exact). Calibrated against the
published k73 step (union [5343, 5371, 5378, 29206]; 5343 15/1, 5371
108/65, 5378 111/66, 29206 109/57) AND all seven published k74..k80
unions/frames: every frame agrees with the published twenty-fifth-host
deltas (5343 through 8/0 at k80, 5354/5379/25116, 5373/14204,
5350/5401/27834, 5355/5400/28314, 5368/5384/20313, 5375/8861,
5351/5397/27898 - full-frame calibration PASS, first host to calibrate
the measurer on the k74..k80 block in addition to the k68/k73 steps).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN + hypothetical WIN rows k42..k84
(owner-pending). Measured with the calibrated offline measurer.

- **k81 owner union = [5343, 5356, 5396, 28370]**. class 5356: cost 102
  -> 101, direct 54 -> 54 non-drop. class 5396: cost 107 -> 106, direct
  74 -> 74 non-drop. class 28370: cost 116 -> 115, direct 59 -> 58 (k81
  direct). **class 5343: cost 7 -> 6, direct 0 -> 0 non-drop - the
  FORTIETH consecutive hypothetical class-5343 WIN (k42..k81)**.
- **k82 owner union = [5343, 5360, 5395, 28769]**. class 5360: cost 105
  -> 104, direct 57 -> 57 non-drop. class 5395: cost 105 -> 104, direct
  73 -> 73 non-drop. class 28769: cost 107 -> 106, direct 56 -> 55 (k82
  direct). **class 5343: cost 6 -> 5 - FORTY-FIRST consecutive**.
- **k83 owner union = [5343, 5364, 5394, 29103]**. class 5364: cost 110
  -> 109, direct 63 -> 63 non-drop. class 5394: cost 109 -> 108, direct
  69 -> 69 non-drop. class 29103: cost 114 -> 113, direct 58 -> 57 (k83
  direct). **class 5343: cost 5 -> 4 - FORTY-SECOND consecutive**.
- **k84 owner union = [5343, 5369, 5382, 23901]**. class 5369: cost 104
  -> 103, direct 58 -> 58 non-drop. class 5382: cost 110 -> 109, direct
  64 -> 64 non-drop. class 23901: cost 113 -> 112, direct 57 -> 56 (k84
  direct). **class 5343: cost 4 -> 3 - FORTY-THIRD consecutive
  (k42..k84), all owner-pending**. Hypothetical k84-end cache
  c46c3d3e... (6,992 rows).

## Hypothetical chain-end refresh run at k84-end (owner-pending; NOT adopted)

Three-region clone (docstring / CACHE path / expected cache sha only) of
the published k22 refresh script f306885e..., pointed at the
hypothetical k84-end cache c46c3d3e... (6,992 rows), all five planning
inputs sha-verified (dependency graph 54f9c364... / update8 b658290a... /
board 954d3a10... / policy 78655e94... / quarantine 81d23160...). Two
runs, all four outputs byte-identical between the runs: closure-classes
463f44c6..., per-root-coverage f4480ecd..., probe-worklist d4821966...
(64,141 data rows), refresh-summary 2e0db9f4... .

**Cross-host validation first**: the same clone pointed at the
reconstructed hypothetical k78-end cache 97a75fbc... reproduced the
published twenty-fifth-host k78-end refresh outputs byte-exactly
(closure fef90b60... / per-root d7f454a5... / worklist 805c2828...,
64,150 data rows; summary differs only in host-relative pin paths as
disclosed by the eighteenth/nineteenth-host precedent).

Predicted bookkeeping (owner-pending what-if): census unknown 34,227 ->
34,210 / excluded_now 293 -> 310 / free_now 39 / excluded 390; closure
ladder 795 unchanged; **5343 rank-1 unknown_now 3** (independent
cross-check: matches the offline measurer's k84-end class-5343 cost 3);
frozen update8 resolved 372 -> 378 (remaining_now 31,275 unchanged,
groups_free_now 131 unchanged); joint greedy 41,198 -> 40,943;
group_best_options_nonfree 2,070 unchanged; worklist 64,150 -> 64,141.

Hypothetical next candidates pinned by the k84-end refresh worklist:
k85 = s5 199737 `1152921504606851072:4228` legal 93 (membership 3),
k86 = s5 199738 `1152921504606855168:4228` legal 95, k87 = s5 199739
`1152921504606863360:4228` legal 95, then the first rank-2 (class
13342) rows s5 209134 / 311233 / 403418 / 420603. The 4228-block rows
continue to head the worklist; the k33-hi=4228-style budget-cutoff
risk seen at k80/k83 remains live for this block (k83 needed 30M).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343 and all
others): UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. The
WIN rows must NOT be folded into SCEN candidates before the chain
owner's WIN-stop ruling; the hypothetical refresh numbers above are
what-if measurements of that mechanism, not coverage claims. A 15M
result 0 is a budget cutoff and not any verdict (k83's 15M pass).

## Reproducibility

Gate invocation `--exact-replay=<csv>` with `--exact-replay-budget=<N>`
and `--n=11 --memo=22 --only=5 --exact-order=count`. Working tree
/home/user/lane86/ may be lost to env reset; every pin needed to
rebuild this session is in the published logs and this one (zig 0.13.0
d45312e6, trio 154f3b7a at cpp/solvers, runner 9e483210, third
08ea958f, k18 calibration input 40a6aa78 / stdout 04975a19, k16 head
a0aeb868, the k17..k41 rows in the published adoption/premeasure logs,
the k42..k80 gate-nodes in the published lane logs, the five refresh
planning inputs as pinned above, refresh script f306885e).

---
id: K2613
title: "スラブ走査 (4e8,1e9] 完走: 奇数帯 minM 20 分母の新規全称確定（135=807,596,101・141=527,702,765・143=441,887,065・145=744,115,177・147=681,507,125・149=511,266,925・151=444,215,525・155=654,281,329・157=432,767,725・159=853,684,325・161=688,800,025・163=542,213,725・167=631,959,445・169=835,247,065・173=527,620,925・179=846,523,925・181=901,433,585・191=592,197,125・197=732,355,325・199=883,659,725）+ 11 分母は minM>1e9 と認証（153,165,171,175,177,183,185,187,189,193,195）+ visitedF=71,838,469 が独立実装再計数（countF.js）と完全一致 + 151/161/191/199 の minM は先行レーンの witness M と一致"
kind: proposition
status: proved
topics:
- minM
- first-appearance
- odd-band
- number-theory
- verification
aliases:
- slab FIRSTHIT F-scan (4e8,1e9] completed (2 processes, 16 targets each, 2049s/2065s): by the K2609 corollary (minM-side F-exhaustiveness at odd q0) every minM determination is universal; 20 new odd-band denominators determined, 11 certified minM > 1e9, extending the odd-band table to 39/50 denominators with universal minM
- cross-checks: (1) visitedF=71,838,469 and visitedProc=14,093,940 identical across the two independent scan processes; (2) countF.js, a from-scratch count-only DFS over the same corn cache written independently of scan4q.js, reproduces both numbers EXACTLY (oddF_le_hi=71,838,469, slabProcessed=14,093,940), and counts 42,447,670 new odd F members in (4e8,1e9] matching the x/sqrt(log x) asymptotic estimate 42.4M; (3) anchor 112 in-slab bestNcut5=301 >= first(112)=142 (no contradiction with the published universal value; in-slab minM for 112 is 400,877,425); (4) subrange rerun [4e8,4.5e8] x2 byte-identical and reproduces 143/157 minM and best values exactly (determinism + reproduction)
- minM(151)=444,215,525 = 0015z 3rd-round winner M, minM(161)=688,800,025 = 0015z 4th-round witness M, minM(191)=592,197,125 and minM(199)=883,659,725 = K2609 winner M's: the first-appearing circles of all four ARE the published first-witness circles
- 15 denominators get their FIRST-EVER first upper bounds (sqMin was null): 135<=406, 141<=318, 143<=287, 145<=342, 147<=354, 149<=282, 155<=311, 157<=237, 159<=360, 163<=250, 169<=339, 173<=242, 179<=262, 181<=306, 197<=260; and 3 known bounds improve: 161<=323 (from sqMin 327), 167<=270 (from 343), 151<=280=first
relations:
- type: depends_on
  target: K2609
  note: 奇数 q0 での minM の族 F 制限（K2560(ii) minM 側帰着）がスラブ走査の minM 全称確定の理論的基礎
- type: extends
  target: K2607
  note: first(151)=280 の winner M=444,215,525 が minM(151) と一致（0015z 第 3 弾 witness が初出円そのもの）
- type: related
  target: K2603
  note: sqMin 上界（151:375・161:327・167:343）をすべて更新・sqMin null の 15 分母に初上界
artifacts:
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/slabT1-1e9.json
  role: proof
  note: スラブ走査 T1（135..169 奇数 16 分母・visitedF=71,838,469・2049s）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/slabT2-1e9.json
  role: proof
  note: スラブ走査 T2（171..199 奇数 15 分母+アンカー 112・visitedF 完全一致・2065.4s）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/odd-band-table-1e9.json
  role: proof
  note: part1+スラブ完全マージの奇数帯 minM 表（39/50 確定・11 は gt-1e9）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/countF-1e9.log
  role: verifier
  note: countF.js 独立実装再計数（visitedF/visitedProc 完全一致・新規 42,447,670 要素）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/determ-r0.json
  role: verifier
  note: 部分範囲 [4e8,4.5e8] 再実行 1（143/157 の minM・best 完全再現）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/determ-r1.json
  role: verifier
  note: 部分範囲再実行 2（byte-identical・決定性）
---

# スラブ走査 (4e8,1e9] 完走 — 奇数帯 minM 20 分母の新規全称確定

## 命題

FIRSTHIT 族 F 走査を (4e8,1e9] に延長し（2 プロセス独立実行・
T1: 135..169 奇数 16 分母・T2: 171..199 奇数 15 分母+アンカー 112）、
奇数帯 q0∈[101,199] のうち 20 分母の minM を新規に全称確定した:

| q0 | minM | q0 | minM |
|---|---|---|---|
| 135 | 807,596,101 | 159 | 853,684,325 |
| 141 | 527,702,765 | 161 | 688,800,025 |
| 143 | 441,887,065 | 163 | 542,213,725 |
| 145 | 744,115,177 | 167 | 631,959,445 |
| 147 | 681,507,125 | 169 | 835,247,065 |
| 149 | 511,266,925 | 173 | 527,620,925 |
| 151 | 444,215,525 | 179 | 846,523,925 |
| 155 | 654,281,329 | 181 | 901,433,585 |
| 157 | 432,767,725 | 191 | 592,197,125 |
| 197 | 732,355,325 | 199 | 883,659,725 |

残る 11 分母 {153,165,171,175,177,183,185,187,189,193,195} は
**minM > 1e9 と認証**（F 走査の網羅性により全称）。奇数帯 minM 確定
分母は 19（part1）+20（スラブ）= **39/50**。

## 証明の構造

1. **網羅性**: 奇数 q0 での minM の族 F 制限（K2609 の系・K2560(ii)
   の minM 側帰着）により、F={2^s·m: s∈{0,1}, m の奇素因数はすべて
   ≡1 mod 4} の走査が minM に網羅的。part1 [1,4e8] とスラブ (4e8,1e9]
   の併合で F∩[1,1e9] を過不足なく走査（スラブの inRange は
   m∈[2e8,1e9] をカバーし 2m 変体の抜けなし）。
2. **minprod=5 枝刈り**: 単位軌道補題（原始 ≥5 点類は 4 つの単位像を
   持つ→r2=4·prod≥20→prod≥5）により prod<5 の M のスキップは正当。
3. **minM 確定の全称性**: 各分母で初めて原始 ≥5 点類を持つ M が
   minM であり、それより小さい F 要素には該当類がないことが
   列挙により全称確定される。

## 検証電池（すべて PASS）

- **2 プロセス独立実行の完全一致**: visitedF=71,838,469・
  visitedProc=14,093,940 が T1/T2 で完全一致。
- **独立実装再計数**: countF.js（scan4q.js とコード非共有・
  カウントのみの from-scratch DFS）が両値を完全再現
  （oddF_le_hi=71,838,469・slabProcessed=14,093,940）。
  新規要素数 42,447,670 は漸近式 C·x/√(ln x) による推定 42.4M と一致。
- **アンカー 112**: スラブ内 bestNcut5=301 ≥ first(112)=142
  （出版全称値と矛盾なし・機械エラー検出なし）。
  スラブ内 112 の最小 M は 400,877,425。
- **部分範囲再実行 ×2**: [4e8,4.5e8]・targets 143,157 が
  byte-identical（決定性）かつ T1 全範囲の minM・best を完全再現
  （143: 441,887,065/287・157: 432,767,725/237@444,215,525）。
- **先行レーン witness との一致**: minM(151)=444,215,525
  （0015z 第 3 弾 winner M）・minM(161)=688,800,025（0015z 第 4弾
  witness M）・minM(191)=592,197,125・minM(199)=883,659,725
  （K2609 winner M）がすべて独立の出版値と一致。

## first 上界の更新

- **初上界 15 分母**（K2603 sqMin は null）: 135≤406・141≤318・
  143≤287・145≤342・147≤354・149≤282・155≤311・157≤237・159≤360・
  163≤250・169≤339・173≤242・179≤262・181≤306・197≤260。
- **既存上界の更新**: 161≤323（sqMin 327 から）・167≤270（343 から）。
  151≤280（=first・375 から）。

## エピステミック状態

- minM 値はすべて全称（F 網羅走査）。first 上界は明示 witness による
  認証値。first の正確な値は本項では確定しない。
- 11 分母の minM>1e9 認証も全称。次段階は corn 2e9 延長+
  スラブ2 (1e9,2e9]（11 分母の埋め込み）。
- 11×11 空盤は UNKNOWN 不変。check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

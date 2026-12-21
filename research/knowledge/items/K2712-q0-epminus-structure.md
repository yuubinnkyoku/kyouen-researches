---
id: K2712
title: "有限計算 Q0-STRUCT (ep− q0-subset の完全構造分解) [COMPUTED]: k=6..10 (s=10..18) の ep− 窓内有理 spot 11 個で box = box_q0 = +g2+g_{2K} を与える 5 点部分集合 (q0-subset) を全列挙し、index 構造を分類。q0-subset は (1) 両極を含むものは 0 個、(2) 各極 2·C(K−2,2)+1 個の P± 族 (rung-1 の H 対応ペア + 中間 1 点/2 点と rung-K 点の符号一致パターン)、(3) 4·C(K−2,3) 個の無極族 (rung multiset {1,1,a,b,K} と {1,a,b,c,K}・各 group ちょうど 4 個 = H 向き 2 × x 符号 2 の剛パターン) に完全分解され、index タプルは窓内で spot に依存せず完全同一。計数は Pascal 恒等式で 2·(2·C(K−2,2)+1) + 4·C(K−2,3) = 4·C(K−2,2)+4·C(K−2,3)+2 = 4·C(K−1,3)+2 = 4·C(s/2,3)+2 となり、K2709/K2710 の観測則 (42/82/142/226/338) を構造の帰結として再導出。則の「4」は各 group の符号パターン数、「+2」は両極の type-C (rung-1 ペア + rung-K 両点) と判明。q0-STRUCT 全称予想 (全偶数 s≥10 でこの 3 族分解が成立) を提示。窓外では構造は下側で切断・上側 (K=8 t=9.25) では存続。独立実装 xcheck・決定性 2 回 byte 一致"
kind: computation
status: computed
aliases: []
topics:
- q0-family
- k-ladder
- rank-structure
- subset-structure
- rational-spot
- combinatorial-identity
relations:
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− = +g2+g_{2K}) は定理 QG から適用。q0-subset の定義と窓 (t∈(cot(π/(2s)),cot(π/(2s+1)))) に使用
- type: depends_on
  target: K2701
  note: 原子座標系 (f/g 原子・model_points の rung 構造) の有限実証。q0-subset の列挙は BigInt 完全列挙
- type: extends
  target: K2709
  note: K2709 が発見した q0count(ep−) = 4·C(s/2,3)+2 則の構造説明。計数が 3 族分解 + Pascal 恒等式の帰結として導出される
- type: extends
  target: K2710
  note: K2710 の純予測的中 (338) を受けて構造分析を実施。k=10 の分解 (poleOne 114 = 2·57・poleNone 224 = 4·56) も同一構造
- type: related
  target: K2711
  note: 並走セッションの手証明 (GEN-EPM-COND T1–T7・ep− 窓内形式分類の単調性機構)。q0-STRUCT 予想の (i) box 恒等性は同型の手法で証明可能な見込み
- type: related
  target: K2693
  note: k=5 (s=8) anchor。q0count 18 = 4·C(4,3)+2 は K=5 では C(K−2,3) = C(3,3) = 1・C(K−2,2) = C(3,2) = 3 から 4·1+4·3+2 = 18 (本分解の k=5 外挿と整合)
artifacts:
- path: research/experiments/q0struct-0830z-20261220/q0struct.js
  role: verification-script
  note: k=6..10 各 1 spot の初回構造分解 (pole 使用・rung multiset group 化)
- path: research/experiments/q0struct-0830z-20261220/q0struct2.js
  role: verification-script
  note: k=6..10 × 3 spot (計 15 spot・窓内 11) の分解検証 + poleOne 符号シグネチャ全列挙 + group 完全一致チェック
- path: research/experiments/q0struct-0830z-20261220/xcheck-struct.js
  role: verification-script
  note: 独立実装 (再帰組合列挙 + box5) による K=10 spot 23/2 の完全再計算・index タプル一致
- path: research/experiments/q0struct-0830z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (s12〜s18 kit と verbatim・同一 sha256)
- path: research/experiments/q0struct-0830z-20261220/outputs/q0struct1.json
  role: verification-output
  note: 初回分解 (k=6..10・poleOne index タプル全件・rung group sizes)
- path: research/experiments/q0struct-0830z-20261220/outputs/q0struct2.json
  role: verification-output
  note: 15 spot の検証 (窓内 11 で全項目 OK・シグネチャ辞書・窓外の切断観測)
- path: research/experiments/q0struct-0830z-20261220/outputs/xcheck-struct.json
  role: verification-output
  note: allOK true・poleOne タプル完全一致
- path: research/experiments/q0struct-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: 2 回実行 byte 一致 (sha256 9cacca3b…)
- path: research/experiments/q0struct-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/q0struct-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 有限計算 Q0-STRUCT (ep− q0-subset の完全構造分解) [COMPUTED]

## 主張の範囲

k = 6..10 (s = 2K−2 = 10..18)。各 k の ep− 窓
(t ∈ (cot(π/(2s)), cot(π/(2s+1)))) の有理 spot 計 15 個
(窓内 11・窓外 4) で C(4K+2,5) を BigInt 完全列挙し、
box = box_q0 = +g2+g_{2K} を与える 5-subset (q0-subset) の
index 構造を全件分類した**有限計算** ([COMPUTED])。
全称主張は q0-STRUCT 予想として別途提示 (未証明)。

## 発見した構造

点配置: P± = (0, ±R0) (極)、rung r の 4 点 (±x_r, ±H_r)。
q0-subset は次の 3 族に完全分解される (窓内 11 spot すべてで
検証項目全 OK・index タプルは spot 間で完全同一):

1. **poleBoth = 0**: 両極を含む q0-subset は存在しない。
2. **P± 族** (各極 2·C(K−2,2)+1 個): 極 + rung-1 の H 対応ペア
   {(x1,±H1), (−x1,±H1)} (極が P+ なら +H 側) + 以下のいずれか:
   - type A/B: 中間 1 点 (rung a ∈ 2..K−2、極と逆 H 側) +
     rung-K の 1 点 (x 符号が中間点と一致): 2(K−3) 個
   - type C: rung-K の両点 (逆 H 側): 1 個
   - type D/E: 中間 2 点 (rungs a<b、x 符号そろえ逆 H 側) +
     rung-K の 1 点 (x 符号一致): 2·C(K−3,2) 個
3. **無極族** (4·C(K−2,3) 個): rung multiset は
   {1,1,a,b,K} (2 ≤ a < b ≤ K−2) または {1,a,b,c,K}
   (2 ≤ a < b < c ≤ K−2)。各 group は**ちょうど 4 個**:
   {1,1,a,b,K} は rung-1 ペア (両 +H or 両 −H) + 中間 2 点
   (x 符号一致) + rung-K 点 (逆 H・x 符号一致)、
   {1,a,b,c,K} は rung-1 の 1 点 + 中間 3 点 (x 符号が rung-1 点と
   逆で一致) + rung-K 点 (逆 H・x 符号は rung-1 点と一致)。
   H 向き 2 × x 符号 2 = 4。
   group 数 = C(K−3,2) + C(K−3,3) = C(K−2,3)。

## 計数恒等式 (Pascal 2 段)

```
q0count(ep−) = 2·(2·C(K−2,2)+1) + 4·C(K−2,3)
             = 4·C(K−2,2) + 4·C(K−2,3) + 2
             = 4·C(K−1,3) + 2        (Pascal: C(n,2)+C(n,3) = C(n+1,3))
             = 4·C(s/2,3) + 2         (s = 2K−2)
```

k=6..10 で 42/82/142/226/338 を再導出 (K2709/K2710 の観測と完全一致)。
**則の「4」= 各 group の剛な符号パターン数、「+2」= 両極の type-C**
(rung-1 ペア + rung-K 両点) と判明。多項式 fit では説明できなかった
組み合わせ則の由来が構造で確定した。

## q0-STRUCT 予想 [CONJECTURED]

全偶数 s ≥ 10 の ep− 窓で (1)(2)(3) の 3 族分解が成立する:
(i) 各族 member の box は窓内で恒等的に g2+g_{2K}
(単調性機構で証明可能な見込み)、
(ii) 他の 5-subset は box = g2+g_{2K} を取らない。
(i)+(ii) が証明されれば **q0count(ep−) = 4·C(s/2,3)+2 は全称定理**になる。
(i) は K2711 (GEN-EPM-COND T1–T7) と同型の端点閉形式 + 単調性界で
攻められる見込み。(ii) は列挙の補題化 (U/V 座標の界の組合せ論) が必要。

## 窓外の観測 (副次的・[OBSERVED])

- 窓の下側 (t < cot(π/(2s))) で構造は**切断**される
  (K=10, t=11: 338 → 224。type F group ({1,1,a,b,K}) と
  poleOne type A/B/C が欠落し {1,a,b,c,K} group 35 個 + type D/E が残る)。
- K=8, t=9.25 (窓上端 9.1948 の直上) では**全構造が存続** (142)。
  構造の上側境界は窓上端より上にある。

## 交叉検査・決定性

- xcheck-struct.js (独立実装: 再帰組合列挙 + model.js box5):
  K=10 spot 23/2 で total 338・poleOne 114 (per pole 57)・poleNone 224・
  group 56・全 group size 4・poleOne の index タプル完全一致・allOK true。
- 決定性: q0struct2.js (15 spot) 2 回実行で byte 一致
  (sha256 9cacca3b…)。

## 限界

- [COMPUTED]: k=6..10 の有限 spot による検証。q0-STRUCT は予想であり、
  (i)(ii) の証明は今後の課題 (証明レーン向け)。
- 窓内 11 spot は B 有理点に限定。実無理 spot での検証は
  formscan/certify 側の既存機構に接続される。
- q0count(ep+) = 2 の構造説明 (どの 2 subset か・なぜ 2 で不変か) は
  次の課題 (ep+ 側の pin +f_{2K}+g_{2K} に対応する分解)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/q0struct-0830z-20261220/`
  (q0struct.js + q0struct2.js + xcheck-struct.js + model.js +
  outputs/*.json + README + MANIFEST)。

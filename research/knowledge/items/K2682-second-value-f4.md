---
id: K2682
title: "定理 第2値法則: family spot (k = s/2+1, s 偶数 >= 6) で D の第 2 値 (box > D(T) を達成する最小 box) は min{minV, F4box} に等しい [COMPUTED 581 spot]。F4 族 (K2680 観察の 5 点集合 {X@rF, X@p1, X@p2, X@p3, Y@p1}) の box の閉形式は ep > 0 で M·2sin2φ·g̃(2φ−e)、ep < 0 で M·2sin(3φ+e)·g̃(φ) [PROVED]。ep < 0 では F4box > minV が厳密に成立 [PROVED]。ep > 0 では F4box < minV ⟺ e/φ > τ_s という閾値則が成立し、τ_s は h(φ) = sin2φ·g̃(2φ−e) − sin(2φ+e) の分岐 (π/(2s), π/(2s−1)) 上の唯一根 [COMPUTED s=6..200]。s = 6, 8 は根なし (F4 は minV に勝てない)。τ_s·s は 2π へ収束の様子 (1 次モデル τ_s ≈ 2π/(s+π))。達成集合は F4 のとき σ/ν の 4 変形ちょうど 4 個、minV のとき鏡像 8 個"
kind: computation
status: proved-partial
topics:
- k-ladder
- second-value
- f4-family
- closed-form
- threshold-law
- equality-classification
- beta-coordinate
relations:
- type: extends
  target: K2680
  note: K2680 が [OBSERVED] として記録した「整数族 27/60 spot で F4 族 box = M·2sin2φ·g̃(2φ−e) < minV が第 2 値」観察を、581 spot (有理 B<=30 A<=130 s∈[6,16] の 526 + 整数族 60、重複 5 除く) の全数検証で法則 second = min{minV, F4box} に厳密化。F4 族記述 {Pa@(s/2−2), Pa@p1, Pa@p2, Pa@p3, Pb@p1} は (u,v) 値表記として正しい (idxOf 表記の 3+2 形 {Pa@rF, Pa@p2, Pa@p1, Pb@p1, Pb@p3} と σν 像で同族)。ep<0 分岐の閉形式 M·2sin(3φ+e)·g̃(φ) と閾値則 (e/φ > τ_s) は新規
- type: related
  target: K2681
  note: 同一 2040z セッションの SHARP-core s>=6 緩和の直後に実施。census は K2681 の新ドメイン (有理 B<=30 A<=130) 526 spot を包含し、全行で D = D(T)・minV > D を再確認 (K2681 定理の独立検証にもなっている)
- type: related
  target: K2679
  note: minV 側の達成集合 8 個 (minV 鏡像) は K2679 nearmiss 観察 (box <= 1.02Δ が 12 個 = 4 等号 + 8 minV) の第 2 値側での特定と一致。法則 LAW (minV = 2M sin(2φ+e)) は命題 C の証明に使用
- type: related
  target: K2678
  note: minV = 2h_{p3} (TOP3) と V-EXCL により family spot では D = D(T) < minV < 残り全 box という順序の第 2 段目が本法則で埋まった
- type: related
  target: K2683
  note: 第 2 値法則 second = min{minV, F4box} の s >= 6 境界が最適であることが K2683 (2135z) で確認された (s ∈ {2,4} では F4 族が存在せず、第 2 値は s=2・s=4 ep>0 で D(T) 値、s=4 ep<0 で minV。minV 値が達成されない初の実例)

artifacts:
- path: research/experiments/second-value-2130z-20261219/proof.md
  role: proof
  note: 結果 (§0)、表記と F4 族の idxOf/(u,v) 両表記の同定性 (§2)、閉形式の手証明 (span 恒等式 g̃(x)−f̃(y) = 2sin((x+y)/2)·f̃((x−y)/2)、§3)、命題 C (ep<0 ⟹ F4box > minV、§4)、閾値則と 1 次漸近 (§5)、機械検証 (§6)、残課題 (§7)、制約 (§8)。[PROVED]/[COMPUTED]/[OBSERVED] ラベル分離
- path: research/experiments/second-value-2130z-20261219/scripts/second_value.js
  role: verifier
  note: 3 モード (census/crosscheck/threshold)。census は 581 spot の BigInt 厳密全列挙 (窓 box < 2·minV)、crosscheck は閾値則との整合、threshold は τ_s bisection (s=6..200 偶数) と h の 200 点単調グリッド。model.js は 1930z kit verbatim (sha256 0819e248...)
- path: research/experiments/second-value-2130z-20261219/outputs/census.json
  role: data
  note: 581 行。各行 D・DT・minV・F4box・second・secondCount・達成集合・formulaMatch。allSecondEqPred = true、nSecondIsMinV = 533、nSecondIsF4 = 48 (すべて ep>0)、nF4ltMinV_eneg = 0、allF4second_achieversAre4variants = true、allMinVsecond_count8 = true
- path: research/experiments/second-value-2130z-20261219/outputs/threshold.json
  role: data
  note: τ_s 表 (s=6..200 偶数、s=6,8 は根なし)。τ_10 = 0.4606、τ_12 = 0.3966、τ_14 = 0.3495、τ_16 = 0.3130、τ_24 = 0.2221、τ_30 = 0.1828、τ_100 = 0.06006、τ_200 = 0.03070 (τ_s·s = 6.1401)
---

## 内容

K2680 が整数族 60 spot で観察した「第 2 値 = min{minV, F4 族 box}」
(K2680 §7 観察 3) を、s 偶数 >= 6 の 581 spot で全数検証した。
さらに F4 族 box の閉形式を両 eps 分岐で手証明し、ep > 0 では
F4 が minV を下回る条件が e/φ > τ_s という単一の閾値で書ける
ことを確定した。

### 定理 A (第 2 値の法則) [COMPUTED]

581 spot すべてで second(D) = min{minV, F4box}
(second = box > D(T) を達成する最小 box 値、探索窓 box < 2·minV)。
達成集合は F4 のとき σ/ν の 4 変形ちょうど 4 個、
minV のとき鏡像 8 個。F4box < minV となるのは 48 spot で
すべて ep > 0。ep < 0 の 280 spot ではすべて second = minV。

### 定理 B (F4 族の閉形式) [PROVED]

span 恒等式 g̃(x) − f̃(y) = 2sin((x+y)/2)·f̃((x−y)/2) から

- ep > 0: F4box = M·2sin2φ·g̃(2φ−e) (v-span、K2680 記述と同一)
- ep < 0: F4box = M·2sin(3φ+e)·g̃(φ) (v-span、新規)

581/581 で formulaMatch <= 1e-12。

### 命題 C [PROVED]

ep < 0 ⟹ F4box > minV 厳密
(F4box/minV = g̃(φ)·cos((s−3)φ)/cos((s−2)φ) > 1)。

### 定理 D (閾値則) [COMPUTED]

ep > 0 で F4box < minV ⟺ e/φ > τ_s。τ_s は
h(φ) = sin2φ·g̃(2φ−e) − sin(2φ+e) の分岐 (π/(2s), π/(2s−1))
上の唯一根 (200 点グリッドで h 単調減少)。s = 6, 8 は根なし。
τ_s·s は s=10 で 4.606 から s=200 で 6.1401 へ単調増加、
2π = 6.2832 へ収束の様子。1 次モデル τ_s ≈ 2π/(s+π)。
581 spot 全行で second = F4 ⟺ (ep > 0 ∧ e/φ > τ_s)。

### K2680 観察の確定

K2680 の F4 族記述 {Pa@(s/2−2), Pa@p1, Pa@p2, Pa@p3, Pb@p1}
は (u,v) 値表記 (Pa@r = (f̃_r, g̃_r)) として正しく、
model_points idxOf 表記 (ep > 0 で {Pa@rF, Pa@p2, Pa@p1, Pb@p1,
Pb@p3}、3+2 形) とは rung の ε 符号ごとに異なる写像で結ばれる
同族 (σν 像、t = 15 で達成 4 集合と byte 一致)。
1930z 整数族の F4 spot 27 個は ep > 0 ∧ e/φ > τ_s で完全に説明される。

## 残課題

- second = min{minV, F4box} の全称証明 (F4 以外の 5 点集合が
  min{minV, F4box} を下回らないことの等号強制解析、C5b 型)。
  本項目は 581 spot の [COMPUTED] 支持。
- τ_s·s → 2π の厳密な漸近 (h 展開の均一誤差評価)。
- s ∈ {2,4} への拡張 (K2681 s24probe で D != D(T) が判明済み)。

詳細は kit `research/experiments/second-value-2130z-20261219/`
(proof.md に手証明全文・ラベル分離、README.md にモード表と再現コマンド、
MANIFEST-sha256.txt に全ファイルハッシュ)。

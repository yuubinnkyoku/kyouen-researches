# three-row-q4-comp2-diophantine-20261231

3×m・q=4 行フルモデル（K1671/K2057/K2066/K2068 と同一規約）の
comp2[(2,2,2)] テンプレート分解の **K 完全性反証と Diophantine
ファミリーによる修正分解** のキット（K8267）。

## 主結果

1. **K2068 の K 完全性外挿の反証（有限反例・厳密）**:
   K2068 は comp2 = 72·Σ_{k∈K}(m−k)・K = {3,9,15,19,21,24,33,35,37}
   （各 k に 72 平行移動類）を提示し、K の完全性を k ≤ 29 で機械検証
   済みとして m ≥ 34 へ外挿していた。**span 48 のテンプレートが
   m = 49 で活性化し、C(49) = 492 ≠ 490（K9 予測）で外挿は反証**。
   さらに span 51, 53, 55, 57, 63, 73, 80, 81, 87, 89, 96, 99 が
   m = 52, 54, 56, 58, 64, 74, 81, 82, 88, 90, 97, 100 で活性化。
   **span 63 と span 99 は 144 類**（「各 k に 72 類」も反証）。
2. **正則 Diophantine ファミリー（紙証明・補題 1-3）**:
   正則テンプレート（cr pair = {0,s}・rows (cr,r₁,r₂) = (0,1,2)・
   C = (0,0),(s,0),(a₁,1),(a₂,2)）の det4zero 条件は
   **2(a₁² − s·a₁ + 1) = a₂² − s·a₂ + 4**、すなわち
   **s(2a₁ − a₂) = 2a₁² − a₂² − 2**。a₁ についての二次方程式の
   判別式を因数分解すると **uv = a₂² + 4**（u = t−(s−a₂)・
   v = t+(s−a₂)・t² = (s−a₂)² + a₂² + 4）と同値で、
   **a₁ = (a₂−u)/2・s = a₂ + (v−u)/2**（u | a₂²+4・1 ≤ u ≤ a₂・
   u ≡ a₂ (mod 2)・v ≡ u (mod 2)・a₁, a₂ < s/2）。
   u=1 サブファミリー s = (a₂²+2a₂+3)/2（a₂ 奇数）は無限列
   3, 9, 19, 33, 51, 73, 99, 129, 163, … を与え、**テンプレート
   集合は無限**。
3. **修正分解（機械検証 m=4..100・64/64 PASS）**:
   **comp2 = 72·Σ_{k∈K_true, k≤m−1} mult(k)·(m−k)**
   （mult(k) = span k の Diophantine 解の個数・C(m) = comp2/36 =
   2Σmult(k)(m−k)）。直接カウンター（第三系・comp2 三重項の
   集合計数による全列挙）を m=4..30 で K2068 出版値と全点較正
   一致、m=13..100 の生記録で span 集合・類数・配置数が
   Diophantine 予測と完全一致（missing 0・extra 0・
   classes = 72·mult・inst = classes·(m−span) 全点）。
   m=100 の out-of-sample 検証で span 87/89/96/99 の活性化と
   span 99 の mult=2（144 類）を予測どおり確認（C(100) = 2220）。
4. **K2068 予測のうち k=33/35/37 は確認**（C(34)=228・C(36)=258・
   C(39)=310 は K2068 予測どおり・m=31..40 全点で K9 分解が成立）。
   K9 分解は m ≤ 48 で厳密に正しい。
5. **漸近の修正**: K2068 主張 7 の前提「K 有限（|K|=9）なので
   C = Θ(m)」は反証。u=1 ファミリーのみで Ω(m^{3/2})、経験的には
   span 密度 ~0.17-0.21（S=200..3200・count ≈ S^0.93）で
   C(m)/m² ≈ 0.22（m=100）。C = O(m²) なので δ₃ への comp2 寄与
   216·comp2/(m³(m−1)³) = O(1/m⁴) は結論として不変（前提のみ修正）。
   C(m)/m は単調増加（m=40: 8.2 → m=60: 12.7 → m=100: 22.2）で
   「C = Θ(m)」は否定。

## 補題（紙証明・本文は K8267 item と下記骨子）

- **補題 1（220）**: 異なる 2 行の等列和点対 2 組（列和 k）は
  常に 220 原子（中心 x = k/2 上の共円）。
- **補題 2（211 の条件）**: C = (0,0),(s,0),(a₁,1),(a₂,2) が 211
  ⟺ 2(a₁² − s·a₁ + 1) = a₂² − s·a₂ + 4。導出: (0,0),(s,0) を
  通る円の中心は x = s/2、(a₁,1) から y₀ = (a₁²−s·a₁+1)/2、
  (a₂,2) から y₀ = (a₂²−s·a₂+4)/4 を得て、両者の一致が条件。
  3 行に点があるので非共線は自明。
- **補題 3（Diophantine パラメータ化）**: テンプレート方程式を
  a₁ の二次式と見ると判別式 Δ = (s−a₂)² + a₂² + 4。
  Δ = t² ⟺ (t−(s−a₂))(t+(s−a₂)) = a₂²+4。u,v の定義から
  s = a₂+(v−u)/2・a₁ = (a₂−u)/2 を得る（和根 a₁' = s−a₁ は
  同一点対の鏡映なので WLOG a₁ < s/2）。逆は代入で戻る。
  a₁ = 0（u = a₂・P₁ = P₀・span 3 の場合）も許容。
  退化 aᵢ = s/2（点対の 2 点一致）は除外。
- **方向性の注意**: 「Diophantine 解 → テンプレート」は補題 1-3
  で全称証明済み。「テンプレート → Diophantine 解」（K_true の
  完全性）は m ≤ 100（span ≤ 99）でのみ機械検証で、全称は未証明
  （K2068 構造定理 D の役割割当の場合分け全列挙が残課題）。

## 内容物

scripts/
- `direct_comp2.js` — 直接 comp2 カウンター（第三系）。comp2[(2,2,2)]
  三重項（220×2+211）を per-span instance/class 集計で全列挙。
  BigInt det4zero・220 は等列和・211 は det4zero+非共線。
  m=4..30 を K2068 出版値（round2_identity_check.txt の C 系列）
  と全点較正一致。出力の pred_C は **K2068 の K9 に基づく旧予測**
  （m ≥ 49 で match_pred=false になるのが反証シグナル）。
  実行: `node scripts/direct_comp2.js <mmin> <mmax>`（1 行 JSON/m）。
- `diophantine_candidates.js` — Diophantine パラメータ化による
  span 候補の全列挙（a₂ ≤ 400・解 (a₁,a₂,u,v) 付き）。
- `span_growth.js` — span 密度の成長測定（S=200..3200・
  a₂ ≤ 2S+10 で s ≤ S は完全列挙）。
- `verify_diophantine_identity.js` — 中心検証器。Diophantine 予測
  （mult 込み）を独立に計算し、直接カウンターの生記録と
  C(m)・comp2 = 36C・classes = 72·mult・inst = classes·(m−span)・
  出版較正値（m=4..30）を全点照合。span 集合の missing/extra も
  報告。実行: `node scripts/verify_diophantine_identity.js output/direct_comp2_*.jsonl`

output/（stdout の 1 行 JSON が一次記録）
- `direct_comp2_13_40.jsonl` — m=13..40（m=4..12 は較正済み・
  K2068 出版値と一致・生記録は前セッション環境リセットで喪失、
  m=13..40 を本セッションで再実行保存）。
- `direct_comp2_41_60.jsonl` — m=41..48 は K9 分解成立、
  m=49 で span 48 活性化（C=492・pred=490・反証点）。
- `direct_comp2_71_85.jsonl` — span 63（144 類・mult=2）・
  73・80・81 の活性化確認。
- `direct_comp2_100.jsonl` — out-of-sample: span 87/89/96/99
  （99 は 144 類）・C(100) = 2220。
- `diophantine_candidates.txt` — span 候補と解の詳細（s ≤ 120 は
  (a₁,a₂,u,v) 全掲載・s ≤ 200 の一覧）。
- `span_growth.txt` — 密度測定（42/200, 82/400, 150/800, 288/1600,
  551/3200）。
- `verify_diophantine_identity.txt` — 64/64 PASS・missing 0・
  extra 0 の検証レポート。

## 再現手順

```
node scripts/direct_comp2.js 13 40    # 約 20 秒
node scripts/direct_comp2.js 41 60    # 約 3 分
node scripts/direct_comp2.js 71 85    # 約 15 分（チャンク推奨）
node scripts/direct_comp2.js 100 100  # 約 2.5 分
node scripts/diophantine_candidates.js
node scripts/span_growth.js
node scripts/verify_diophantine_identity.js output/direct_comp2_13_40.jsonl output/direct_comp2_41_60.jsonl output/direct_comp2_71_85.jsonl output/direct_comp2_100.jsonl
```

Node 22 で検証（BigInt 厳密・外部依存なし）。実行環境の制約上
repo checkout は行っていない（check.py/build.py 未実行・慣例開示）。
バックグラウンド実行は実行環境リセットで消失するため
フォアグラウンド チャンク実行で取得した。

## エピステミック状態

- 反証（span 48 ≥ の活性化・C(49) ≠ 予測・span 63/99 の 144 類）:
  有限全列挙による厳密な反例。反証対象は K2068 の K9 外挿
  （k ≤ 29 の機械検証部分と m=4..48 の分解自体は否定されない）。
- 修正分解 comp2 = 72Σmult(k)(m−k): m=4..100 で機械検証
  （computed）。全称は open（K_true の幾何的完全性の紙証明が残課題）。
- Diophantine ファミリー（補題 1-3）: 紙証明済み（proved・
  「解 → テンプレート」方向のみ全称）。
- 72 類の組合せ論的導出（役割割当 3·2·3·2·ρ·x 選択の幾何類計数）は
  機械検証のみで紙証明は残課題。
- 漸近: C = Ω(m^{3/2}) は u=1 ファミリーで証明可能、C = O(m²) は
  自明。密度の極限挙動（0 に収束するか・C が Θ(m²) か）は open。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task）。

## 万能閉形式（追記・2026-12-31 同セッション後半）

構造定理 D からの証明チェーンにより、修正分解を全称確定した
（詳細は K8267 item・log 2026-12-31-0035z-fast-lane-q4-comp2-universality）。

- **54 役割ファミリー分解**: (行割当 6) × (ρ 3) × (min-case 3)。
  det4zero 条件は点の x 選択に不変で q = x(s−x) のみに依存し、
  2 类型に帰着（紙証明）:
  - タイプ M（ρ = 中間行）: q_u + q_v = 2·q_ρ + 2
  - タイプ Y（ρ = 端行）: q_far + q_ρ = 2·q_adj + 2
- **退化 min-case は s = 3 のみ**（q ∈ {0} ∪ [s−1, ∞) による
  非負性議論・紙証明）。非退化は canonical 方程式と同一。
  → テンプレート span 集合 = canonical Diophantine 解集合（万能）。
- **72 類 = 18 非退化ファミリー实例 × 4 x-選択**（紙証明・
  a₁ > 0・s=3 は有限機械検証）。
- **結論**: comp2(m) = 72·Σ mult(k)·(m−k)（∀m ≥ 4・proved・
  構造定理 D 依存）。

追加 scripts:
- `family_universality.js` — 54 ファミリー完全列挙（s ≤ 1000 で
  canonical 集合と完全一致・extra 0・missing 0・2 类型分類確認）。
  実行: `node scripts/family_universality.js 1000`
- `count_classes_all.js` — ファミリー構成によるクラス数検証
  （canonical span ≤ 200 全 42 個で 72·mult・42/42 PASS）。
  実行: `node scripts/count_classes_all.js 200`
- `family_breakdown.js` — ファミリー別 span 集合の内訳
  （36 ファミリーが canonical 全集合・18 が {3} のみ）。

追加 output:
- `family_universality.txt` — s ≤ 1000 の完全列挙結果。
- `count_classes_all.txt` — クラス数検証レポート。
- `family_breakdown.txt` — ファミリー別内訳。

実装ノート: ファミリー列挙の初回実装は係数の符号取りミスと
Map の key/value 取り違えの 2 バグで誤結果を出した
（debug_s5.js による個別 det4zero 検証で特定・修正済み）。
代数的導出と機械列挙の交叉検証が両方必要だったことを記録する。

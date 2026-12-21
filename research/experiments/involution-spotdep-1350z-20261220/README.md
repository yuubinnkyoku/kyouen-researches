# involution-spotdep-1350z (fast lane s11 1350z task)

K2729 (θ₀-involution 機構) の未解決事項「successor map の k≥16 全列挙検証」
「達成集合の窓内 spot 依存性 (U/V spread flip の窓内発生の有無)」への回答。
達成集合の窓内 spot 不変性を確立し、境界近傍でのみ現れる「汚染」部分集合の
機構を **branch identity + 境界隣接支配区間** として特定した。

## 何がわかったか

1. **達成集合の spot 不変性 [COMPUTED k=8..15]** (inv2 partD): 各窓で
   B≤20 の既約 spot を 5 点サンプル (first/q1/mid/q3/last) し、各点で
   C(4k+2,5) 完全列挙。達成形式集合 (2k²−5 形式) は窓内の全 spot で
   完全に同一 (全 k・全窓で identical)。onlyM/onlyP 7 形式の達成
   部分集合族は純粋 spot 間 (境界から離れた spot 同士) では文字通り
   同一 index の部分集合 (family 関係 equal)、境界最近傍 spot でのみ
   単調に入れ子 (j-sup-i = 外側境界方向への単調増大)。
2. **コア計数 62 は (k, 窓) 非依存の定数**: 6+2+34+4+4+8+4 = 62
   (K2729 successor 計数と同一)。全 k=8..15・両窓の全純粋 spot で 62。
3. **汚染の量子化 [COMPUTED]**: 汚染は常に外側窓境界に最も近い spot
   (ep− は last・ep+ は first) でのみ発生し、計数は量子化ステップで
   増える: +2g{X−2} は 6→10 (+4)・+g{X−4}+g{X} は 34→58 (+24)→98 (+40)。
   窓全体の合計は 62→86 (+24)→130 (+68)。k=11 ep− など境界近傍の
   既約 spot が疎な場合は 5 点サンプルでは検出されない (汚染部分集合の
   支配区間がサンプル spot を含まないだけ・機構は不変)。
4. **successor map の k=16..22 延長 [COMPUTED]** (inv2 partE): K2729 の
   S1–S9 を k=16..22 の 7 点で部分集合レベル全列挙検証。全点で
   onlyOk=true・linksOk=true・計数 6/2/34/4/4/4+4/2 保存・successor
   対応は rung 記法で k 普遍 (K2729 open ① を k=22 まで解決)。
5. **汚染機構 = branch identity + 境界隣接支配 [COMPUTED k=8..15 両窓]**
   (inv3): mid spot (純粋) と外側境界最近傍 spot で記録した達成部分集合
   (合計 16 (k,窓) で最大 130/窓・全て raw BigInt 完全列挙で記録) を
   θ の正規化 trig 表現で分類した結果:
   - **全達成部分集合が branch identity**: su(θ) = formTrig(θ) または
     sv(θ) = formTrig(θ) が θ の恒等式として成立 (u-identity / v-identity)。
   - **二重独立検証で 0 不一致**: (a) 厳密検査 = 恒等式 branch の符号付き
     原子表現 (mid spot の raw BigInt argmax/argmin から決定) と形式の
     符号付き原子表現を √2 スケール整数 Fourier 係数ベクトル
     (周波数 → (sin, cos)) として比較・完全一致 (浮動小数点なし)。
     (b) grid 検査 = 1201 点一様格子で max|su−fv|, max|sv−fv| < 1e−9。
     全部分集合で (a)=(b) (gridExactMismatch = 0)。argmax/argmin の
     tie も 0。
   - **コア部分集合**: 恒等式 branch が窓全域で max(su,sv) を支配
     (達成区間 = [[0,1]]・全 k・全窓) → 全 spot で達成。
   - **汚染部分集合**: 同じく branch identity だが、恒等式 branch の
     支配区間は外側境界に隣接する真部分区間のみ (ep− は [0,w*] 形・
     ep+ は [w*,1] 形)。k=8 ep− の +g12+g16 では 2 層構造
     (24 個が [0, 0.1933]・40 個が [0, 0.0558])。
   - **spot 整合性**: 記録された全部分集合で box_trig(θ_spot) =
     formTrig(θ_spot) (allSpotOk = true) — 正規化 trig パイプラインと
     raw BigInt 達成の相互検証。
   K2729 open ③ への回答: U/V spread flip は窓内で発生するが、それは
   汚染部分集合の恒等式 branch の支配区間の境界であり、達成形式集合・
   コア達成部分集合には影響しない (spot 不変性は保たれる)。
6. **コア 62 の構成的導出 [COMPUTED k=8..15 両窓]** (inv4): コア達成
   部分集合が次の構成規則で**構成的に**完全列挙できることを検証した:
   (1) 形式の符号付き原子差を実現する恒等式ペア (argmax/argmin 2 点)
   を全ペア走査、(2) 残り 3 点の branch 座標が厳密に窓内範囲内
   (窓内順序一定・K2729 補題より mid spot 判定で十分)、(3) 恒等式
   branch が**開区間**窓全域で支配 (gap > 0) または uv 恒等式
   (両 branch が同一恒等式・gap ≡ 0 の場合は「他 branch も恒等式なら
   達成」の例外条件)。構成的全列挙は raw 全列挙 (achieveLight mid
   spot) と全 16 (k,窓) で完全一致 (constructed = observed = 62・
   全形式一致)。
   - **θ₀ 端点 degeneracy**: コア部分集合の支配 gap は窓の開区間で
     正だが閉端点 θ₀ でちょうど 0 (R 族 degeneracy: θ₀ で
     g{X−2} = '1'・両 branch 同値)。K2729 の θ₀ 値クラスと整合。
     grid 支配判定は両端点を除外 (g = 1..NGRID−1) する必要がある。
   - **構成パターンの k 普遍性 [COMPUTED]** (patnorm.js): 相対 rung
     記法 (R = K − rung・R0 = 窓端点を含む最上位 rung) と X 相対
     形式名に正規化した恒等式ペアパターン (形式・branch・ペア rung・
     pass 数・uv 数) は k=8..15 両窓で完全同一 (ep−・ep+ 各 26 行)。
     cand 数 (範囲内候補 3 点組) は k 依存 (+2g{X−2}: 18 (k=8) →
     32 (k=15)) だが、支配条件が中位 rung の候補を弾くため pass 数
     は不変 → **62 定数性の構成的説明**。
   - **62 の内訳 (uv 重複除去で導出)**: +2g{X−2}: 4+4−2 = 6・
     +g{X−4}+g{X}: 10×4−6 = 34・−f{X−10}+g{X}: 1×4 = 4・
     −f{X−6}+g{X−2}: 1×4 = 4・−f{X−4}+f{X}: 1×4 = 4・
     −f{X−4}+g{X−4}: 4×4−8 = 8・+f{X−4}+g{X−4}: 1×4−2 = 2
     → 合計 62 ✓
7. **汚染部分集合の構成的導出 [COMPUTED k=8..15 両窓・5 spot]** (inv5):
   K2732 の構成規則の条件 3 を「開区間窓全域支配」から **spot 支配** に
   置き換えると、汚染部分集合まで含めた完全な構成的導出になる:
   (1) 恒等式ペア (a,b) が spot s で argmax/argmin (残り 3 点の
   branch 座標が spot s の整数座標で厳密に範囲内) + (2) 恒等式
   branch の spread ≥ 相手 branch の spread **at s (厳密 BigInt 整数
   比較・浮動小数点なし)** または uv 恒等式。この構成列挙が raw
   全列挙と、5 canonical spot (first/q1/mid/q3/last・inv2 partD と
   同一選択) 全てで完全一致 (全 16 (k,窓) × 5 spot × 7 形式 =
   560 検査・全て constructed = observed・集合として完全一致)。
   - **spot レベルでは整数演算だけで完結**: grid も浮動小数点も
     不要 (恒等式ペアの表現一致は式レベル・spot での達成判定は
     BigInt 比較)。窓内達成区間 (grid 分類) との整合も検証
     (全 union 部分集合 × 5 spot で、spot の正規化位置が達成
     区間内にあることと整数達成判定が完全一致、spotPosOk 全 PASS)。
   - **量子化テーブルの構成的導出**: spot ごとの計数は層構造から
     完全に予測される。k=8 ep−: 62,62,62,62,130・ep+:
     130,86,62,62,62・k=13 ep−: 62,62,62,62,66 など
     (境界最近傍 spot がどの層に落ちるかで 66/86/90/130 が決まる)。
   - **層構造 (grid 区間・k=8)**: ep− +g{X−4}+g{X} は
     34 core [0,1] + 24 層 [0,0.193333] + 40 層 [0,0.055833]・
     +2g{X−2} は 6 core + 4 層 [0,0.058333]。ep+ は鏡像
     (+f{X−4}+f{X}: [0.66,1] に 24・[0.763333,1] に 40)。
   - **既存成果との三重相互検証**: (a) inv2 partD の 5 spot 計数
     560/560 一致 (spot 選択も同一)・(b) inv3 の記録区間
     (1576 エントリ・112 (k,窓,形式)) と区間グループ完全一致・
     (c) inv5 内部の整数達成判定 vs grid 区間包含判定完全一致。
   - **決定性**: outputs/inv5-results.json 2 回実行 byte 一致。
8. **汚染層境界 = companion 形式の交差根 [COMPUTED k=8..15 両窓・32 層]**
   (layerlaw): K2733 が導出した層構造 (grid 区間) の各層について、
   境界が**形式レベルの単一交差方程式の根**であることを確立した:
   - 各層の全部分集合は同一の恒等式 branch (形式 F) と同一の
     **companion 形式 C** (非恒等式 branch の符号付き 2 原子 spread
     表現・正準項順で層内完全一様・companionOk 全 32 層) を持つ。
   - 層の達成区間の真の境界は F(θ) = C(θ) の窓内根。部分集合ごとの
     独立二分法 (per-θ 極値) が全て同一根を返す (rootShared・
     maxDiff = 0)。根 θ* で F(θ*) = C(θ*) が原子式の直接評価でも
     成立 (eqAtRoot 全 true・layerlaw パイプライン外の独立 trig
     評価でも ~1e−14)。走査は θ₀ 端点の退化 d=0 (K2732) を除外。
   - **6 つの交差方程式は k 普遍** (ハイブリッド表記: g₄ のみ絶対・
     他は X = 2k 相対・6/6 グループ UNIVERSAL):
     ep− +2g{X−2}: f{X−2}+f{X} = 2g{X−2}・
     ep− +g{X−4}+g{X} L1: g₄+f{X−4} = g{X−4}+g{X}・
     ep− 同 L2: g{X−6}+f{X−4} = g{X−4}+g{X}・
     ep+ +2f{X−2}: g{X−4}+g{X−2} = 2f{X−2}・
     ep+ +f{X−4}+f{X} L1: g{X−6}+g{X} = f{X−4}+f{X}・
     ep+ 同 L2: g₄+g{X} = f{X−4}+f{X}。
   - **g₄ = sin(8θ+π/4) は層法則全体で唯一の k 非依存原子**。層の
     順序は ep−/ep+ でスワップ (ep− は g₄ companion 層が広く・ep+ は
     g{X−6} companion 層が広い)。companion 形式は GEN-K-ATOMID
     宇宙 (support≤2・係数 ±1) 内の 2 原子形式。
   - 閉形式例 (k=8 ep− L1・標準積和恒等式で厳密): F−C =
     √2·cos(12θ) + 2·cos(10θ+π/4)·sin(6θ) = 0・根は
     w* = 0.193684273263 (窓幅の有理倍数ではない)。
   - 決定性: outputs/layerlaw-results.json 2 回実行 byte 一致。

## ファイル

- `inv2.js` — partD (spot 不変性・汚染計数・family 関係・successor
  combos・k=8..15) / partE (successor k=16..22 延長) 実験本体。
  実行 `INV2_KS_D=8,9,10,11,12,13,14,15 INV2_KS_E=16,17,18,19,20,21,22 node inv2.js`
  (約 100 秒・自己完結)。
- `inv3.js` — branch-identity 機構検証 (k=8..15 両窓・既定 INV3_KS)。
  pointUV 座標恒等式の raw 検証 (5 spot) → mid/outer 2 spot で部分集合
  記録 → 厳密 Fourier 係数検査 + 1201 点 grid 検査 + spot 整合性検査。
  実行 `node inv3.js` (約 25 秒・自己完結)。
- `model.js` — famdebut-atlas-1210z kit と同一 (sha256 56eaf81d…)。
- `outputs/inv2-results.json` — partD+partE 結果
  (sha256 9ef71626…・2 回実行で byte 一致)。
- `outputs/inv3-results.json` — 機構検証結果
  (sha256 e93bebb0…・2 回実行で byte 一致)。
- `inv4.js` — コア 62 構成的導出 (k=8..15 両窓)。恒等式ペア全走査 ×
  範囲内候補 × 開区間支配 (uv 例外) の構成列挙を raw 全列挙
  (achieveLight mid spot) と対照。実行 `node inv4.js` (約 11 秒・
  自己完結)。
- `patnorm.js` — 構成パターンの k 普遍性検証。outputs/inv4-results.json
  を読み、相対 rung 記法正規化パターンが全 (k,窓) で同一かを判定
  (exit 1 on mismatch)。実行 `node patnorm.js`。
- `outputs/inv4-results.json` — 構成的導出結果
  (sha256 7c78fad1…・2 回実行で byte 一致)。
- `inv5.js` — 汚染部分集合の構成的導出 (k=8..15 両窓・5 spot)。
  spot レベル整数支配判定の構成列挙を各 spot の raw 全列挙と対照し、
  全 union 部分集合の grid 区間分類と spot 位置整合も検証。
  実行 `node inv5.js` (約 45 秒・自己完結・k ごとに漸進保存)。
- `outputs/inv5-results.json` — 汚染構成的導出結果
  (sha256 6e5544b2…・2 回実行で byte 一致)。
- `layerlaw.js` — 汚染層境界の companion 形式交差法則
  (k=8..15 両窓・inv3 記録の全 32 検出層)。層ごとに (a) 層内
  companion 一様性 (正準項順)・(b) 部分集合ごと独立二分法による
  根共有検証・(c) 根での F=C 直接評価・(d) 交差方程式のハイブリッド
  表記 k 普遍性を検証。outputs/inv3-results.json を読む。
  実行 `node layerlaw.js` (1 秒未満・自己完結)。
- `outputs/layerlaw-results.json` — 層法則結果
  (sha256 0f0560ae…・2 回実行で byte 一致)。

## 再現

```sh
node inv2.js          # 約 100 秒 (k=8..15 D + k=16..22 E)
node inv3.js          # 約 25 秒 (k=8..15 両窓)
node inv4.js          # 約 11 秒 (k=8..15 両窓)
node patnorm.js       # 1 秒未満 (パターン k 普遍性)
node inv5.js          # 約 45 秒 (k=8..15 両窓・5 spot)
node layerlaw.js      # 1 秒未満 (層境界 companion 交差・inv3-results 必須)
```

いずれも外部データに依存しない自己完結実行。results JSON は 2 回実行で
byte 一致を確認済み。check.py/build.py は repo checkout なしのため未実施
(慣例に従い開示)。

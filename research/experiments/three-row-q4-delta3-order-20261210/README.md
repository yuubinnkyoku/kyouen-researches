# three-row-q4-delta3-order-20261210

3×m・q=4 行フルモデルの第3次包含排除項 δ₃ の次数決定キット
（K2066）。K2057 の次課題「κ₃ の厳密値・δ₃ の m>18 拡張」の実行結果:
**δ₃ = Θ(m⁻²)（無条件・両側）で K2057 の予想 δ₃ = O(m⁻³) は反証**。
κ₃ = lim δ₃·m³ = +∞（(27/2)m 線形発散）。
ラウンド2/3（K2068）で (2,2,2) comp 分割の閉形式化
（構造定理 D・テンプレート分解）と δ₃ m=27..30 を追加。

## 内容物

scripts/
- `verify_q4_delta3_fast.js` — δ₁/δ₂/δ₃ の厳密計算（per-point gather 高速版。
  出版版 verify_q4_delta3.js（K2057 キット・git blob 445468fd）と同じ
  幾何・同じ W2/W3 集約。m ≤ 8 は素朴全 triple 列挙と d3・T(v)・comp
  分割すべて厳密一致、m ≤ 18 は出版較正値と 6 桁一致、全点で
  δ₃ ≤ (124/3)δ₂・m ≤ 20 で深さ3 Bonferroni OK）。
  実行: `MMIN=4 MMAX=18 node scripts/verify_q4_delta3_fast.js`
  （1 行 JSON / m を stdout、終了時に output/q4_delta3_fast_<mmin>_<mmax>.json）。
- `bijection_check.js` — 本項目の中心となる閉形式恒等式の機械検証
  （下記 A・B・C）。実行: `node scripts/bijection_check.js output/fast_*.log`
- `extrapolate_test.js` — 準多項式 fit の out-of-sample 外挿検証
  （train m ≤ FITMAX → test 残り全点を BigInt 厳密比較）。
- `coeffs_222C3.js` — 確定系列の全係数抽出（TARGETS 環境変数で対象指定）。
- `fit_q4_kappa3.js` — 全 (profile, comp) 系列の準多項式同定表
  （周期 p ∈ {1,2,3,6}・次数 0..MAXDEG（デフォルト 9・推奨 6）・
  全点厳密検証・先頭係数の residue 間一致）。
- `lambda_trend.js` — 系列ごとの局所次数・λ 推定の診断表。
- `round2_identity_check.js` — ラウンド2/3 恒等式検証器（K2068）。
  R2-1 テンプレート分解 comp2 = 36C・C = 2Σ_{k∈K}(m−k)（K の完全性は
  k ≤ m−1 まで機械検証）・R2-2 comp0 = 196C+2(m−2)・R2-3 comp1 =
  162C+f′ と f′ = 58m−858（m ≥ 26）・R2-4 定理 A・R2-5 定理 B・
  R2-6..R2-8 小プロファイル線形則・R2-9 T(1,2,2) = 250(m−14)（m ≥ 24）
  と comp 分割 100/150(m−14)・R2-10 δ₃·m³ 単調性の報告。
  実行: `node scripts/round2_identity_check.js output/q4_delta3_fast_consolidated.json output/fast_25_28.log output/fast_27_30.log`
- `template_family_scan.js` — comp2[(2,2,2)] 三重項（220×2+211）の
  構造スキャン（K2068 構造定理 D）。平行移動正規化幾何でクラスタリング
  し、弦和 k（= 列スパン）ごとの 72 平行移動類・(m−k) 配置を確認。
  `--check` で全三重項の構造検証（共通行・同一点対・等弦和・211 の
  点対被覆）。実行: `node scripts/template_family_scan.js 10 [--check]`

output/
- `q4_delta3_fast_consolidated.json` — 全レコード統合（主出力・m=4..26）。
- `fast_4_18.log`, `fast_19_24.log`, `fast_25_28.log` — 実行ログ
  （stdout の 1 行 JSON が一次記録。環境リセットで output JSON が
  消える場合があるため log を一次記録として保存）。
- `fast_27_30.log` — m=27..30 再実行ログ（2026-12-10 ラウンド3）。
  前セッションの fast_27_30.log は環境リセットで喪失したため repo
  出版版スクリプトで再実行。喪失前の m=30 記録
  （d3 = 15868113/85361500）と全桁一致を確認。
- `q4_delta3_fast_4_12.json`, `q4_delta3_fast_13_18.json` — 実行時の
  統合出力（参考）。
- `bijection_check.txt` — 恒等式検証ログ（23/23 PASS・m=4..26）。
- `round2_identity_check.txt` — R2-1..R2-10 の検証レポート
  （m=4..30・ALL IDENTITIES PASS）。
- `template_family_scan.txt` — 構造スキャン（m=8, 10, 12・全 comp2
  三重項 1800 個の構造チェック 0 例外・k=3, 9 の 72 類 / (m−k) 配置）。
- `analysis_extrapolation.txt` — 外挿検証（train m≤20 → test 21..26:
  50 PASS・8 FAIL。FAIL は (1,3,2)型の overfitting artifact）。
- `analysis_coeffs.txt` — 確定系列の厳密係数。
- `analysis_fit_table.txt` — 全系列の準多項式同定表。
- `analysis_lambda_trend.txt` — λ トレンド診断。

## 検証済みの閉形式（bijection_check.js）

**(A) T(2,2,2)|comp=3 = Σ_k N(k)³ = m²(m²−2m+4)/16（m 偶数）/
(m−1)²(m²+3)/16（m 奇数）**、N(k) = #{a<b ∈ [0,m): a+b=k}。

全単射の証明骨子（詳細は K2066 item）:
- (2,2,2)-union の all-220 triple では、各行の union 2 点が各 2 回
  被覆され、220 原子はちょうど 2 行を 2+2 で覆う → 行-原子接続は
  2-正則二部グラフ → 三角形 A={r0,r1}, B={r1,r2}, C={r0,r2} に強制。
- 各行の列ペアはその 2 原子で共有され、A・B の弦整列（等列和）から
  3 ペアの列和がすべて一致（k に等しい）。
- 逆に共通列和 k の 3 行ペア (P0,P1,P2) から A=P0∪P1, B=P1∪P2,
  C=P0∪P2 はすべて弦整列原子（円中心が x=k/2 上に存在）で
  (2,2,2)-union triple を構成。列和 k ごとに N(k)³ 個。

**(B) T(0,3,3) = T(3,0,3) = T(3,3,0) = C(m,3)（comp=3 のみ）**。
3長方形族（3 列 {x,y,z} → 2 行上の 6 点 → 3 つの 2×2 長方形）。
各原子が各行 1 点を欠くとき、弦整列は T_r = T_s（両行の列和が等しい）
と q_i = p_i（同じ列を欠く）を強制し、シフト構形を禁止する。

**(C) weight assembly 恒等式（全 m・BigInt 厳密）**:
δ₃ = Σ_v T(v)·Π_r C(m−u_r,3−u_r)/C(m,3)³、および comp 分割
d3_comp[c] も同様。これは漸近解析で使う確率重み
P(union ⊆ stones) = Π_r C(m−u_r,3−u_r)/C(m,3) をスクリプトの独立な
集約経路に対して検証する。

**(A) の帰結**: δ₃[(2,2,2)220³] = 216·Σ_k N(k)³/(m³(m−1)³)
= (27/2)/m²·(1+O(1/m)) → κ₃ = lim δ₃·m³ = +∞。

## ラウンド2/3の結果（K2068・2026-12-10）

- **構造定理 D（紙証明）**: comp2[(2,2,2)] の三重項（220×2 + 211）で
  2 つの 220 原子は行をちょうど 1 つ共有し、共通行で同じ点対を覆い、
  弦和 k が等しい。211 原子は共通行の点対の少なくとも 1 点を含む。
  （template_family_scan.js --check: m=8, 10, 12 の全 1800 個で
  構造違反 0 件）
- **テンプレート分解**: comp2 = 72·Σ_{k∈K, k≤m−1}(m−k)・
  K = {3, 9, 15, 19, 21, 24, 33, 35, 37}（k = 弦和 = 列スパン）。
  C(m) := comp2/36 = 2Σ(m−k)（m=4..30 全点。k ≤ 29 で K の完全性を
  機械検証）。k = 33, 35, 37 は m=34/36/39 で検証可能
  （予測 C(34)=228, C(35)=242, C(36)=258, C(37)=274, C(38)=292,
  C(39)=310）。
- **comp0 = 196C + 2(m−2)・comp1 = 162C + f′(m)**（m=4..30 全点）。
  f′(m) = 58m−858 が m=26..30 の 5 点で厳密一致。
- **T(1,2,2) = 250(m−14)**（m=24..30 全点・comp0 = 100(m−14)・
  comp1 = 150(m−14)）。ラウンド1 の対数成長予想（c·m²·ln m）は
  反証。δ₃ への寄与は 27000/m⁴（定数係数）。
- **C(m) = 12m−182**（m=25..30・k ≤ 24 の 6 テンプレート活性域。
  m=31..33 でも成立するはず）。
- δ₃ 厳密値 m=27..30（fast_27_30.log）。δ₃·m³ は m=30 まで単調減少
  （転反位置は m ≈ 45-55 と推定・K2066 予測 6 から下方修正）。

## 再現手順

```
node scripts/verify_q4_delta3_fast.js            # MMIN/MMAX 環境変数で範囲
node scripts/bijection_check.js output/fast_4_18.log output/fast_19_24.log output/fast_25_28.log
node scripts/extrapolate_test.js 20 output/fast_4_18.log output/fast_19_24.log output/fast_25_28.log
TARGETS='2,2,2|C3;0,3,3' node scripts/coeffs_222C3.js output/fast_*.log
MAXDEG=6 node scripts/fit_q4_kappa3.js output/fast_*.log
node scripts/lambda_trend.js output/fast_*.log
node scripts/round2_identity_check.js output/q4_delta3_fast_consolidated.json output/fast_25_28.log output/fast_27_30.log
node scripts/template_family_scan.js 10
node scripts/template_family_scan.js 8 --check
```

Node 22 で検証（BigInt 厳密分数・外部依存なし）。実行環境の制約上
repo checkout は行っていない（check.py/build.py 未実行・慣例開示）。
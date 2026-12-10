# three-row-q4-delta3-order-20261210

3×m・q=4 行フルモデルの第3次包含排除項 δ₃ の次数決定キット
（K2066）。K2057 の次課題「κ₃ の厳密値・δ₃ の m>18 拡張」の実行結果:
**δ₃ = Θ(m⁻²)（無条件・両側）で K2057 の予想 δ₃ = O(m⁻³) は反証**。
κ₃ = lim δ₃·m³ = +∞（(27/2)m 線形発散）。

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

output/
- `q4_delta3_fast_consolidated.json` — 全レコード統合（主出力）。
- `fast_4_18.log`, `fast_19_24.log`, `fast_25_28.log` — 実行ログ
  （stdout の 1 行 JSON が一次記録。環境リセットで output JSON が
  消える場合があるため log を一次記録として保存）。
- `q4_delta3_fast_4_12.json`, `q4_delta3_fast_13_18.json` — 実行時の
  統合出力（参考）。
- `bijection_check.txt` — 恒等式検証ログ（23/23 PASS・m=4..26）。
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

## 再現手順

```
node scripts/verify_q4_delta3_fast.js            # MMIN/MMAX 環境変数で範囲
node scripts/bijection_check.js output/fast_4_18.log output/fast_19_24.log output/fast_25_28.log
node scripts/extrapolate_test.js 20 output/fast_4_18.log output/fast_19_24.log output/fast_25_28.log
TARGETS='2,2,2|C3;0,3,3' node scripts/coeffs_222C3.js output/fast_*.log
MAXDEG=6 node scripts/fit_q4_kappa3.js output/fast_*.log
node scripts/lambda_trend.js output/fast_*.log
```

Node 22 で検証（BigInt 厳密分数・外部依存なし）。実行環境の制約上
repo checkout は行っていない（check.py/build.py 未実行・慣例開示）。

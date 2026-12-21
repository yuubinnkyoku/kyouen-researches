# 2026-12-21 0110z T_lo > T_hi universal claim (fast lane s11)

status: CLOSED

K2753 次課題1「T_lo > T_hi の全称証明（有理数評価・BAND-NEG 流）」に着手する。
目標: 全有効 (j,k)（j ≥ 0・k ≥ j+3・実メンバー存在域 k ≥ 2j+5 を含む広域
j ∈ [0, k−3]）で T_lo(j,k) > T_hi(j,k) を初等三角のみで全称証明し、
PHASE-EXACT の位相構造（sliver 幅 → 1/2・右腕 c = j+3 機構）の閾値順序を
[PROVED] に昇格する。

## 手元の導出（着手時点・kit 出版で正文化）

m := k−j−2 ∈ [1, k−2]・δ := t−u = π/((4k−4)(4k−3)) > 0（u = π/(4k−3)・
t = w/2 = π/(4k−4)）とおくと、K2753 の T_lo/T_hi から積和公式で

    T_lo = cos(π/4−2u) + sin(π/4−(3/2)u) + sin(π/4−2mu)
    T_hi = cos(π/4−2t) + sin(π/4−2t) + sin(π/4−2mt)

（検算済み: float 残差 8.9e-16・k=3..200 全 j）。さらに和積公式で

    T_lo − T_hi = 2[c1·sin(kδ) + c2·sin(mδ) − c3·sin(δ)]
    c1 = cos(π/4−(3/4)u−t) ∈ [√2/2, 1]
    c2 = cos(π/4−m(u+t)) ∈ [√2/2, 1]
    c3 = sin(π/4−(u+t)) ∈ (0, √2/2]

（float 残差 9.6e-16）。t−(3/4)u = kδ（正確）も確認済み。

## 証明戦略（全て初等・定数は有理数）

1. sin x ≥ x − x³/6・sin x ≤ x（x ≥ 0・f''' = 1−cos x ≥ 0 論法）。
2. kδ ≤ π/24 < 11/84 < 1/7（k/((4k−4)(4k−3)) ≤ 1/24 ⟺ 4k²−13k+3 ≥ 0
   (k ≥ 3)・π < 355/113 < 22/7）。mδ < kδ。
3. c1 ≥ √2/2 ⟺ 4(7k−6) ≤ (4k−3)(4k−4)（16k²−56k+36 ≥ 0・k ≥ 3）。
   c2 ≥ √2/2 ⟺ m(u+t) ≤ π/2（2(k−2)(8k−7) ≤ (4k−3)(4k−4)・k ≥ 1）。
   c3 < 1 ⟺ u+t < π/4（16k²−60k+40 ≥ 0・k ≥ 3）。
4. D/2 ≥ (√2/2)[sin kδ + sin mδ] − sin δ > (707/1000)(293/294)(k+m)δ − δ
   ≥ δ(4·207151/294000 − 1) = δ·534604/294000 > 0（√2 > 707/500・k+m ≥ 4）。

定量版: D > (267302/73500)·δ ≈ 3.637δ（δ = π/((4k−4)(4k−3))）。

## 検証計画（kit・決定性 2 回 byte 一致）

- mode[0] identity-float: raw h → (A)/(B) → m-form → PHASE-GAP の全鎖を
  k=3..300 全 j + 大 k サンプルで再検証（K2753 PHASE-EXACT の独立再確認込み）。
- mode[1] identity-exact: BigInt 有理数区間演算（π は atan(1/2)+atan(1/3)
  交代級数・sin/cos は Maclaurin+Lagrange 剰余）で恒等式を数 spot 厳密認証。
- mode[2] chain-exact: 上記 1〜4 の全定数・全多項式不等式を BigInt で厳密認証
  （k ≥ 3 での単調性は導関数+端点値）。k ≤ 2000 全 (k,j) でも per点実行。
- mode[3] census: T_lo > T_hi を j ≤ min(k−3,64)・k ≤ 1200 + k ∈ {10⁴,10⁵,10⁶}
  で float 再確認（K2753 census j≤10,k≤300 の拡張）+ 新下界 3.637δ との比較。
- mode[4] asymptotic: D/δ → √2k + 2m·cos(π/4−(m/k)(π/2)) − √2 の
  極限形（j=k/2 plateau 1.138 の説明）を数値確認 [ASYMPTOTIC]。

## 成果物

- experiment kit: research/experiments/tlgap-0110z-20261221/
- K item: K2754（仮番号・push 直前に空き再確認）
- K2753 に追補（次課題1 クローズ・PHASE-GAP 分解）
- log + claim CLOSED

## 並走

- 0010z s52-prescan (k=26) セッションが実行中・無関係（ファイル重複なし）。
- 長期レーン (0045z class-3502・0030z class-34922) も無関係。
- 直前 HEAD a4067f30・K2754 空き確認済み（search_code total_count 0）。

11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。

## 結果（0110z セッション・2026-12-21）

- 定理 T-GAP [PROVED・全称]: T_lo − T_hi > (19093/5250)·δ > 0（k ≥ 3・0 ≤ j ≤ k−3・実メンバー域 k ≥ 2j+5 を含む）。PHASE-GAP 分解 D = 2[c1·sin(kδ)+c2·sin(mδ)−c3·sin(δ)]・中間 m-form（t−(3/4)u = kδ は正確な有理恒等式）。
- 予測どおり初等三角（積和公式）+ 有理定数のみで完了（BAND-NEG 流・機械認証は独立確認）。
- kit: research/experiments/tlgap-0110z-20261221/（tlgap.js 5 モード・ALL OK・決定性 2 回 byte 一致・md5 37857ec4ed9b2318007889e7a52531b4）。
- K item: K2754（proposition/proved）。K2753 に追補（次課題1 クローズ・閾値順序を [PROVED] に昇格・relation 追加）。
- mode[2] per-(k,j) 厳密鎖 48,045 点 slack > 0（min 6.946e-5）・mode[3] census 違反 0・漸近系 [ASYMPTOTIC]（j=k/2 plateau の正体 = c2 → 1・全域最小は j=k−3 で √2π/(16k)）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。

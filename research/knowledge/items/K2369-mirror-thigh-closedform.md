---
id: K2369
title: "mirror帯上端の閉形式 MIR-THIGH: 任意c≥1・奇数n≥1でT₊ = (S−P)/2（S=|conv_{n−2}|²・P=conv_{n−2}·conv_{n−1}）・binderはq1+conv_{n−2}（ミラー座標(2,−(c+1))でn非依存・n≥3で一意）・n=1はP=0の2点タイT₊=½（K2368 UNIT-BANDと整合）・鏡像帯は両端点とも閉形式となり非空が全称系・λ₀<T₊ がAM-GMで一行証明。K2366 次課題 (a) 決着"
---

# mirror帯上端の閉形式 (MIR-THIGH)

K2366 次課題 (a)（mirror ペアの帯上端 T₊ の閉形式化。K2366 では
实例ごとの走査 computed だった）の決着。K2366 の下端
T₋ = −q1·q2/2（原点 binder・全称）と合わせ、**3族すべて
（前向き・後退・mirror）の帯分類が両端点とも閉形式で完結**した
（後退は普遍に空・K2366 BAND-BWD-EMPTY）。

設定は K2364/K2366/K2367 と同一: mirror ペア
{q1, q2} = {conv_n − conv_{n−1}, conv_n}（奇数 n ≥ 1・任意 c ≥ 1、
conv_{−1} := (0,1) と拡張）、H = {y ≥ αx}、D = H ∩ Z²、
mirror 基底 p(a,b) = a·conv_n + b·conv_{n−1}（q1 = (1,−1)、
q2 = (1,0)）、B_p = a−1 =: x ∈ Z、A_p = (p−q1)·(p−q2)、
f_p = A_p/(2B_p)、T₊ = min{f_p : p ∈ D, B_p > 0}。

## 命題

1. **MIR-THIGH（手証明・恒等式と有限实例は機械検証）**:
   S := |conv_{n−2}|²、P := conv_{n−2}·conv_{n−1} とおくと
   **任意 c ≥ 1・奇数 n ≥ 1 で T₊ = (S−P)/2**。
   binder 集合は P > 0（奇数 n ≥ 3）なら **{q1 + conv_{n−2}}**
   （一意・ミラー座標 **(2, −(c+1))**。b 座標は n 非依存——
   出版 amax_hi データの顕著なパターンの説明）、
   P = 0（n = 1）なら **{q1 + conv_{n−2}, q2 + conv_{n−2}}**
   （2点タイ・座標 (2,−(c+1)) と (2,−c)・T₊ = ½）。
   n = 1 の binder は q1, q2 の垂直単位隣接点そのもので
   K2368 UNIT-BAND（f = ½ は垂直単位隣接点でのみ達成）と
   完全整合。p* − q1 = conv_{n−2}、p* − q2 = conv_{n−2} − conv_{n−1}
   なので A_{p*} = S − P。手証明の骨子:
   (L1) 連続収束分数の Lagrange: S·d2 − P² = 1（d2 = |conv_{n−1}|²）
   ⟹ A* := S−P = 1/d2 − d2ρ(1−ρ)、ρ := P/d2。
   (L2) 分解恒等式 A(x,b) = x²/d2 − d2/4 + d2(x·tau/d2 + b + ½)²
   （tau/d2 = c + ρ）。
   (L3) 行 x = 1: b 差分 2tau + 2(b+1)d2 が
   tau − c·d2 = P ≥ 0（= 0 ⟺ n = 1）、
   tau − (c+1)d2 = P − d2 < 0、tau − (c−1)d2 = P + d2 > 0
   より整数 argmin は一意 b = −(c+1)（n ≥ 3）または対
   {−(c+1), −c}（n = 1）。実行可能（−(c+1) ≤ ⌊2α⌋）。
   (L4) 行 x ≥ 2・c ≥ 2: 収束分数の成分別正値性より
   0 < ρ < ½（conv_{n−1} − 2conv_{n−2} = (c−2)conv_{n−2} +
   conv_{n−3} は x 成分 ≥ 1・各成分 ≥ 0、conv_{n−1} は正成分）。
   任意 b ∈ Z（実行可能性不要）で
   場合A（xρ(1−ρ) ≥ ¼）: A − xA* ≥ x(x−1)/d2 > 0、
   場合B（xρ(1−ρ) < ¼ ⟹ xρ < ½ ⟹ frac(xρ) = xρ）:
   A − xA* ≥ x(x−1)S > 0。x ≥ x₁ := ⌈1/(4ρ(1−ρ))⌉ で場合Aが
   永続（x 単調）。c = 12, n = 3 では x₁ = 4（危険行は x = 2, 3
   のみ、両方场合Bで certified bound が成立——kit part_d が
   分類どおりの行数を記録）。
   (L5) c = 1・奇数 n ≥ 3: golden relabel（K2366・帯一致）で
   mirror 帯 = fwd(n−1) 帯。fwd の閉形式上端 (T2′−tau′)/2 は
   T2′ = S、tau′ = P ゆえ**同一の式 (S−P)/2**。n = 1 は
   ρ = 0 で L3/L4 がそのまま適用。
2. **COR-NONEMPTY（全称系・導出）**: mirror 帯は**全 c ≥ 1・
   奇数 n ≥ 3 で非空**。幅 = T₊ − T₋ = (2S + (c−1)(c·d2 + 2P))/2 > 0
   （各項正・c = 1 では幅 = S は fwd 幅 T2 と一致し relabel と
   整合）。K2366 の实例ごとの機械検証（4d2(T2−tau)+4 > d2²）は
   両端点閉形式からの系として全称化される。
3. **COR-LAM0（手証明一行）**: **λ₀ < T₊ が全称**:
   λ₀ = −(d2+16)/8 < (S−P)/2 ⟺ 4P(d2−P) < d2² + 16d2 + 4 で、
   AM-GM（P(d2−P) ≤ d2²/4）より 4P(d2−P) ≤ d2²。よって
   λ₀-witness 成否は K2366 の margin′ > 0 判定のままで、
   **両端点が閉形式の帯に geometric に読み下せる**
   （λ₀ ∈ (−τ′/2, (S−P)/2) ⟺ margin′ > 0）。
4. **computed・独立検証（kit part E/F）**: K2366 方式の走査
   engine（行ごと頂点候補 + φ₊(x) 打ち切り）を移植し
   c ∈ 1..12 × 奇数 n ∈ 1..11 の72实例で t_high = (S−P)/2・
   amax_hi = 予測 binder 集合を完全再現。出版44行
   （K2367 expected_metallic.json・K2366 band-log.json・kit に
   そのまま data/ 同梱）の t_high・t_low・amax_hi・nonempty・
   lam0_in・margin が閉形式・幅公式・margin 則と全行一致。
   n = 1 の8行は t_high = ½・2点 amax が閉形式どおり。
5. **computed・行レベル完全検証（kit part C/D）**: 行 x = 1 の
   広窓 argmin（c ∈ 1..12 × 奇数 n ∈ 1..11）と行 x = 2..64+ の
   精确な行最小値 > xA*（場合A/B分類つき・certified bound
   x(x−1)/d2 または x(x−1)S を各行で検証）。

## gradeと次課題

- grade: 命題1・3 は手証明（代数恒等式・符号事実・成分別正値性・
  有限实例はすべて機械検証、float 不使用・Fraction + Z[√D] のみ）。
  命題2 は命題1 + K2366 下端からの導出（grid で二重検証）。
  命題4・5 は computed・完全走査（K2366/K2367 出版値の独立再現
  を含む）。c = 1 の n ≥ 3 は K2366 golden relabel（出版済み
  手証明）による帰着で、(S−P)/2 が fwd 閉形式と同一の式である
  ことを kit part_g が機械検証。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・fast-lane
  慣例・開示）。パソコン到達不可（scheduled task 実行）。
- kit: research/experiments/metallic-mirror-thigh-closedform-0300z-20261215/
  （MANIFEST-sha256 付き、run{1,2,3}.{log,err} + mir-thigh-log.json +
  scripts/mir_thigh_closedform.py + data/{expected,bandlog}-mir-44.json +
  README.md）。
  MIRTHIGH_OK checks=52522 failures=0、3回実行 byte-identical
  （log と JSON の sha256 一致・stderr 空）、~0.4s/run。
  開発中バグなし（幅公式のローカル事前検証でテスト側の括弧ミスを
  kit 作成前に発見・修正。kit 自体は一度も失敗していない）。
- 長期レーンへの接続: 3族すべての帯端点が O(1) 閉形式判定となり、
  任意の metallic 収束分数ペアについて witness λ の許容範囲が
  (a,b) 座標・成分値から即座に読める。K2367/K2368 の F(a,b)
  証明書と併せ、11×11 長期レーンのペア枝刈り（帯非空 ⟺ λ₀ or
  中点 witness が帯内）が metallic 側では完全に閉形式化された。
- 次課題:
  (a) 【→ K2371 で決着（一般化は場合A/BなしのDiff恒等式で完了）】
      K2366 次課題 (b)（連続でない収束分数ペアの帯分類）への
      本枠組みの拡張: (S−P)/2 の導出で使ったのは連続性
      （conv_n = c·conv_{n−1} + conv_{n−2}）と det = ±1 のみ
      なので、Z² の任意の unimodular 極小ペア基底への一般化
      （「行x=1 argmin + 場合A/B」の枠組みがどこまで残るか）。
  (b) K2368 次課題 (b)（in-game 定義域での blocker 枝刈りの
      実効測定）に本項の閉形式 binder を併用した df-pn 側の
      効率評価。
  (c) K2366 次課題 (c)（非 metallic α への原点 E-論法の
      一般化）において、L4 の場合A/B分類（ρ ≤ ½ と
      xρ(1−ρ) ≥ ¼ の二分）が一般的な無理数基底でどのまま
      成り立つかの検討。

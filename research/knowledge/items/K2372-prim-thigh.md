---
id: K2372
title: "原始ペア一般の格子帯端点 PRIM-THIGH: g=1（det条件なし）の任意ペア{q1,q1+d}で格子全体の f 最小値 = (1/d²−d²ρ(1−ρ))/2（ρ=σ₁/d²・σ₁=u₁·d・u₁=正規直交解 v·u₁=1, 0≤u₁·d<d²）・binder=q1+u₁・定義域非依存O(1)証明書・値はdのみで決まる（並進不変・ペアのdetは格子値に無関係）。K2371のbasis条件は実は不要で、(u₁,d)は常に基底。系: 2点タイは単位ペアのみ（TIE-ONLY-UNIT）・d²=1なら常にT₊=½（UNIT-BANDの機構解明）・K2369/K2366出版値がdだけからの新経路で全行再現。K2371 次課題 (a)(b) 決着"
---

# 原始ペアへの帯端点一般化 (PRIM-THIGH)

K2371 次課題 (a)（非 basis ペアへの拡張）の格子レベルでの決着と
(b)（単位ペア一般で T₊ = ½ が成り立つ機構）の完全決着。
K2371 の「スコープ境界」主張（非 basis では手法が破綻）は
**格子レベルでは誤りだった**ことが判明: 1行の観察——格子問題は
並進不変で p ↦ u = p − q1 と置けば A_p = u·(u−d)・B_p = v·u は
q1 に依存せず、正規直交解 u₁（v·u₁ = 1・0 ≤ u₁·d < d²）との
ペア (u₁, d) は det = −1 で**常に** Z² の向き付き基底——により、
**任意の原始ペアが K2371 の UNIMOD-THIGH 設定にそのまま入る**。

設定: ペア {q1, q2} ⊂ Z²、d := q2 − q1 は原始（g = 1、
**det条件なし**）。v = perp(d)、d² = |d|²、u₁ は
v·u₁ = 1・0 ≤ u₁·d < d² の正規解（mod d で一意・拡張ユークリッド
互除法）。σ₁ := u₁·d ∈ [0, d²)、ρ := σ₁/d² ∈ [0,1) とおく。

## 命題

1. **PRIM-THIGH（手証明・恒等式と有限实例は機械検証）**:
   (u₁, d) は向き付き基底（det(u₁,d) = −(v·u₁) = −1）で、
   u座標 u = a·u₁ + b·d では B_p = a・
   A(a,b) = a²|u₁|² + a(2b−1)σ₁ + b(b−1)d² は K2371 の設定
   （q1 → u₁・c = 0）。よって K2371 がそのまま適用され:
   **f の B > 0 側格子全体最小値は
   T₊^lat = (|u₁|² − σ₁)/2 = (1/d² − d²ρ(1−ρ))/2**、
   binder は **p* = q1 + u₁**（ρ > 0 で一意・ρ = 0 で
   {q1+u₁, q1+u₁+d} の2点タイ）。任意の定義域 D で
   **T₊(D) = T₊^lat ⟺ binder ∈ D、そうでなければ厳密に大**
   （定義域非依存の O(1) 証明書）。m-反射 p → q1+q2−p により
   **T₋^lat = −T₊^lat**（反射 binder q1+q2−p* で達成）。
   **値は d のみで決まる**（並進不変性: ペアの det k は格子値に
   一切入らない。kit part D が335グループで確認）。
   行 t ≥ 2 の支配は K2371 の Diff 恒等式（c = 0・全 ρ ∈ [0,1)・
   場合分けなし）がそのまま使える。
2. **TIE-ONLY-UNIT（系・手証明一行）**: **2点タイはちょうど
   単位ペア（d² = 1）でのみ起こる**。ρ = 0 ⟺ σ₁ = 0 ⟺ u₁ ∥ v
   ⟺ u₁ = t·v が v·u₁ = t·d² = 1 を満たす ⟺ d² = 1。d² ≥ 2 では
   binder は常に一意。K2371/K2369 の ρ = 0 实例（unit-t 族・
   傾斜 k=0・mirror n=1）はすべて d² = 1 で整合。
3. **UNIT-RECOVER（系）**: d² = 1 は ρ = 0 を強制し、**位置・det
   によらず全単位ペアで T₊^lat = ½**。binder は q1, q2 の垂直
   単位隣接点の2点タイで K2368 UNIT-BAND の格子内容と完全一致。
   機構: d² = 1 ではモジュラー参数 σ₁/d² が消える。kit part F が
   676単位ペア格子で検証。
4. **K2371 公式との一致（computed）**: basis ペアでは新 d-only
   公式は K2371 の q1 ベース (S−P)/2 と厳密一致（seeded 60例・
   Fraction 等号）。
5. **出版値クロスウォーク（computed・d-only 新経路）**: K2369
   出版 mirror 44 行・K2366 出版 fwd 68 行（data/ に verbatim
   同梱）を **u₁ を d だけから求めて**（値の計算に q1 を一切
   使わない）再計算し t_high が全行一致。mirror では
   u₁ = conv_{n−2}（K2369 の binder オフセット）・fwd では
   u₁ = t1 で、両出版閉形式が特殊ケースとして回収される。
6. **brute 独立検証（kit part E）**: 全 family から272实例を
   選び box 全列挙で min/max を直接計算: B > 0 側の box-min は
   予測 binder で公式値・第二最小は厳密に大、B < 0 側の box-max
   は反射 binder で −T₊^lat・第二最大は厳密に小。定理に依存しない
   完全独立の検証（大型 metallic 35例は box 制約で skip・開示）。
7. **残りの開放領域**: (i) g ≥ 2（非原始 d）: 行は gZ で線分間隔
   d/g（K2368 midrow 領域）——行二次形式は d²/g²·dist(·, Z/g)²
   構造で、s=1 優位の Diff 型議論は Z/g 間隔の新しいディオファン
   トス構造を要求する（次課題）。(ii) 非 basis ペアの定義域
   ブックキーピング（どの行に D の点が乗るか）は残るが、これは
   K2371 と同型の機械処理で、格子値自体は全原始ペアで閉じた。

## gradeと次課題

- grade: 命題1〜3 は手証明（K2371 への帰着 + 正規解の一行論。
  すべての恒等式・有限实例は機械検証・float 不使用・Fraction
  のみ・決定論的）。命題4〜6 は computed（出版値の独立再現・
  brute 全列挙を含む）。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・
  fast-lane 慣例・開示）。パソコン到達不可（scheduled task 実行）。
- kit: research/experiments/prim-thigh-general-0330z-20261215/
  （MANIFEST-sha256 付き、run{1,2,3}.{log,err} +
  prim-thigh-log.json + scripts/prim_thigh.py +
  data/{expected-mir-44,fwd-68}.json + README.md）。
  PRIMTHIGH_OK checks=330354 failures=0、3回実行 byte-identical
  （status 行・JSON・stderr の sha256 一致）、~1.2s/run。
  開発中バグ2件を開示（①part E の反射 binder が world/offset
  座標混在で box が縮む——rnd-23 で kit 自身の brute が検出・
  修正、②u₁ 探索の brute force が大型 metallic で解を取り
  逃す——assert が検出し拡張ユークリッド互除法へ修正）。
- 長期レーンへの接続: 11×11 長期レーンのペア評価について、
  候補ペアが原始（g=1）である限り、帯上端の格子レベル下界と
  binder 特定が d だけの O(1) 計算になった。K2370(IGPRUNE) の
  blocker 枝刈り・K2367 の F(a,b) 証明書と併せて、
  「binder ∈ D か」の一点検査で済む範囲が metallic 3族から
  全原始ペアへ拡大した。g ≥ 2 は midrow killer（K2368）が
  引き続き正しい道具。
- 次課題:
  (a) 【→ K2373 で決着: 行分解を d' = d/g 基準でやり直すと
      単一の統一閉形式 T₊^lat = [1/d'² − d²/4 + d'²·dist(ρ'−g/2,Z)²]/(2g)
      が全 g ≥ 1 で成立。行 t' ≥ 2 は比較不等式
      gap ≥ d'²(3t'−4)/4 > 0 で全て行1に厳密敗北——Kronecker 型
      ディオファントス構造は不要で (t'−1)d²/4 項が支配。
      s = 1 は常に勝つ。d = (2,0) の T₊ = 0・binder q1+(1,1) も
      確認。系 TIE-CLASS-ALLG・BAND-EMPTY-G2 付き】g ≥ 2 の
      格子レベル閉形式: 行 t ∈ gZ・間隔 d/g の行二次形式
      d²/g²·dist(s·σ_g/d² − ½, Z/g)² の最小化。
  (b) 非 basis ペアの定義域ブックキーピングの実装: (u₁, d) 座標
      での D の行分解と、K2371 と同型の行証明書生成
      （K2366 次課題 (b) の連続でない収束分数ペアに適用可能か）。
  (c) K2370(IGPRUNE) の pruner に PRIM-THIGH の O(1) binder
      証明書を組み込んだ場合の reject 率変化の測定
      （K2371 次課題 (c) と統合）。

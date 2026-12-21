---
id: K2056
title: "3×m・q=5 供給相関の特異級数の導出 — r₂ 相関 = 二次曲面 x²+y²−z²−w² = h の格子点数であることを利用し特異級数の全素数局所因子を閉形式で決定（奇素数は Estermann 因子 1+1/p+…+1/p^{v_p(h)} を Z_p 同型で、2 は L₂(v₂(h)) = 1, 1/2, 2−3/2^v を機械厳密計算で）、K2049 の経験公式 c_h = κ(v₂(h))·σ₋₁^odd(h) を導出に昇格、「h ≡ 0 mod 4 の奇数 n 制限相関 = 素朴 CRT の 2 倍」の未解決構造を 2-adic パリティクラス密度の厳密恒等式として解明、gap スキャンを h=65..256 に延長（256/256・v₂=7・8 確認・h=240 で c=29/20=1.45 新最大）、さらに Ingham 切り替え経路による独立導出（矩形二重和 S(∞)=1/2 の初等的厳密証明・κ 再帰の閉形式解・残る解析的前提を χ₄ ねじれ加法的約数問題の剰余評価に局所化）"
kind: theorem
date: 2026-12-10
experiment: research/experiments/three-row-q5-quadric-singular-series-20261210/
topics: [rectangles, maximal-safe, number-theory, asymptotics, verification]
aliases: [q5 supply singular series, r2 correlation quadric, Estermann local factors, 2-adic local factor L2, kappa formula derivation, two-times CRT mystery]
relations:
- type: resolves
  target: K2049
  note: "K2049 アメンドが残した 2 つの未解決を解決: (1) c_h = κ(v₂(h))·σ₋₁^odd(h) は完全経験的 → 特異級数の導出に昇格（条件仮定は円法主項予測のみ）。(2) h ≡ 0 mod 4 の奇数 n 制限相関が素朴 CRT の 2 倍（K2049 は『Estermann/Gaussian 整数型の未解決構造』と記録）→ 2-adic パリティクラス密度の厳密恒等式（h ≡ 0 mod 4 の (mixed,mixed) クラス密度は h 奇数の (mixed,even-even) のちょうど 2 倍・v≥2 で一様）として解明。素朴 CRT が奇素数で厳密（χ₄²=1）なのに対し 2 でのみ破綻する構造を同定"
- type: related
  target: K2051
  note: "K2051 の窓計数経路と本キットの特異級数経路は同じ相関和定数を別ルートで扱う。K2051 の等分布予想定数 c* = (5/8)G（K2049 アメンド2・K2052 で閉形式化）の算術側（5/8 = T₁+T₂ 相関和定数）の理論的基盤を本キットが供給"
- type: related
  target: K2052
  note: "K2052 の κ* 閉形式・N₅/m² → 3c*+κ* 予想の相関和定数の理論的基盤"
- type: extends
  target: K2043
  note: "K2043 が定式化した供給問題（2V²−8 の二平方和分解）の相関和還元（K2049）の定数の理論的説明"
artifacts:
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/README.md, role: primary-document}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/MANIFEST-sha256.txt, role: manifest}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/scripts/quadric_2adic.js, role: primary-script}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/scripts/gap_scan_h65_128.js, role: script}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/scripts/gap_scan_h129_256.js, role: script}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/output/quadric_2adic_k13.json, role: primary-output}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/output/gap_scan_h65_128.json, role: output}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/output/gap_scan_h129_256.json, role: output}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/scripts/ingham_switch.js, role: script}
- {path: research/experiments/three-row-q5-quadric-singular-series-20261210/output/ingham_switch.json, role: output}
---

## 主結果

1. **恒等式（厳密）**: Σ_{n≤x} r₂(n)r₂(n+h) = #{(a,b,c,d): a²+b² ≤ x,
   a²+b²−c²−d² = h}。供給相関は不定期二次曲面の格子点数。
2. **奇素数局所因子（紙証明）**: Q = x₁²+x₂²−x₃²−x₄² ≅ x₁x₂+x₃x₄
   （Z_p・p 奇数・明示的同型）より Estermann 因子
   1+1/p+…+1/p^{v_p(h)}。p=3,5,7,11,13 で誤差 0。
3. **2-adic 局所因子（定理 B・紙証明つき・全 k・全 h）**:
   A_k(h) = 2^{3k}·L₂(v₂(h))、L₂(0)=1・L₂(1)=1/2・L₂(v)=2−3/2^v（v≥2）。
   証明: (u,v) 代換による h 奇数の基底（A_k = 2^{3k} ちょうど）+
   (p,q,r,s) 双曲型計数による奇数 n クラスの平坦性（N_j(t) = 2^{3j−2}
   が t の 2-adic 構造に依らず一様・K_j 補題で telescoping）+
   パリティクラス双射（偶数 n クラスの再帰）+ 帰納。
   機械検証: k ≤ 13・h ≤ 130・誤差 0・正規化ステップは
   proofcheck_theoremB.js で独立検証。
   h 奇数では解数がランダム期待値とちょうど等しい（完全 2-adic 均等分布）。
4. **導出**: 𝔖(h)/𝔖(1) = σ₋₁^odd(h)·2κ(v₂(h)) = 2c_h。円法主項予測
   （相関 ~ C∞·x·𝔖(h)・条件仮定 (a)）の下で
   **c_h = κ(v₂(h))·σ₋₁^odd(h) が導出される**（K2049 の経験公式の昇格）。
   アメンド3 は独立な第2ルート（切り替え和の剰余 o(x)・条件仮定 (b)）で
   同一公式を導出する。
5. **2 倍の謎の解明**: 奇数 n クラスの 2-adic 密度は h 奇数で 1/2・
   h ≡ 0 mod 4 でちょうど 1（v ≥ 2 で平坦）。「T₂ 定数 1/2 = 素朴 CRT
   1/4 の 2 倍」およびその一般化はこの厳密恒等式。
6. **経験延長**: gap スキャン h = 65..128（x = 10⁶・K2049 同一手法）:
   64/64 が 4 桁一致（worst 0.00076）。h = 128 で v₂ = 7 初確認
   （κ(7) = 253/256・実測 0.988190）・h = 96 で c = 61/48 ≈ 1.2708
   （新最大）・h = 120 でちょうど 13/10。計 h = 1..128 で 128/128。
7. **経験延長 2（アメンド2）**: gap スキャン h = 129..256:
   128/128 が 4 桁一致（worst 0.000617）。**h = 256 で v₂ = 8 初確認**
   （κ(8) = 509/512・実測 0.994457）・**h = 240 で c = 29/20 = 1.45
   ちょうど**（h ≤ 256 での新最大・c_{2h} = c_h·κ(v+1)/κ(v) から
   c_240 = (13/10)(29/26) = 29/20 と有理数で予測どおり）。
   計 h = 1..256 で 256/256。
8. **Ingham 切り替え経路による独立導出（アメンド3）**: 円法とは
   独立な第2ルート。切り替え後の矩形二重和
   S(X) = Σ_{(d,e)=1, d,e≤X, odd} χ₄(d)χ₄(e)/(de) について
   **S(∞) = (π/4)²·Π_{p>2}(1−p²⁻¹) = (π²/16)(8/π²) = 1/2 が初等的に
   厳密証明**（Möbius 経路 S(X) = Σ_{k≤X,odd} μ(k)k⁻²A(⌊X/k⌋)²・
   A(Y) = π/4 + O(1/Y) は χ₄ 部分和の有界性から・誤差 O(log X/X)・
   2 経路数値一致は機械精度）。κ 因子の全体がこの S(∞) = 1/2 と
   既証明の構造補題（h ≡ 2 mod 4 項別消滅〔K2049〕・h ≡ 0 mod 4 の
   2 倍クラス恒等式〔定理 B〕・f(2u) = f(u) 再帰〔K2049〕）から
   再帰的に導出され、閉形式解 κ(v) = 1 − 3/2^{v+1} と厳密一致。
   **残る唯一の解析的前提は「切り替え和の剰余 o(x)」（χ₄ ねじれ
   加法的約数問題型）**であり、円法主項予測に代わる独立な条件として
   明示される。

## 偶数 n クラスの再帰（f(2u) = f(u) の 2-adic 鏡像）

偶数 n クラスの正規化密度 = (1/2)·L₂(v−1)。全座標偶クラスは
Q = 4Q′ スケーリングで h/4 問題に、全座標奇クラスは (a±b)/2 代換で
h/2 の奇数 n クラスに双射で写る（紙証明）。K2049 の厳密漸化式
c_{2h} = (1/2)c_h + (1/2)σ₋₁^odd(h)·𝟙[h 偶数] はこのクラス分解の
n 空間での表現。

## エピステミック状態

- 紙証明: 恒等式・Z_p 同型（奇素数）・**定理 B とクラス分解（全 k・全 h）**・
  クラス双射・K_j 補題・**S(∞) = 1/2 閉形式（アメンド3・矩形順序・
  誤差 O(log X/X)）と κ 再帰の閉形式解**。
- 機械検証（独立確認）: 定理 B・クラス分解（k ≤ 13・h ≤ 130・誤差 0）・
  奇素数因子（p ≤ 13・誤差 0）・G 閉形式 G_k(s) = 2^{k+1}𝟙[奇数部分 ≡ 1 mod 4]
  （k ≤ 8・違反 0）・正規化ステップ（proofcheck・全 match）・
  S(X) の 2 経路一致（X ≤ 1600・機械精度 ≤ 1.1e-14）。
- 条件仮定（未証明・2 つの独立な形で明示）: (a) 円法主項予測、
  (b) 切り替え和の剰余 o(x)（χ₄ ねじれ加法的約数問題型・アメンド3）。
  どちらか一方で c_h 公式の導出に足る。
- 経験的: gap スキャン h = 1..256（256/256・4桁）は予測の確認であり
  導出の骨格ではない。
- 11×11 空盤は UNKNOWN・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・作者のコンピュータは到達不能
  （定期タスク実行）。

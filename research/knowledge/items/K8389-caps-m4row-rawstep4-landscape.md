---
id: K8389
title: "CAPS クロス除数問題 m=4 行: 予想 RAW-STEP-4 (s₄ > (M+5)s₃) のランドスケープ・センサス — M=0 は反証 (反例盤面 (v,c,a)=(5,0,6)・s₄ = 124347000 ≤ 5s₃ = 158870400・違反族は v ∈ [5,18] が c=v−5 (a=6) のみ・v ≥ 19 が c ∈ {v−6,v−5}・a=6 列の margin は v→∞ で単調減少 0.7811→0.7642)・M=1〜4 は有限境界集合のみ違反 (10/5/2/1 枚・max a = 8/10/11/13・全て v ≤ 6 の小盤面)・M ∈ {5,6,7,8} は清浄で最悪点は全て (2,2) (margin = 10795325/10054023 ≈ 1.0737・30654907/23193336 ≈ 1.3217・5524477157/3467012248 ≈ 1.5934・42492852200/22490229027 ≈ 1.8894) — 新予想 RAW-STEP-4-M≥5・行0位数4梯子 d_{M+5}(0) は M ∈ {0,3..8} でセンサス清浄 (M=0 は RAW-STEP-4 反証にもかかわらず清浄・違反は M=1 の a=6 3枚と M=2 の2枚のみ) — RAW-STEP ラダーの次段"
kind: proposition
status: computed
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, census-observations, rawstep4-family, m0-counterexample, conjecture-rawstep4, boundary-boards, clean-slices, sharp-attained-census-constant, row0-newton-entries, fourth-beyond-column, d-p-4, next-lane-targets]
relations:
  - extends K8388
  - extends K8387
  - extends K8384
  - extends K8380
  - extends K8365
artifacts:
  - research/experiments/caps-m4row-rawstep4-census-20270101/README.md
  - research/experiments/caps-m4row-rawstep4-census-20270101/scripts/rawstep4_census.py
  - research/experiments/caps-m4row-rawstep4-census-20270101/output/rawstep4_census.json
  - research/experiments/caps-m4row-rawstep4-census-20270101/MANIFEST.sha256
scope: |
  RAW-STEP ラダーの次段として**新 family RAW-STEP-4 (s₄ > (M+5)s₃)**
  の全体構造を有限センサスで同定した。記号は K8365/K8384/K8387 と同一
  (s_u = NumL_a(a, M+1+u, v)・a = (M+1)v−c+(M+1)・M = ⌊(a−1)/(v+1)⌋)。
  **本項目はセンサス (計算済み) であり全称証明ではない**: 各主張の
  グレードを以下に明示する。K8384 の一般 M 閉形式は u=4 (t = M+5 ≥ 4)
  を被覆するため、K8387/K8388 の Newton 証明書機械は次段の証明試行に
  そのまま適用可能。

  **結果1 (反証・厳密・単一盤面の有限計算)**: RAW-STEP-4 の全称版
  (全 M) は反証される。反例盤面 (v,c,a) = (5,0,6): s₃ = 31774080・
  s₄ = 124347000 < 5s₃ = 158870400 (5s₃−s₄ = 34523400・margin
  s₄/(5s₃) = 207245/264784 ≈ 0.78269)。違反族の構造 (v ∈ [5,60] 全 c
  走査・ピン済み): v ∈ [5,18] → c = v−5 (a=6) のみ、v ≥ 19 →
  c ∈ {v−6, v−5} (a ∈ {7,6})。v ∈ [2,60] で合計 98 枚の違反盤面。
  a=6 列の margin は v ∈ {10,50,100,200} で 0.7811 → 0.7678 →
  0.7654 → 0.7642 と単調減少 (観測・極限値は未確定)。M=0 は以後
  「RAW-STEP-4-M0 は偽」として扱う。

  **結果2 (境界集合・計算済み・v ∈ [2,60] 全 c 網羅)**: M=1〜4 の違反は
  有限境界集合のみ: M=1: 10枚 (2,0,6),(3,0,8),(3,1,7),(3,2,6),(4,2,8),
  (4,3,7),(4,4,6),(5,4,8),(5,5,7),(6,6,8) (max a=8・全て v ≤ 6) /
  M=2: 5枚 (2,0,9),(2,1,8),(2,2,7),(3,2,10),(3,3,9) / M=3: 2枚
  (2,1,11),(2,2,10) / M=4: 1枚 (2,2,13)。全て既知の小盤面族。
  RAW-STEP-3-M1/M2 (K8381/K8382) と同じ「境界集合除外」形式の制限版
  予想 RAW-STEP-4-Mk が提示可能で、既存機械での証明見込み。

  **結果3 (清浄帯域・計算済み)**: M ∈ {5,6,7,8} は v ∈ [2,60] 全 c
  (各 M 1,888 枚) + スポット v ∈ {80,120} で違反ゼロ。最悪点は全 M で
  (v,c) = (2,2) (a = 16/19/22/25) で、census margin s₄/((M+5)s₃) は
  M=5: 10795325/10054023 ≈ 1.0737・M=6: 30654907/23193336 ≈ 1.3217・
  M=7: 5524477157/3467012248 ≈ 1.5934・M=8: 42492852200/22490229027
  ≈ 1.8894 と M 単調増加。

  **新予想 RAW-STEP-4-M≥5 (conjectured・本項目で新設)**: 全 M ≥ 5・
  全 v ≥ 2・全 c ∈ [0,v] で s₄ > (M+5)s₃、最悪点 (2,2)。併せて制限版
  RAW-STEP-4-Mk (k ∈ {1..4}・境界集合の外側で成立) も提示。
  **注意**: M=5 の margin 1.0737 は RAW-STEP-3 の対応値 (≥ 1.90) より
  遥かに接戦で、K8387 機械 (Ψ₄ は一般 M 閉形式・M=5 では t = 10・
  a = 6v−c+6) での証明は成立可能性が高い一方、証明書の非負性の
  余裕が小さく e₀ 停滞や Δ の offset-0 単枚被覆が保たれるか要確認。
  M=6 (1.3217) はより余裕のあるバックアップ標的。

  **結果4 (行0位数4梯子・観測)**: K8365 TAIL-BINOMIAL D(M+1,4) による
  真の行0エントリ d_{M+5}(0) = s₄−(M+5)s₃+C(M+5,2)s₂−C(M+5,3)s₁+
  C(M+5,4)s₀ のセンサス (M ∈ {0..8}・v ∈ [2,30] 全 c・4,292 枚):
  M ∈ {0,3,4,5,6,7,8} で清浄。**M=0 は RAW-STEP-4-M0 が反証済みにも
  かかわらず d₅(0) > 0** (二項 bracket 10s₂−10s₁+5s₀ が支配)。
  違反は M=1: a=6 の3枚 (2,0),(3,2),(4,4) のみ・M=2: (2,1,8),(2,2,7)
  の2枚のみ。帰結: D(p,4) 全行正値は M=0 では RAW-STEP-4 なしの
  直接証明 (行0ルート) の可能性があり、M ∈ {5..8} は RAW-STEP-4-M≥5
  証明後に無条件化される。

  **次段標的**: ①RAW-STEP-4-M5 全称証明 (K8387 機械の u=4 拡張・
  Ψ₄ は K8384 一般 M 閉形式で t = M+5 = 10 から構築・a = 6v−c+6)・
  ②境界集合入り制限版 M ∈ {1..4}・③M=6 (余裕大)。

  いつもの通り: check.py/build.py 未実行 (本セッションは PC 到達不可)・
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
evidence: |
  センサスキット research/experiments/caps-m4row-rawstep4-census-20270101/
  (README.md・scripts/rawstep4_census.py・output/rawstep4_census.json・
  MANIFEST.sha256): stdlib のみ・決定論的・厳密整数/Fraction 演算・
  fail-closed・9,774 チェック・0 失敗・ALL SECTIONS PASS (~6.7 秒・
  再実行で全数値完全一致を確認済み)。S1 は生 6項エンジンと K8365
  TAIL-5TERM 一般 u 恒等式の一致 (u ∈ {0..4}・全 M ∈ {0..8}・2,140
  チェック)。S2 は違反センサス (M ∈ {0..8}・v ∈ [2,60] 全 c・
  a ≥ 6・16,697 枚走査) と M 毎の違反盤面リストのピン (8 チェック)。
  S3 は清浄スライス M ∈ {5..8} の全盤面 s₄ > (M+5)s₃ 検査 (各 M
  1,888 枚) + スポット v ∈ {80,120} + 最悪点 (2,2) ピン + 厳密
  margin 分数の記録 (7,560 チェック)。S4 は M=0 反証盤面の厳密値・
  v ∈ [5,60] 各 v の違反 c 構造ピン・a=6 margin トレンド (57
  チェック)。S5 は行0位数4梯子 d_{M+5}(0) のセンサス (M ∈ {0..8}・
  v ∈ [2,30] 全 c・4,292 枚走査) と違反リストのピン (9 チェック)。
  出力 JSON に全違反盤面・厳密 margin 分数・構造ピン文字列を記録。

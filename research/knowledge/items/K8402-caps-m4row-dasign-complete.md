---
id: K8402
title: "CAPS クロス除数問題 t=0 列の 2 変数完全符号地図: Theorem DA-SIGN-COMPLETE (全整数 a ≥ 6, v ≥ 2 で d_a(0)|(a,v) < 0 ⟺ v ≤ v†(a); v†(6)=7, v†(7)=4, v†(a)=3 (a ≥ 8)) — N-form (2v²(v+1)⁵·d_a(0)/a! = (v+1)^a·v³·R − v^a·(v+1)⁵·W) + R>0 証明書 + TRUNC 切り上げと G'>0 証明書 (m=4) による V4-DA-POS (a ≥ 8, v ≥ 4 で正) + T₆/T₇ 単変量族証明書 (a=6, v ≥ 8 / a=7, v ≥ 5 で正) + 有限 pin。K8389/K8400 の 5 例外盤面の理論的完結"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, two-variable-classification, exponential-polynomial, taylor-basis-certificate, binomial-truncation, k8401-stair-t0-extension, k8389-exception-boards, closed-form]
relations:
  - extends K8401
  - related K8389
  - related K8400
artifacts:
  - research/experiments/caps-m4row-dasign-20270101/README.md
  - research/experiments/caps-m4row-dasign-20270101/scripts/verify_dasign.py
  - research/experiments/caps-m4row-dasign-20270101/output/dasign_verification.json
  - research/experiments/caps-m4row-dasign-20270101/MANIFEST.sha256
scope: |
  K8401 STAIR-T0 は j = 1 で v ∈ {2,3}, a ≥ 6 の d_a(0) < 0 を全称確定した
  が、v ≥ 4 側の符号は K8400 の有限センサス (a ≤ 30 × v ≤ 30) と
  5 例外盤面 (6,4),(6,5),(6,6),(6,7),(7,4) の観測に留まっていた。
  本項目は v ≥ 2 全域で d_a(0)|(a,v) の符号を完全分類する 2 変数全称定理
  を確定し、t=0 列の「負の対角線」の理論化を完結する。

  **N-form (全称・代数恒等式)**: 全 a ≥ 6, v ≥ 2 で
  N := 2v²(v+1)⁵·d_a(0)/a! = (v+1)^a·v³·R(a,v) − v^a·(v+1)⁵·W(a,v)、
  R = a²v³−3a²v²−3a²v−a²+3av³+7av²+3av+a+4v⁴−12v³−16v²−28v−4、
  W = a²v−a²+av+3a+4v²−2v−2 (R, W は整数係数 2 変数多項式)。
  kit G2 が格子 [6,25]×[2,30] + 大粒点 (100,50), (30,60) で engine と
  完全一致 (N は整数)。v ∈ {2,3} でも成立 (導出は v ≥ 4 族だが恒等式は全域)。

  **Theorem DA-SIGN-COMPLETE (2 変数全称)**: 全整数 a ≥ 6, v ≥ 2:
  d_a(0)|(a,v) < 0 ⟺ v ≤ v†(a)、ただし v†(6)=7, v†(7)=4, v†(a)=3 (a ≥ 8)。
  すなわち負集合 = {v ∈ {2,3}, a ≥ 6} ∪ {(6,4),(6,5),(6,6),(6,7),(7,4)}
  — K8389/K8400 の 5 例外盤面とちょうど一致。
  証明 (3 部構成):
  (1) v ∈ {2,3}, a ≥ 6: 負 (K8401 STAIR-T0 j=1 の全称定理)。
  (2) a ≥ 8, v ≥ 4: 正 (V4-DA-POS)。R の (8,4) 基底 Taylor 展開は
      全係数非負・定数項 2612 > 0 → R > 0。二項定理の切り上げ
      (1+1/v)^a ≥ Σ_{i≤4} C(a,i)/v^i (切り捨て項は全て正・hand proof) と
      C(a,i) ≥ 0 から、G' := Σ_{i≤4} C(a,i)·R·v^{7−i} − v⁴(v+1)⁵·W に対し
      v⁴·N ≥ v^a·G'。G' は有理係数 (C(a,4) の 1/24) なので 24·G' を
      pin し、(8,4) 基底展開は全係数非負・定数項 259,768,320 > 0 →
      G' > 0 → N > 0 → d_a(0) > 0。m = 4 で発見 (m = 0..3 は失敗)。
  (3) a = 6, v ≥ 8 と a = 7, v ≥ 5: 正。d_6(0)|(6,v) = 360·v·T₆(v)、
      T₆ = 6v⁴−20v³−200v²−152v−34、T₆(v+8) 全係数非負・定数項 286 > 0。
      d_7(0)|(7,v) = 2520·v·T₇(v)、T₇ = 12v⁵+36v⁴−324v³−468v²−246v−46、
      T₇(v+5) 全係数非負・定数項 6524 > 0。正の前置係数を含め符号は
      T_a と一致。残る有限境界 (6, v ∈ 2..7), (7, v ∈ 2..4) は engine 完全
      pin (9 盤面の exact 値を kit G6 に固定)。

  **接続**: K8400 T0-BAND-EMPTY-IFF (t=0 負帯非空 ⟺ c_a(v) < 0) と組み
  合わせると、t=0 負帯の存在条件 c_a(v) < 0 の 2 変数完全地図が得られる
  (c_a(v) < 0 の v 境界が v† と一致することは K8400 T0-FLIPTIE の
  有限観測だが、d_a(0) < 0 ⟺ v ≤ v†(a) の全称化により a = 6, 7 を除き
  帯の第 1 項目の符号が全称で確定)。K8389 の 5 例外盤面は
  v ≥ 4 で d_a(0) < 0 となる唯一の盤面として理論的に完結。

  **副産物 (観測)**: v ≥ 4, a ≥ 8 では d_a(0) > 0 が「単純な 1 項支配」
  ではなく、(v+1)^a と v^a の指数差を 4 次切り上げで制御する構造。
  m = 4 が必要 (m ≤ 3 では G'_m の (8,4) 証明書が成立しない) ことは
  R の v⁴ 項 (4v⁴) と W の v² 項の釣り合いに対応。

evidence: |
  検証 kit research/experiments/caps-m4row-dasign-20270101/
  (README.md + scripts/verify_dasign.py + output/dasign_verification.json +
  MANIFEST.sha256): 6 ゲート ALL PASS (~0.3 秒)・決定論的
  (byte-identical 再実行 md5 一致確認)・stdlib のみ・完全数・fail-closed。
  G1-REG 348 (engine 回帰: LEAD-T0 恒等式 a≤20×v≤8・d_k≡0 (k≥a+2)・
  盤面恒等式 NumL_a(a,0,v)=0 (全 v)・NumL_a(a,1,v)=0 (v∈{2,3} のみ。
  (6,4),(6,5),(7,5) では退化により不成立 — K8401 と同一規約)・d_0(0)=0) /
  G2-NFORM 586 (N-form を格子 [6,25]×[2,30] + (30,4),(40,10),(60,6),(80,4),
  (100,50),(30,60) で Fraction 完全一致) / G3-RCERT (R の (8,4) 基底
  全係数非負・定数項 2612) / G4-TRUNC (comb 非負 1600 + 24·G' の多項式
  恒等式を 8×12 格子 [0,7]×[0,11] で確認 (次数 ≤6, ≤11 なので格子一致が
  恒等式を含意) + 24·G' の (8,4) 基底全係数非負・定数項 259,768,320) /
  G5-A67 (d_6(0)=360vT₆・d_7(0)=2520vT₇ を v ∈ [2,40] で engine と完全
  一致 + T₆(v+8) 定数項 286・T₇(v+5) 定数項 6524 の全係数非負) /
  G6-CENSUS 396 (格子 [6,25]×[2,20] + 大粒点 7 個で d_a(0) < 0 ⟺
  v ≤ v†(a) を完全確認 + 9 負盤面の exact 値 pin)。
  捏造テスト 4 種すべて fail-closed 確認: 24·G' 係数 48→47 で G4 FAIL・
  R 定数項 2612→2613 で G3 FAIL・(6,4) pin 値改変で G6 FAIL・R 係数
  −28→−27 で G2 FAIL (いずれも exit 1)。
  開示: 最初の verifier 実装で G' の係数抽出に int() 切り捨てを使い
  有理係数 (1/24 等) を破損したが、G4 の恒等式ゲートが即捕捉
  (G'(1,1) = −224 に対し破損テーブルは −223)。24·G' への置き換えで解決。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem DA-SIGN-COMPLETE は 2 変数全称定理。部品のエピステミック階層:
  (i) N-form は代数恒等式 (機械格子一致、多項式ゆえ有限格子で十分),
  (ii) R > 0・24·G' > 0・T₆ > 0・T₇ > 0 は完全整数機械検証付きの
  shifted-basis 証明書 (全係数非負 + 定数項正 → 対象領域で正、は
  hand-checkable な含意)、(iii) TRUNC 切り上げ (二項定理・切り捨て項正) と
  v⁴·N ≥ v^a·G' の代入は hand proof、(iv) v ∈ {2,3} 側は K8401 の全称定理
  を引用、(v) 有限境界 9 盤面は engine 完全 pin。
  主張は d_a(0) の符号のみに限定し、t ≥ 1 側や帯の下端 (k < a) には
  拡張しない (a = 6, 7 の v† 境界は d_a(0) そのものの符号)。
  verdicts は不消費。全行 adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。

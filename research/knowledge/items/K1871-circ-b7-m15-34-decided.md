---
id: K1871
title: K_circ(2,7,15) = 34 決定（34点 gen witness・三重検査済み・K1869 gen プロファイル予測 (6,8,0,0) の実証）・転置で K_circ(2,15,7) = 34・cross-b 埋め込みで (2,8,15)/(2,9,15)/(2,10,15) ≥ 34・b=7 deficit 帯の上端が m ≤ 14 に確定（m=14 T=33 が最後の未確定セルに）・(2,7,16) T=35 キャリブレーション完全再現（同一 seed・同一 iter 766,857・同一 witness）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, row-profile, sum2, witness, transpose-symmetry, cross-b-embedding, warm-start, negative-search]
aliases: [2715 34 decided, 2157 34 transpose, b7 deficit band upper end 14, gen witness profile 6800, round30 calibration reproduction]
relations:
- type: depends_on
  target: K1755
  note: 行対和予算定理 K_circ(2,b,m) ≤ min(3b+m−2, 2b+2m−3, 6b)。(2,7,15) は線形領域 (b+2=9 ≤ 15 ≤ 3b=21) で cap = 3b+m−2 = 34。witness 34 との一致が決定の本体
- type: depends_on
  target: K1759
  note: 安全集合の行サイズ ≤ 3（構造検査・プロファイル判定の根拠）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]。発見 witness は Sum2 = 26 = U−1 (U=27)・26 個 distinct
- type: depends_on
  target: K1858
  note: 転置対称性 τ(x,y,z)=(x,z,y)。K_circ(2,15,7) = K_circ(2,7,15) = 34
- type: related
  target: K1857
  note: cross-b 単調性。B(2,7,15) ⊂ B(2,8,15) ⊂ B(2,9,15) ⊂ B(2,10,15) の id 保存埋め込みで (2,8,15)/(2,9,15)/(2,10,15) ≥ 34
- type: extends
  target: K1868
  note: r27 の b=7 handover (m=14..17 hunt・中間セル) の takeover。m=16=35 決定 [K1868] に続き m=15 も予算等号 → r27 対抗予測 (b)「m=14 または m=15 の warm で witness 発見 → deficit 帯の上限が m=13 に確定 (m=14/15 は等号)」の前半が成立 (m=15 側)。帯の上端は m ≤ 14 に確定し、m=14 T=33 warm hunt が最後の未確定セルになる
- type: extends
  target: K1869
  note: cap プロファイル 2 分類定理の実証。(2,7,15) cap 34 の feasible プロファイルは gen (6,8,0,0) と full-cover (7,6,1,0) [K1869] の 2 つ。発見 witness は gen 側 (6,8,0,0)・Sum2 = U−1
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_15_34cap.json
  role: data
  note: 34点 witness（SA anneal_2bm_any2.js warm start warm27_7_15_T34_w33.json・seed 777・iter 630,750・gen プロファイル (6,8,0,0)・Sum2 = 26 = U−1）→ K_circ(2,7,15) = 34
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_15_7_34_transposed.json
  role: data
  note: τ(x,y,z)=(x,z,y) 転置 witness（catalog-free 検査 safe）→ K_circ(2,15,7) = 34
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_15_34_embed.json
  role: data
  note: cross-b 埋め込み → K_circ(2,8,15) ≥ 34。(2,9,15)/(2,10,15) の分は witness_2_{9,10}_15_34_embed.json
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2715_34.json
  role: verifier
  note: 主 witness の三重検査（catalog-free Fraction 全 C(34,4)=46,376 組 0 違反・カタログ交差 contained=0 (cat_2_7_15.json 165,796 quads)・構造 PASS・Sum2 26/27）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2715_family.json
  role: verifier
  note: 転置 + 埋め込み 4 witness の catalog-free Fraction 検査統合記録（全 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/family_r30.py
  role: code
  note: 転置・cross-b 埋め込み witness 生成器（id 保存・座標再構成）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/wcheck27.py
  role: code
  note: witness 三重検査器（round27 版を再利用）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_any2.js
  role: code
  note: SA 探索器（round27 版・warm start 対応）
- path: research/log/2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md
  role: log
  note: round30 実行ログ（handover takeover・キャリブレーション再現・m=15 発見・branch プロファイル定理・m=17/m=14 hunt 経過）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究。b=7 列の予算セル m=15 が
  34 点 witness の発見と cap 34 [K1755] との一致で決定。転置 [K1858] と
  cross-b 埋め込み [K1857] による即時帰結。b=7 deficit 帯 (予算不等号
  セルの帯) の上端が m ≤ 14 に確定し、m=14 T=33 が b=7 列の最後の
  未確定予算セルになる。あわせて (2,7,16) T=35 のキャリブレーション
  再現 (同一 seed・同一 iter・同一 witness) により SA パイプラインの
  決定論性を検証。
---

## 命題

**K_circ(2,7,15) = 34。** また K_circ(2,15,7) = 34（転置）・
K_circ(2,8,15) ≥ 34・K_circ(2,9,15) ≥ 34・K_circ(2,10,15) ≥ 34
（cross-b 埋め込み）。

## witness

34 点集合（B(2,7,15) の線形 id = x + 2y + 14z 表記）:
[1, 4, 9, 17, 23, 26, 32, 41, 46, 49, 50, 54, 56, 78, 83, 85, 89,
108, 117, 118, 128, 135, 150, 152, 157, 160, 168, 170, 175, 192,
193, 196, 202, 207]。

- **発見**: SA (anneal_2bm_any2.js) warm start (Sum2-perfect 構成
  warm27_7_15_T34_w33.json)・seed 777・iter 630,750・wall 28.7 秒。
- **三重検査 (全 PASS)**:
  1. catalog-free Fraction 全 4-subset 検査: C(34,4) = 46,376 組・
     forbidden (共円/共線) 0 (witness_check.py)。
  2. カタログ交差: cat_2_7_15.json (quads 165,796・N=210) との
     contained = 0 (wcheck27.py)。
  3. 構造検査: 行サイズ = 3,3,3,3,3,3,2,2,2,2,2,2,2,2 → プロファイル
     (n3,n2,n1,n0) = (6,8,0,0) = K1869 gen 予測 (m−b−2, 3b−m+2, 0, 0)
     = (6,8,0,0) に一致。Sum2 = 3·6+8 = 26 個 distinct・最大 27 ≤
     U = 2m−3 = 27 (使用 U−1・gen 型)。
- **決定**: cap [K1755 線形領域] = 3b+m−2 = 34 と witness 34 が一致 →
  K_circ(2,7,15) = 34。

## 即時帰結

1. **転置 [K1858]**: K_circ(2,15,7) = 34。行ベース cap (b=15) は
   3b+m−2 = 50 だが転置で 34 に sharpen。
2. **cross-b 埋め込み [K1857]**: B(2,7,15) ⊂ B(2,8,15) ⊂ … で
   (2,8,15), (2,9,15), (2,10,15) ≥ 34 (各 cap 37/40/43 に対する
   下界)。
3. **b=7 deficit 帯の上端**: m=15 が予算等号となり、r27 の対抗予測 (b)
   の m=15 側が成立。帯 (K < cap のセル) は m=9..13 確定分に加え
   上端が m ≤ 14 に。**m=14 T=33 (cap) が b=7 列の最後の未確定予算
   セル**（warm hunt 実行中・witness なら =33 で帯は m=9..13、
   陰性が続けば (2,7,14) ∈ {32,33}）。
4. **m=16 T=35 キャリブレーション完全再現**: 同一 catalog 再生成
   (quads 137,803/165,796/197,528/232,907・N=196/210/224/238 が
   r27 出版値と一致) の下、cold seed 424242 が r27 と同一 iter
   766,857 で同一 witness を再発見。SA (anneal_2bm_any2.js) の
   決定論性とパイプライン (catalog → warm → anneal → 三重検査) の
   完全性を検証。

## エピステミック整理

witness + cap 一致は厳密 (決定)。SA 陰性 (m=15 T=34 の cold 6 seed・
warm w11/w22/w44 計 7 run・best=1..3) はヒューリスティック・非証明
(発見済みなので moot)。11×11 空盤・19 roots は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行 (sandbox に repo checkout
なし・慣例開示)。

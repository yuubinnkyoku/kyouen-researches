---
id: K1876
title: K_circ(2,7,17) = 36 決定（36点 witness 2 本・三重検査済み・K1869 gen プロファイル予測 (8,6,0,0) の実証・Sum2 30 = U−1）・転置で K_circ(2,17,7) = 36・cross-b 埋め込みで (2,8,17)/(2,9,17)/(2,10,17) ≥ 36・b=7 行 m=15..17 は予算等号 (34/35/36) で確定し deficit 帯は m=9..14 に確定（m=14 は {32,33}・予想 32）・round30 一次予測「(2,7,17)=36」的中・2M 陰性 14 run は iteration budget アーティファクトと確定（4M run が同一 seed で 1.37M iter で発見・SA スケジュールの budget 依存）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, row-profile, sum2, witness, transpose-symmetry, cross-b-embedding, negative-search, sa-budget-artifact]
aliases: [2717 36 decided, 2177 36 transpose, b7 deficit band m9 m14, gen witness 8600, round30 primary prediction hit, 4M budget reversal]
relations:
- type: depends_on
  target: K1755
  note: 行対和予算定理 K_circ(2,b,m) ≤ min(3b+m−2, 2b+2m−3, 6b)。(2,7,17) は線形領域で cap = 3b+m−2 = 36。witness 36 との一致が決定の本体
- type: depends_on
  target: K1759
  note: 安全集合の行サイズ ≤ 3（構造検査の根拠）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3] (U=31)。両 witness は Sum2 30 = U−1 (slack 1)・30 個 distinct・max 31
- type: depends_on
  target: K1858
  note: 転置対称性 τ(x,y,z)=(x,z,y)。K_circ(2,17,7) = 36
- type: related
  target: K1857
  note: cross-b 単調性。B(2,7,17) ⊂ B(2,8,17) ⊂ B(2,9,17) ⊂ B(2,10,17) の id 保存埋め込みで (2,8,17)/(2,9,17)/(2,10,17) ≥ 36
- type: extends
  target: K1868
  note: r27 の b=7 handover の一次予測ターゲット。(2,7,16)=35 [K1868] に続き m=17 も予算等号 → r27 一次予測「≥2/4 セルで予算等号」が成立 (m=15/16/17 の 3 セル)
- type: confirms
  target: K1869
  note: cap プロファイル 2 分類定理の実証。(2,7,17) cap 36 の feasible プロファイルは gen (8,6,0,0) と full-cover (9,4,1,0) の 2 つ。発見 witness 2 本とも gen 側 (8,6,0,0)・Sum2 = U−1
- type: extends
  target: K1871
  note: b=7 行の予算等号帯 m=15..17 (34/35/36) が確定。deficit 帯は m=9..14 に確定し、b=7 行で残る未確定は m=10..13 の {cap−1, cap} 4 セル (SA 広範陰性・decide 待ち) と m=14 の {32,33} [K1875] のみ
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_17_36cap_s121212.json
  role: data
  note: 36点 witness その1（SA cold 4M iters・seed 121212・iter 1,370,123・gen プロファイル (8,6,0,0)・Sum2 30 = U−1）→ K_circ(2,7,17) = 36
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_17_36cap_s31337.json
  role: data
  note: 36点 witness その2（SA cold 4M iters・seed 31337・iter 1,368,064・独立 2 点集合・同プロファイル）。2 seed での独立発見
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2717_36.json
  role: verifier
  note: 2 witness の三重検査（catalog-free Fraction 全 C(36,4)=58,905 組 × 2・0 違反・カタログ交差 contained=0 (cat_2_7_17.json 232,907 quads) × 2・構造 PASS（行サイズ 8×3+6×2・Sum2 30 distinct・max 31 = U）× 2・verdict PASS × 2）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_17_7_36_transposed.json
  role: data
  note: τ(x,y,z)=(x,z,y) 転置 witness → K_circ(2,17,7) = 36
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_17_36_embed.json
  role: data
  note: cross-b 埋め込み → K_circ(2,8,17) ≥ 36。(2,9,17)/(2,10,17) の分は witness_2_{9,10}_17_36_embed.json
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2717_family.json
  role: verifier
  note: 転置 + 埋め込み 4 witness の catalog-free Fraction 検査統合記録（全 safe・C(36,4)=58,905 組 × 4・0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/family_r30.py
  role: code
  note: 転置・cross-b 埋め込み witness 生成器（id 保存・座標再構成）[K1871/K1875 と同一コード]
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/hunt_r30c.sh
  role: code
  note: laneC driver（4M 延長・resume-safe .done marker）。発見 run は laneCA e17_36_s{121212,31337}
- path: research/log/2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md
  role: log
  note: 発見経緯（2M 14 run 陰性 → 4M 延長で 2 seed 発見・基底相対陰性 [section 9] との対比・SA budget アーティファクトの確定）
scope: >-
  共円4点ゲームの 3D 箱 B(2,7,17) の容量決定。b=7 行の予算等号帯が
  m=15..17 に確定し、deficit 帯 m=9..14 と分離された。2M iters の
  広範陰性 (cold 6 + warm 8) が 4M run で同一セルに witness 2 本を
  生んだことで、round25 の教訓「短バジェット陰性は iteration budget の
  アーティファクト」が cap セルでも確定した（SA スケジュールは
  budget に依存し同 seed でも軌道が変わる）。m=14 の {32,33} が
  b=7 行の最後の未確定予算セル。
---

## 命題（K_circ(2,7,17) = 36 決定）

### 主張

1. **K_circ(2,7,17) = 36**（2 独立 witness・三重検査 PASS・cap 36 [K1755] と一致）。
2. K_circ(2,17,7) = 36（転置 [K1858]）。
3. K_circ(2,8,17), K_circ(2,9,17), K_circ(2,10,17) ≥ 36（cross-b 埋め込み [K1857]）。
4. 両 witness の行プロファイルは (n3,n2,n1,n0) = (8,6,0,0) = K1869 gen 予測
   (m−b−2, 3b−m+2, 0, 0)・Sum2 30 = U−1 (U=31)。
5. b=7 行の予算等号帯は m=15..17 (34/35/36)、deficit 帯は m=9..14
   （m=14 は {32,33} [K1875]・予想 32・m=10..13 は {cap−1, cap} で SA 広範陰性）。

### 証明スキッチ

witness は B(2,7,17) 内の 36 個の格子点で、catalog-free Fraction 検査
（全 C(36,4)=58,905 組）で forbidden 0。カタログ (cat_2_7_17.json・232,907 quads)
との交差 0。構造検査（行サイズ ≤ 3 [K1759]・Sum2 pairwise distinct
⊆ [1,31] [K1848]）PASS。よって 36 点安全集合が存在し K ≥ 36。
上界は [K1755] の cap 36。∎

### 発見経緯と方法論的帰結

- 2M iters では cold 6 seed + full-cover warm 8 run の計 14 run が全陰性
  (best 1..6) だった (round30 本編 + laneA)。
- 4M 延長 (laneC・README round30 経過に登録済み) の cold run で
  seed 121212 (iter 1,370,123) と seed 31337 (iter 1,368,064) が独立に
  witness を発見。**同一 seed s121212 が 2M run では陰性 (best=3) だった**
  ことから、SA のアニーリングスケジュールは総 iteration budget に依存し
  （(2,7,16) の同一 seed 同一 iter 再現 [round30 キャリブレーション] は
  budget が同一の場合の決定論性）、短バジェット陰性はアーティファクト
  と確定。round25 の (2,8,12) T=32 教訓 (1.2-2M 不発 → 4M 発見) の再現。
- 基底相対完全列挙の陰性 (section 9: 35-embed k1/k2 極大・remove-1 add-2
  0・34/32-embed チェーン死亡) は witness の非存在を意味しないことが
  実証された（実際の witness は既知 witness と共有点 ≤ 33 の位置にある）。

### エピステミック状態

- 決定 (witness + cap) は厳密。
- m=14 = 32 は予想（SA 陰性 + 基底相対陰性はヒューリスティック）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
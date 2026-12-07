---
id: K1792
title: 平面 K_2D(7,13)=19 の確定。k=3a−1 ペア列モード c=0..3 の完全列挙（計 12,008,888,596 nodes 全 found:false）と k=19 SA witness（Fraction 検査 3876 組 0違反）。a=7 列 m=13..16 が 19,20,20,21 に完結し、3a−1 での値の停滞（(7,14)=(7,15)=20）が a=7 の構造的特徴として確定
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, decision-procedure, exhaustive-enumeration, sa-heuristic]
aliases: [k2d 7x13 = 19, k2d 7x13 exact, pair column mode c0-c3, a7 column stall, sa plateau not proof]
relations:
- type: extends
  target: K1791
  note: K1791 観測節の「(7,13) k=20 進行中（c=0・c=1 found:false）」を完走させ、c=0..3 全陰性で K_2D(7,13)≤19 を確定。k=19 witness と合わせ =19。a=7 列の線形域観測を m=13 まで拡張
- type: extends
  target: K1790
  note: a=7 列（m_stab(7)=16・K1790）の飽和近傍 4 連続値 (7,13)..(7,16)=19,20,20,21 が確定。停滞は 3a−1 の重複（(7,14)=(7,15)=20）で、a=6 列（15,16,17,18・停滞なし）との対照を確定
- type: depends_on
  target: K1758
  note: 2D 予算定理・行間対和補題（C2）・列/行キャップの必要条件を列挙の枝刈りで使用
- type: depends_on
  target: K1759
  note: 3軸対和非交補題の c=1 平面インスタンス（C1・C2）
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_t713_c0.json
  role: data
  note: (7,13) k=20 P-mode c=0 found:false・3,736,507,710 nodes
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_t713_c1.json
  role: data
  note: (7,13) k=20 P-mode c=1 found:false・3,210,321,478 nodes
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_t713_c2.json
  role: data
  note: (7,13) k=20 P-mode c=2 found:false・3,110,420,534 nodes（280s incarnation resume で完走）
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_t713_c3.json
  role: data
  note: (7,13) k=20 P-mode c=3 found:false・1,951,638,874 nodes。4ラン計 12,008,888,596 nodes 全 found:false → K_2D(7,13) ≤ 19
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x13_k19_s1.json
  role: data
  note: (7,13) k=19 SA seed 1 found:false best_score 1（120s・1,302,913 moves）。seed 2・3 も同梱、いずれも best_score 1 停滞
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x13_k19_s4.json
  role: data
  note: (7,13) k=19 SA seed 4 found:true・witness 発見（110.8s・864,427 moves）→ K_2D(7,13) ≥ 19。s1-s3 停滞直後の発見で「SA 停滞は非存在の証拠にならない」K1791 教訓の再実証
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_7x13_k19_s4.json
  role: data
  note: k=19 witness [0,2,6,12,13,15,16,23,29,47,54,59,70,74,80,81,83,85,88]（box [7,13,1]・id=x+7y）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_7x13_k19_s4.json
  role: data
  note: witness の catalog-free Fraction 検査。C(19,4)=3876 組・0違反・safe:true
scope: >-
  平面格子 {0..6}×{0..12}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズ K_2D(7,13)=19 の確定。k=3a−1=20 の列構造強制
  （1ペア列+6トリプル列）と x 反射軌道被覆 c=0..⌊(a−1)/2⌋=3 による
  完全列挙（4ラン・計 12,008,888,596 nodes・全 found:false）と、
  k=19 SA witness の catalog-free Fraction 検査による厳密値。
  a=7 列 m=13..16 の4連続確定値 19,20,20,21 と 3a−1 停滞の確定。
---

## 主張

1. **K_2D(7,13) = 19**（新厳密値）。上界: k=20 の完全列挙。列キャップ ≤3
   と鳩の巣により k=3a−1=20 点安全集合の列構造は「1ペア列 + 6トリプル列」
   に強制される（列不足和 = 21−20 = 1）。x 反射 x→6−x はペア列 c を
   6−c に写すので、P モード c=0,1,2,3（=⌊(a−1)/2⌋）の4ランで各反射
   軌道を少なくとも1回被覆する（過被覆は健全）。4ランすべて
   found:false（c=0: 3,736,507,710 / c=1: 3,210,321,478 /
   c=2: 3,110,420,534 / c=3: 1,951,638,874 nodes・計
   12,008,888,596 nodes）→ 20点安全集合は存在しない → K_2D(7,13) ≤ 19。
   下界: k=19 witness
   `[0,2,6,12,13,15,16,23,29,47,54,59,70,74,80,81,83,85,88]`
   （SA seed 4・110.8s・864,427 moves・box [7,13,1] id=x+7y）。
   catalog-free Fraction 検査 C(19,4)=3876 組 0違反 → K_2D(7,13) ≥ 19。
2. **a=7 列の飽和近傍が完結**: (7,13)=19, (7,14)=20, (7,15)=20,
   (7,16)=21（K1790/K1791 と本項目の合成）。増分は +1, 0, +1 で、
   停滞は 3a−1 の値の重複（(7,14)=(7,15)=20）として現れる。
   対照的に a=6 列の飽和近傍 (6,10)..(6,13)=15,16,17,18 は増分
   +1,+1,+1 で停滞なし。**飽和手前の停滞の有無は a 依存**であり、
   素朴な平行移動予想（全 a で m_stab−3..m_stab が 3a−3..3a に
   1刻み）は a=7 で反例（K1791 の観測を確定値で補強）。
3. **SA 停滞の非情報性の再実証**: (7,13) k=19 の SA は seed 1-3 が
   すべて best_score 1 で 120s 停滞した直後、seed 4 が 110.8s で
   witness を発見した。（7,14) k=20（7 seed 停滞後に列挙が発見・K1791）
   と (6,10) k=16（停滞して本当に非存在・K1791）と合わせ、
   SA best_score 1 停滞は存在・非存在のいずれの証拠にもならない。

## 方式

- 上界は pack_enum3.js P モード（K1791 と同一コード・同一被覆論法）。
  (4,7) 交叉検証で P モードの陰性意味論（found:false ⟺ 非存在）は
  構造仮定なしブートフォースと照合済み（K1791 主張7）。
  catalog は 7×13（sha256 pin・catalog/box mismatch guard 付き）。
- c=2・c=3 は 280s incarnation の resume loop で完走（checkpoint
  resume の妥当性は K1784 の較正で fresh/resume nodes/dead 完全一致を
  確認済みの仕組み）。
- 下界 witness は hunt20_sa.js（K1790 出版コード）で発見し、
  verify_witness.py（Python/Fraction・列挙器とコード非共有）で検証。

## エピステミック状態

K_2D(7,13)=19 は有限完全列挙（上界）と Fraction 検査 witness（下界）の
一致による厳密値。依存は K1758/K1759 出版補題（全称証明+機械検証済み）と
K1791 の交叉検証済み列挙意味論。SA はヒューリスティック。標準 11×11 空盤・
19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は全時点
UNKNOWN・verdict 不消費。check.py/build.py 未実行（sandbox に repo 全体
なし・慣例開示）。

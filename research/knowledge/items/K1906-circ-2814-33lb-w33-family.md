---
id: K1906
title: K_circ(2,8,14) ≥ 33 — K1901 の W33 witness の m-単調埋め込みによる b=8 列 m=14 セル {32..36} → {33..36} 更新 + m-単調補題（K_circ(2,b,m') ≥ K_circ(2,b,m) for m ≤ m'）の明示的定式化 + 12箱 frontier family（恒等埋め込み b∈{8,9,10}×m∈{13,14} と転置 b∈{13,14}×m∈{8,9,10}・全12 witness が catalog-free Fraction 検査 safe・合計 491,040 quad 0 違反・構造必要条件は全12箱で自分の箱フレームにおいて PASS）+ 帯帰結 K_circ(2,b,m) ≥ 33 for all b ≥ 8, m ≥ 13 and all b ≥ 13, m ≥ 8
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, m-monotonicity, cross-b-embedding, transpose-symmetry, lower-bound, witness, family, column-bounds]
aliases: [2814 33 lower bound, m-monotone lemma, W33 family, frontier cells, 2814 cell update]
relations:
- type: depends_on
  target: K1901
  note: 33点 witness W33 ⊂ B(2,8,13) が family の唯一の源。恒等写像による (2,8,13) 再生成が元 witness と一致することで generator の自己検査
- type: depends_on
  target: K1857
  note: cross-b 単調性 K_circ(2,b',m) ≥ K_circ(2,b,m) for b ≤ b'。b 方向の埋め込みに使用
- type: depends_on
  target: K1858
  note: 転置対称性 τ(x,y,z)=(x,z,y)。転置6箱の生成に使用
- type: depends_on
  target: K1755
  note: 予算定理 cap = min(3b+m−2, 2b+2m−3, 6b)。各セルの上界の算出に使用
- type: related
  target: K1875
  note: (2,8,14)/(2,9,14)/(2,10,14) ≥ 32（(2,7,14) 32点 witness の cross-b）が従来の下界。(2,8,14) は本項目で 33 に更新
- type: related
  target: K1871
  note: (2,8,15) ≥ 34（(2,7,15)=34 の cross-b）。m=15 以上は本項目の帯では改善にならない（既知下界が 33 を超える）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_14_33_embed.json
  role: certificate
  note: (2,8,14) 33点 witness（W33 の m-単調埋め込み・主対象）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_13_33_embed.json
  role: certificate
  note: (2,9,13) 33点 witness（cross-b・初の明示下界）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_14_33_embed.json
  role: certificate
  note: (2,9,14) 33点 witness（cross-b・従来 ≥32 から更新）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_13_33_embed.json
  role: certificate
  note: (2,10,13) 33点 witness（cross-b・初の明示下界）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_14_33_embed.json
  role: certificate
  note: (2,10,14) 33点 witness（cross-b・従来 ≥32 から更新）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_13_8_33_transposed.json
  role: certificate
  note: (2,13,8) 33点 witness（W33 の転置・未追跡セルに初の明示下界）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_14_8_33_transposed.json
  role: certificate
  note: (2,14,8) 33点 witness（(2,8,14) 埋め込みの転置）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_13_9_33_transposed.json
  role: certificate
  note: (2,13,9) 33点 witness
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_14_9_33_transposed.json
  role: certificate
  note: (2,14,9) 33点 witness
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_13_10_33_transposed.json
  role: certificate
  note: (2,13,10) 33点 witness
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_14_10_33_transposed.json
  role: certificate
  note: (2,14,10) 33点 witness
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_13_33_embed.json
  role: verifier
  note: generator 恒等写像の自己検査出力（witness ids が K1901 の W33 と完全一致）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_33_family_12boxes.json
  role: verifier
  note: 12 witness の catalog-free Fraction 検査統合記録（各 C(33,4)=40,920 組・合計 491,040 組・forbidden 0・全 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/family_r35.js
  role: code
  note: family 生成器（W33 から恒等埋め込み・転置で12箱の witness を生成・座標範囲・重複・恒等自己検査込み）
- path: research/log/2026-12-08-dimcirc-round35e-2814-33lb-family.md
  role: log
  note: 経緯（環境リセット誤検知からの復帰・frontier 細胞の特定・family 生成と検査）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における (2,8,14) セルの下界
  更新と、m-単調埋め込み補題の明示的定式化。K1901 の 33点 witness W33 から
  恒等埋め込み（cross-b [K1857]・m-単調）と転置 [K1858] で12箱の frontier
  family を生成し、全 witness を catalog-free Fraction 検査で検証。
  b=8 列は m=11 {29..33}・m=12 {32..34}・m=13 {33..35}・m=14 {33..36}・
  m=15 ≥34 となり、m=13/14 の下界が隣接セルと揃う。帯帰結として
  K_circ(2,b,m) ≥ 33 が b ≥ 8, m ≥ 13 および b ≥ 13, m ≥ 8 の全セルで
  成立する。11×11 空盤・19 roots には影響しない。
---

## 結果

**(1) m-単調補題（明示的定式化・厳密）**: m ≤ m' に対し
K_circ(2,b,m') ≥ K_circ(2,b,m)。

*証明*: B(2,b,m) = {0,1}×{0..b−1}×{0..m−1} ⊂ B(2,b,m') は座標集合
としての包含。安全集合 S ⊂ B(2,b,m) の禁じられた 4 点部分集合
（4点共線 or 4点共円）は4点の座標のみで決まり、ambient な箱に依存
しない。よって S は B(2,b,m') 内でも安全。∎

この補題は worklist などで暗黙に使われてきた（例: 「B(2,5,9)⊂
B(2,5,10) と (2,5,9)=22 の埋め込みで T≤22 は自明陽性」）が、
cross-b 単調性 [K1857]・転置対称性 [K1858] と対になる明示的な
K項目での定式化は本項目が初めて。

**(2) (2,8,14) 下界更新（厳密）**: K_circ(2,8,14) ≥ 33。witness は
W33 [K1901] の B(2,8,14) 内 m-単調埋め込み（座標そのまま・id 再符号化）。
セル {32..36} [K1875 + K1755 cap] → **{33..36}**。cap 36 [K1755]
= min(3·8+14−2, 2·8+2·14−3, 6·8) は不変。

**(3) 12箱 frontier family（厳密）**: W33 から次の12箱の 33点 witness を
生成し、すべて catalog-free Fraction 検査（各行内の全 C(33,4)=40,920 組・
合計 491,040 組・forbidden 0）で safe を確認:

| box | 生成法 | 従来の出版下界 | 新セル |
|---|---|---|---|
| (2, 8,14) | m-単調埋め込み | ≥32 [K1875] | **{33..36}** |
| (2, 9,13) | cross-b 埋め込み | 未追跡 | **{33..38}** |
| (2, 9,14) | cross-b 埋め込み | ≥32 [K1875] | **{33..39}** |
| (2,10,13) | cross-b 埋め込み | 未追跡 | **{33..41}** |
| (2,10,14) | cross-b 埋め込み | ≥32 [K1875] | **{33..42}** |
| (2,13, 8) | 転置 τ | 未追跡 | **{33..39}** |
| (2,13, 9) | 転置 τ | 未追跡 | **{33..41}** |
| (2,13,10) | 転置 τ | 未追跡 | **{33..43}** |
| (2,14, 8) | 転置 τ | 未追跡 | **{33..41}** |
| (2,14, 9) | 転置 τ | 未追跡 | **{33..43}** |
| (2,14,10) | 転置 τ | 未追跡 | **{33..45}** |
| (2, 8,13) | 恒等（自己検査） | =33 [K1901] | {33..35}（不変）|

上界はすべて K1755 cap = min(3b+m−2, 2b+2m−3, 6b)。

**(4) 帯帰結（厳密）**: 補題 (1) と cross-b 単調性 [K1857]・転置
[K1858] の合成で、**K_circ(2,b,m) ≥ 33 が (b ≥ 8 かつ m ≥ 13) または
(b ≥ 13 かつ m ≥ 8) を満たす全ての (b,m) で成立する**。ただし
b ≥ 8, m ≥ 15 の帯では既知の下界がより強い場合がある
（例: (2,8,15) ≥ 34 [K1871]）。改善になるのは上表の frontier 12箱
（(2,8,13) を除く11箱）である。

### 検証

- **生成器の自己検査**: family_r35.js は恒等写像で (2,8,13) を再生成し、
  witness ids が K1901 の W33 と完全一致することを確認（埋め込み・
  転置・id 再符号化パイプラインの誤り検出）。
- **catalog-free Fraction 検査** [witness_check.py]: 12 witness すべて
  safe（各 40,920 組・合計 491,040 組・rank ≤ 1 共線と rank 3 非共面は
  安全・rank 2 は 3×3 小行列全消滅で共円判定）。witness_check.py は
  box パラメータで id を復号するが、幾何判定自体は箱に依存しないため、
  この検査は埋め込みの正しさ（座標保存・範囲内・重複なし）と安全性の
  両方を検証する。
- **構造必要条件** [K1759/K1848]: 行サイズ ≤ 3・行内 pair-sum distinct
  ⊆ [1, 2m−3] が全12箱で自分の箱フレームにおいて PASS
  （転置箱では 24 行中 11 sum 使用と余裕が大きい。必要条件の必要性が
  安全性から従うことと整合）。

## 構造の観察

- W33 は元フレームで Sum2 20/23（slack 3）だが、転置箱 (2,13,8) では
  Sum2 11/13（slack 2）・24 行中 13 行が空きと、フレーム依存の
  必要条件の見え方が大きく変わる。同一の点集合が両フレームで安全な
  ことから、Sum2 予算の「消費」は witness の向き依存の記述であって
  不変量ではない（観察・2フレーム）。

## エピステミック状態

- (1)〜(4) は埋め込み論法と witness 検査による厳密な結果。
  (2,8,14) の T=34/35/36 の存在・非存在は主張しない
  （セル {33..36} のまま）。
- (2,8,12) T=33 の full-cover warm SA・(2,8,13) T=34 の cold SA は
  ヒューリスティックで継続中・本項目の帰結とは独立。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=8 列の現況 [本項目後]: m=8 {25..29}・m=9 {27..31}・m=10 {28..32}・
  m=11 {29..33}・m=12 {32..34}・m=13 {33..35} [K1901]・
  m=14 **{33..36}**（本項目）・m=15 ≥34 [K1871]。

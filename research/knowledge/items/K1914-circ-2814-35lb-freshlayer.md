---
id: K1914
title: K_circ(2,8,14) ≥ 35 決定 — K1913 の 34点 witness の m 単調埋め込みへの k=1 完全列挙（Sum2 フィルタ・190点中3候補）で新レイヤー点 (0,3,13)=id 214 が唯一の安全拡張であり 35点 witness S35 を得る・三重検査済み（catalog 206,632 quads viol=0・catalog-free Fraction C(35,4)=52,360 組 0 違反・maxRow=3・Sum2 23/25 clean）・セル {34..36} → {35..36}・S34 は B(2,8,13) 内で 35-完全不活性（k=1: 174点中 feasible 1・viol=5）・S35 は B(2,8,14) 内で 36-完全不活性（k=1: 189点中 feasible 1・viol=5）・b=8 列は m=12/13/14 で K ∈ {m+21, m+22} のパターンに・(2,8,14) catalog は新規再生成（(2,8,13) の 169,948 quads がすべて含まれることを確認・禁形の箱非依存性と整合）
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, lower-bound, witness, edit-neighborhood, inertness, m-monotone]
aliases: [2814 35 witness, fresh-layer extension, b8 column pattern]
relations:
- type: depends_on
  target: K1913
  note: base witness（34点・B(2,8,13)）とその m 単調埋め込み。k=1 列挙の出発点
- type: depends_on
  target: K1755
  note: cap(2,8,14) = 36 がセル上界。Sum2/行 cap 必要条件が k=1 列挙の完全性を保証
- type: related
  target: K1906
  note: m 単調性 lemma の適用例がさらに1つ（34点埋め込み）と、本項目の新レイヤー拡張（単調性の下界を k=1 列挙で上回る例）
- type: related
  target: K1909
  note: 「既知 witness の k=1 完全列挙で安全拡張を探す」キャンペーンの直接応用（K1909 は (2,8,12) 33点 witness で不活性だったが、本項目は新レイヤー点で拡張に成功）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_14_35_from_34sa.json
  role: certificate
  note: 35点 witness（box [2,8,14]・witness 35 ids・source: K1913 witness + 214 via k=1・catalog_viol 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_8_14_35_from_34sa.json
  role: verifier
  note: witness_check.py catalog-free Fraction 検査（C(35,4)=52,360 組・forbidden 0・safe true）+ (2,8,14) catalog の (2,8,13) quads 完全包含チェック（169,948/169,948・欠落 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_14_from_34sa.json
  role: data
  note: B(2,8,14) k=1 完全列挙（feasible 3/190・safe 1 = +214・次点 +209 viol=3・+55 viol=5）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_14_from_35sa.json
  role: data
  note: S35 の k=1 完全列挙（feasible 1/189・safe 0・+55 viol=5）→ 36-完全不活性
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enumerate_2_8_13_from_34sa.json
  role: data
  note: S34 の B(2,8,13) 内 k=1 完全列挙（feasible 1/174・safe 0・+55 viol=5）→ 35-完全不活性
- path: research/log/2026-12-08-dimcirc-round37-2813-misses2-shell.md
  role: log
  note: 経緯（§16・K1913 出版後の新レイヤー拡張キャンペーン）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=8 列 m=14
  セルの下界更新。{34..36} から {35..36} に狭まり、b=8 列は
  m=12 {33..34}・m=13 {34..35}・m=14 {35..36} とすべて
  K ∈ {m+21, m+22} の2値セルになる。11×11 空盤・19 roots には
  影響しない。
---

## 結果

**(1) 下界更新（厳密）**: K_circ(2,8,14) ≥ 35。K1913 の 34点
witness を id 保存で B(2,8,14) に埋め込み（catalog viol=0 を再確認
・m 単調性 [K1906]）、k=1 完全列挙（Sum2/行 cap 必要条件
[K1755] で 190 非 witness 点中 3 候補まで刈り込み）:

| add | 座標 | viol |
|---|---|---|
| 214 | (0,3,13) | **0** |
| 209 | (1,0,13) | 3 |
| 55 | (0,7,3) | 5 |

新レイヤー点 (0,3,13) が唯一の安全拡張で 35点 witness S35 を得る。
三重検査: (a) catalog（206,632 quads・viol=0）・(b) witness_check.py
catalog-free Fraction（C(35,4)=52,360 組・forbidden 0・safe true）・
(c) maxRow=3・Sum2 pairwise distinct 23/25・max 23 ≤ U=25。
セル {34..36} → **{35..36}**（cap 36 [K1755/K1906] は不変）。

**(2) 不活性（厳密・完全列挙）**:

- S34 は B(2,8,13) 内で 35-完全不活性（k=1: 174 点中 Sum2
  feasible は +55 の1点のみ・viol=5）[K1913 witness の剛性]。
- S35 は B(2,8,14) 内で 36-完全不活性（k=1: 189 点中 feasible
  は +55 の1点のみ・viol=5）。T=36 は S35 を含まない集合のみが残る。

**(3) b=8 列のパターン（観察）**: m=12 {33..34} [K1909]・
m=13 {34..35} [K1913]・m=14 {35..36} [本項目] と、3 セル連続で
**K ∈ {m+21, m+22}**。cap = m+22 [K1755] と下界 m+21 が
並走。各セルの残る問いは「cap 等号の 2m+11 点 witness が
あるか」に単一化された。

### 列挙の完全性と検証

- k=1 列挙は Sum2/行 cap 必要条件 [K1755] のみで枝刈り
  （safe ⇒ Sum2-clean なので過剰除去なし）。
- (2,8,14) catalog は本 round で新規再生成（box_catalog.js・
  224 点・206,632 quads）。**(2,8,13) catalog の 169,948 quads が
  すべて含まれることを確認**（禁形は 4 点のみの性質で箱に依存
  しないので、下位盤の quads は上位盤に必ず現れる・欠落 0）。
  r28 の双方向全照合済み (2,8,13)/(2,8,12) catalog と同じ
  生成器による。
- ≥35 の主張自体は catalog に依存しない（witness_check.py の
  catalog-free 完全幾何検査のみで成立）。

## エピステミック状態

- 下界 ≥ 35 は witness の三重検査で厳密。T=36 の存在・非存在は
  主張しない（セル {35..36}）。T=36 が存在すれば cap 等号で
  K=36・0 解なら K=35 が確定する。
- {m+21, m+22} パターンの一般化（m ≥ 15 や b ≠ 8）は観察・
  非主張。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
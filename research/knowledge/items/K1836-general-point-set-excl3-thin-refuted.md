---
id: K1836
title: K1834定理3（全類サイズ≤3⟹count m−1⟹count m−3）の反証と薄類内反例の完全分類 — 対角二重単独極値（DC構造）⟺薄類反例（証明付き）・第4 witness P10（m=10・スペクトラム[0,m]∖{m−3}）・薄類m=10反例は18圧縮類行列=6二面体類型（完全列挙）・全m≥10で薄類反例が存在（構成定理T4）・m=11全数538・m=12全数14,424・m=13全数390,992（全検証）・m=14全数10,974,444・N(15)=323,120,692・N(16)=10,024,170,768・N(17)=328,054,694,384（DCブロック列挙+列状態DP）・周辺類≤3緩和版も否定・6×6完全列挙6,200万検査で同値性違反0
kind: proposition
status: proved
topics:
- geometry
aliases: [thin-class excl3 refutation, DC structure, diagonal double lone corners, K1834 theorem 3 refuted]
relations:
- type: refutes
  target: K1834
  note: K1834 定理3「全 x類・全 y類サイズ ≤ 3 ⟹ count m−1 ⟹ count m−3（矩形窓）」を反例で否定。witness P10（m=10・全類 ≤ 3・スペクトラム {0..6,8,9,10} で 7=m−3 のみ欠落）。「反例は必ずサイズ ≥ 4 の類を持つ」タイトness主張も否定（P10 の最大類は 3）。K1834 定理1・定理2（m*=10）は不影響（P10 は第4の非同型 m=10 witness として追加）
- type: related
  target: K1833
  note: 予想3の決着は K1834 のまま。本項は「正しい修正版」の境界を確定: 薄類では DC構造（対角二重単独極値+第2類=3）があるときちょうど含意が破れる
- type: related
  target: K1829
  note: 補題B'（任意窓で count m−1 ⟺ 単独極値）の両方向を明示的に使用。剥離補題C（K1834経由）が⟹方向証明の主武器
- type: related
  target: K1830
  note: lo円補題1（類サイズ 0/2・接点のみ1）はDC構造を排除する（対角2隅+第2類3が円では起これない）ため、lo円の m−1⟹m−3 は定理T3の帰結として再説明可能
- type: related
  target: K1837
  note: 2-thin系（全類 ≤2 なら反例なし）はT3+DC第2類条件からの直接送。N(m) 計数延長は後続実験 general-point-set-excl3-thin-counting-20261208
artifacts:
- path: research/experiments/general-point-set-excl3-thin-20261208/README.md
  role: proof
  note: 定理T1（K1834定理3反証・witness P10）・定理T2（DC構造十分条件・証明）・定理T3（薄類内 反例⟺DC構造・証明）・補題L10（m=10 は r,s≤6 で全数列挙可能）・ケースA/B・第2類解析・witness・族の構造、事故記録の正本
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/thin_excl3_check.py
  role: verifier
  note: Python 主系。witness スペクトラル2方法一致・5×5 完全列挙 m=5..11（Gosper・プレフィルタ薄類∧単独極値）で m≤9 反例0 の再確認と薄類内同値性検証・thin 反例全数リスト
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/thin_excl3_indep.js
  role: verifier
  note: JS 独立実装（仕様のみ再実装）。6×6 完全列挙 m=10,11（行mask DFS・割り当てなし葉パイプライン）。m=10: 148,284,540 薄類行列・28,879,332 検査・薄類反例 128・同値性違反 0
- path: research/experiments/general-point-set-excl3-thin-20261208/output/thin_excl3_check_out.json
  role: data
  note: 主系全出力（witness・族・5×5 m=5..11 完全列挙・thin 反例リスト）
- path: research/experiments/general-point-set-excl3-thin-20261208/output/thin_excl3_indep_out.json
  role: data
  note: JS 全出力（witness・6×6 m=10,11 列挙・thin 反例リスト）
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/dc_block_enum.py
  role: verifier
  note: follow-up 検証器。DCブロック全列挙（m=10,11,12）と定理T4 レシピの m=10..60 構成検証（block_ok 不変量検査込み・51/51）
- path: research/experiments/general-point-set-excl3-thin-20261208/output/dc_block_enum_out.json
  role: data
  note: follow-up 全出力（ブロック数・行列数 N(10)=18, N(11)=538, N(12)=14,424・by_rs 内訳・T4 レシピ検証）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/README.md
  role: proof
  note: 計数延長の正本。N(13)=390,992（JS DFS 全検証 + 公表系 Py DFS 全検証の二重全検証・重複0・by_rs 完全一致）・N(14)=10,974,444（sample 検証）・N(15)..N(17)（列状態DP・2言語一致）・二面体類型数 m=12:1,934・m=13:49,402・DPキャップ判定バグの事故記録
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_block_enum2.js
  role: verifier
  note: JS DFS 独立再実装（T=8..11 full・T=12,13 sample）。T=8,9,10 は公表値と完全一致で較正（blocks・matrices・by_rs・類型数6/22・m=11 r,s≤6=130）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_count.js
  role: verifier
  note: 列状態DP（列個数2ビットパック・予算枝刈り・ペア完成キャップ判定）。DFSとは独立アルゴリズムで T=8..15 を計数
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_count.py
  role: verifier
  note: 列状態DPの Python 実装。T=8..14 で JS DP と完全一致（T=13: 161,560,346・T=14: 5,012,085,384）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/py_dfs_T11.py
  role: verifier
  note: 公表系 dc_block_enum.py の単T制限版。T=11 全行列 390,992 を全検証（fail 0・重複 0・by_rs JS と完全一致）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output
  role: data
  note: 全出力（js_T8..T11 full・js_T12/T13 sample・js_dp_T8_15・py_dp_8_14・py_dfs_T11・twocorr_50k）
---

# K1834定理3の反証と薄類内反例の完全分類（DC構造定理）

## 命題

1. **定理T1（反証）**: K1834 定理3は偽。薄類（全 x類・全 y類サイズ ≤ 3）
   で count m−1 を実現し count m−3 を実現しない点集合が存在する。
   最小は m = 10:
   **P10 = {(0,0)} ∪ ({1,2,3}²∖{(2,2)}) ∪ {(4,4)}**
   （x類・y類サイズ (1,3,2,3,1)、スペクトラム {0,1,2,3,4,5,6,8,9,10}、
   7 = m−3 のみ欠落）。P10 は K1834 witness W10/W10B/W10C と
   類サイズ多重集合が異なる第4の非同型 m=10 witness。
2. **定理T2（DC構造十分条件・証明付き）**: 4端類がすべて単独で
   対角隅配置（x_min 側点 p と x_max 側点 v の y が両端で交差しない
   対角）かつ4つの第2類がすべて ≥ 3 なら、フレームサイズは
   {0,1,2} ∪ [4,m] に限られ反例（m−1 と m−2 は実現）。
   薄類を要求しない（内部類は任意）。
3. **定理T3（薄類完全分類・証明付き）**: 薄類では
   **反例 ⟺ DC構造（第2類 = 3 ちょうど）**。
   帰結: K1834 定理3の正しい修正版は「薄類かつDC構造なしなら含意は真」。
   前実験残課題②（周辺類のみ ≤ 3 への緩和）も否定: P10 の周辺類は
   すべてサイズ1。
4. **系C10（薄類 m=10 反例の完全分類・機械実測）**: 6×6 完全列挙により
   薄類 m=10 反例は圧縮類行列で **ちょうど18個・二面体同型でちょうど6類型**
   （グリッド実現 128 = 各行列が C(6,r)·C(6,s) 個の実現を持つことで整合。
   5×5 内は P10 とその鏡映の2集合のみ）。m=11 は r,s ≤ 6 の範囲で
   130 行列・22 類型（r=7 側は witness LONE7 と証明が担保）。
5. **補題L10**: 薄類 m=10 反例は x類・y類の個数 r,s ∈ {5,6}。
   ゆえに 5×5+6×6 完全列挙は薄類 m=10 反例の全数を網羅する。
6. **定理T4（全 m ≥ 10 の存在・構成的証明）**: すべての m ≥ 10 で
   薄類反例が存在する。DCブロック（(r−2)×(s−2) の 0/1 行列・端行/列和3・
   内部行/列和 ∈ [1,3]・総和 T = m−2）の明示レシピ族
   （T=8: B8・T≡0(mod3),≥9: Cyclic(T/3)・T=10: B10・T=11:
   Cyclic(4)−(1,2)・T≡1(mod3),≥13・T≡2(mod3),≥14 の削り取り版）
   が各 T で妥当なブロックを与え、定理T2により反例になる。
   K1834 定理2（m ≤ 9 反例なし）と合わせ、**薄類レーンの存在は
   m ≥ 10 でぎりぎり飽和**。Cyclic 族は m ≡ 2 (mod 3) で隅以外の
   全類サイズ3の最均一反例を与える。
7. **系C11（m=11 全数）**: 薄類 m=11 反例は圧縮類行列でちょうど
   **538 個**（DCブロック全列挙 269 ブロック×対角2選択。
   r,s ≤ 6 の 130 は 6×6 暴力列挙と完全一致・r=7/s=7 側 408 は
   T3 経由の全数確定で交叉検証）。
8. **系C12（m=12 全数）**: 薄類 m=12 反例は圧縮類行列でちょうど
   **14,424 個**（7,212 ブロック全列挙・全検証済み）。
9. **系C13（m=13..17 全数計数・2026-12-08 追加）**: DCブロック全単射により
   **N(13) = 390,992**（195,496 ブロック。JS DFS 独立再実装と公表系 Python DFS
   の二重全検証・fail 0・重複 0・by_rs 完全一致）、
   **N(14) = 10,974,444**（5,487,222 ブロック・500番目ごと全検証）、
   **N(15) = 323,120,692**（161,560,346）、**N(16) = 10,024,170,768**、
   **N(17) = 328,054,694,384**（T=13..15 は列状態DP 2言語一致・
   T=15 は float64 仮数53ビット内で厳密）。二面体類型数（r≠sも転置込み）は
   m=12: **1,934**、m=13: **49,402**。成長比は 26.8→32.7 と増加傾向
   （N(13) の旧見積「約5万ブロック」は4倍過小だった）。

## 証明の骨格

⟹（反例ならDC構造）: WLOG 単独極値 p ∈ X_1。薄類+D2（b=|X_r|∉{2,3}）
より X_r = {v}。t（p の y類位置）が内部（2 ≤ t ≤ s−1）なら c=d=1 となり
剥離補題C(p,w,z)/C(p,w,v) が常に frame 3 を顕在化させ矛盾
（ケースA不可能）。よって t ∈ {1,s}。t=1 では d=1・Y_s={v}（でないと
C(p,z,v)）、c=3 は B=Y_1=3 で frame 3、c=2 は C(p,w,v) で frame 3、
よって c=1: **p, v は対角の二重単独極値**。第2類は =1 が剥離、=2 が
ストリップ和 3（λ_2, ρ_{r−1}=2+1, β_2, τ_{s−1}）でそれぞれ frame 3 を
顕在化するためすべて ≥ 3、薄類で = 3。
⟸（DC構造なら反例）: ストリップサイズは {1}∪[4,∞) に限られ、
サイズ1のストリップは X_1={p}, X_r={v}, Y_1={p}, Y_s={v} のみ。
フレームは ≥4 のストリップを含めばサイズ ≥ 4、含めなければ {p,v} の
部分集合でサイズ ≤ 2。frame 3 は存在し得ない。

## 機械検証（2独立実装・fail-closed）

- witness・族: Python 主系と JS 独立実装が2方法ずつ（類ブロック累積和・
  整数窓直接スキャン）で完全一致。P10・DC(3,3)・RING(3)・BLOCK_EX・
  BLOCK_EX2・LONE7（r=7,s=5 の薄類 m=11 DC構造・6×6 の外側の実在例）
  はすべて薄類・反例・DC構造・欠落 {m−3}。THICK_VARIANT は陰性対照
  （対角二重単独極値だが y 側第2類 2 → 全フレーム実現・反例でない）:
  定理T2の第2類 ≥ 3 条件の必要性の実例。
- 5×5 完全列挙 m=5..11: m ≤ 9 反例 0（K1834 定理2の独立再確認）・
  薄類内同値性違反 0・m=10/11 の 5×5 内反例は P10（+中心点）とその
  鏡映の2集合ずつ。
- 6×6 完全列挙 m=10（全数網羅）: 148,284,540 薄類グリッド行列を列挙し
  28,879,332 集合をフル検査、**薄類反例 128 グリッド = 18 圧縮類行列
  = 6 二面体類型・同値性違反 0**。m=11 は r,s ≤ 6 の部分網羅で
  320 グリッド = 130 行列 = 22 類型・違反 0。
- K1834 witness W10/W10B/W10C と P10 の類サイズ多重集合は
  すべて異なる（非同型性）。
- DCブロック直接列挙（定理T3経由・交叉検証）: ブロック×対角2選択 ⟷
  完全行列の全単射を用い T = 8..10 を全列挙。**m=10: 9ブロック→18行列**
  （6×6 暴力列挙と完全一致・T3の強い交叉検証）、**m=11: 269ブロック→
  538行列**（r,s ≤ 6 の 130 は暴力列挙と完全一致・r=7/s=7 側 408 を
  全数確定）、**m=12: 7,212ブロック→14,424行列**（全検証済み）。
  定理T4 のレシピは m = 10..60 の 51 ケースを block_ok 不変量検査込みで
  機械検証（51/51・両対角形で CE 検証）。
- **計数延長（2026-12-08・4実装2アルゴリズム）**: JS DFS 独立再実装
  （T=8..10 は公表値完全一致で較正）が **T=11 を全列挙・全検証
  （390,992 行列・fail 0・全単射確認）**。公表系 Python DFS の単T版が
  同じ全検証で完全一致。さらに列状態DP（DFSとは独立の計数アルゴリズム）
  を JS/Python の2言語で実装し、**T=8..14 の全てで DFS と完全一致**
  （T=12 の初回照合で DP のキャップ判定 ALL/ANY バグによる 185,486 個の
  不一致を検出・修正後一致。事故記録は実験README）。
  T=15 は JS DP 単独（N(17) = 328,054,694,384 < 2^53 で float64 厳密）。

## 限界

- 一般（非薄類）反例の完全分類は open（b ≥ 4 型・W10B 型 c,d ≥ 4 分岐）。
- m=11 の 6×6 暴力列挙は未実施だが、系C11 が DCブロック列挙経由で
  全数 538 を確定済み（7×7 グリッド列挙による独立再確認は今後課題）。
- **N(m) は m = 17 まで確定（系C13）**。m ≥ 18 は open
  （T=16 の DP は状態数 4^12 ≈ 1.7千万で実行可能だが 2^53 超過に
  対する多倍長計数が今後課題。N(18) は概算 1.1×10¹³ 規模）。
  N(15)..N(17) は DP 計数のみで DFS 全列挙未実施（T2 とブロック不変量
  で CE 性は担保）。
- 系C10〜C13の「類型」は圧縮類行列の二面体同型（行反転・列反転・転置）による
  分類であり、点集合としての完全同型判定（類の非一様な再配列込み）は
  別概念であることに注意。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
  未実行（repo全体未取得・慣例開示）・パソコン到達不可（scheduled task 実行）。

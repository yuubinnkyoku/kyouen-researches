---
id: K2558
title: "11×11 盤の勝利円の中心分母集合はちょうど {1,2,4,6}（全称定理・2 独立実装）+ 標準盤の分母別円数 514/1320/108/132 と全 2,074 円のリスト初取得"
kind: theorem
status: proved
topics:
- rational-center
- first-appearance
- circle-lattice-points
- enumeration
- universal-theorem
- board-11x11
aliases:
- on any 11x11 integer board every circle containing >=5 lattice points has center with reduced denominator in {1,2,4,6}; all four are realized; equivalently first(q0) >= 12 for every q0 not in {1,2,4,6}, with no bound on q0
- proof by complete config enumeration at span <= 10 (config_enum_all.js, denominators fall out of the enumeration itself, no M or q0 bound) plus an independent triple-based exact census of the standard board {0..10}^2 agreeing on the denominator set
- the fact was already derivable from K2554's s=40 all-denominator batch (n<=41 denominator set is complete and only q0=1,2,4,6 have minSpan5 <= 10); this item states it explicitly as 11x11-lane input and adds a direct independent certification
- per-denominator winning-circle counts on the standard 11x11 board (first obtained): q0=1: 514 (m 5..12), q0=2: 1320 (m 5..12), q0=4: 108 (m 5..6), q0=6: 132 (m 5..6); m distribution 5:612, 6:916, 7:76, 8:413, 9:4, 10:28, 11:4, 12:21; full 2074-circle list published as kit artifact
- independent census reproduces published n=11 counts exactly (total circles 167,539; m>=5 circles 2,074; non-half-integer m>=5 circles 240 = 108+132)
- neighbor boards certified simultaneously: n<=12 set {1,2,3,4,6}, n<=13 set +{14}, n<=15 set +{10}
- addendum: per-board denominator sets certified continuously for every n=16..41 (config_enum_all.js sweep s=15..40); each new denominator q0 appears exactly at board n=first(q0), independently re-deriving the 20 published first values with first(q0) in [11,41] via a different enumeration path; the s=40 set (24 values) reproduces the 0130z published s=40 batch exactly
relations:
- type: uses
  target: K2554
  note: config_enum_all.js（全分母一括構成列挙・0130z 出版と同一 blob）による s=10 完全列挙が主証明。s=40 一括（n≤41 の分母集合が完全）から本定理は既に導出可能だった点も開示
- type: related
  target: K2543
  note: 非半整数中心円の構造（CEN4・n=9 以降に出現）の 11×11 での完全な決定。11×11 では cd>=3 の勝利円は分母 4 と 6 だけ
- type: related
  target: K2557
  note: 同一セッション（0230z）で first 表拡張の副産物として確定。first(q0)>=12（q0 notin {1,2,4,6}）は q0=1..100 の表と整合（表の最小は first(3)=12 で 11×11 には出ない）
artifacts:
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/config_enum_all.js
  role: verifier
  note: 全分母一括構成列挙（0130z 出版と同一 blob bf8790e6）。s=10 実行が主証明
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/board11_census.py
  role: verifier
  note: 独立 3点組センサス（C(121,3)=287,980 組・Fraction 外心・C(m,3) から m 復元）。分母集合・計数が主証明と完全一致
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-set-s10.json
  role: data
  note: 11×11 分母集合の決定実行（span<=10・pairs 28,022・circles5 580・configs 252・denomSet {1,2,4,6}）
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/board11-m5-circles.json
  role: data
  note: 標準 11×11 盤の全 2,074 勝利円リスト（中心の既約分数・m・分母）。11×11 長期レーンの勝利円宇宙として直接使用可能
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-set-s11.json
  role: data
  note: n≤12 の分母集合 {1,2,3,4,6}
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-set-s12.json
  role: data
  note: n≤13 の分母集合 {1,2,3,4,6,14}
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-set-s14.json
  role: data
  note: n≤15 の分母集合 {1,2,3,4,6,10,14}
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-set-s15.json
  role: data
  note: アドエンダム。n≤16 の分母集合（s=15..40 スイープ 26 本の初段。s15..s40 は n=16..41 の盤別分母集合を連続確定）
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-set-s40.json
  role: data
  note: アドエンダム。n≤41 の分母集合（24 値・0130z 出版 s=40 一括と完全一致の独立再現）
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/denom-sweep-consistency.json
  role: verification
  note: アドエンダム。スイープの初出盤と出版 first 値の整合（first∈[11,41] の 20 本全て一致・q0>100 の混入なし・s40 集合一致）
scope: 任意の 11×11 整数格子盤（平行移動同値）上の >=5 格子点を含む円（勝利円）。分母の上限・M の上限を仮定しない全称定理。11×11 空盤の勝敗は UNKNOWN 不変・verdicts 不消費（本項は構造入力のみ）
evidence: complete_config_enumeration_span10_universal_denominator_set_independent_triple_census_exact_agreement_published_census_counts_reproduced_167539_2074_240_neighbor_boards_certified_s11_s12_s14_addendum_per_board_sets_n16_41_sweep_s15_40_new_denominators_appear_exactly_at_n_first_q0_20_published_first_values_independently_rederived_s40_set_reproduced
---

# 11×11 盤の勝利円の中心分母集合

## 定理

> **定理**: 任意の 11×11 整数盤上で 5 点以上の格子点を通る円
> （共円ゲームの勝利円）の中心の簡約分母は {1, 2, 4, 6} のいずれかである。
> かつ 4 つすべてが実現する。言い換えると、q0 ∉ {1,2,4,6} に対して
> first(q0) ≥ 12 が q0 の上限なしで成り立つ。

## 証明

スパン ≤ 10 の整数 5 点共円構成を**分母の上限なしで**完全列挙する
（config_enum_all.js・0130z で n≤41 の分母集合認証に使った手法と
同一の検証器）。構成の外心の簡約分母は列挙自身から排出され、
s=10 での denomSet はちょうど {1,2,4,6}（pairs 28,022・
5 点以上円 580・構成 252）。スパン ≤ 10 の構成 ⟺ 11×11 盤に載る
5 点集合なので、これで全称証明が完了する。

**独立検証**: 標準盤 {0..10}² で C(121,3)=287,980 組の 3 点組の
外心を Fraction で厳密計算し、円ごとに C(m,3)=triples から m を復元
（board11_census.py・構成列挙とコードを共有しない）。m ≥ 5 の円は
2,074 個で、分母集合は {1,2,4,6}・内訳 q0=1: 514・q0=2: 1,320・
q0=4: 108・q0=6: 132。出版センサス（2010z xcheck kit census-log.json）
の n=11 値（総円 167,539・m ≥ 5 は 2,074・非半整数は 240）と
完全一致する。

**開示**: 本定理は K2554 の s=40 一括実行（n≤41 の分母集合 24 値が
完全・うち minSpan5 ≤ 10 は 1,2,4,6 のみ）から既に導出可能だった。
本項は (a) s=10 での直接の独立認証、(b) 11×11 レーンへの入力としての
明示的定理化、(c) 標準盤の分母別円数と全円リストの初取得、を提供する。

## 帰結

- 11×11 の勝利円のうち非半整数中心（cd ≥ 3）のものは**分母 4 と 6 の
  み**（108 + 132 = 240 円）。分母 3 の円は 11×11 には出ない
  （first(3)=12）。
- 近傍盤も同時に確定: n≤12 は {1,2,3,4,6}、n≤13 は +{14}、
  n≤15 は +{10}。
- **アドエンダム（盤別確定 n=16..41）**: s=15..40 スイープで
  n=16..41 の各盤の分母集合を連続確定。新出分母はすべて
  n = first(q0) で出現:
  n=17: {8}、n=19: {7}、n=22: {5,22}、n=25: {18,34}、n=26: {26}、
  n=28: {11,38}、n=33: {16}、n=34: {9,13}、n=36: {46}、n=38: {19}、
  n=39: {17}、n=41: {12,62}。それ以外の盤（16,18,20,21,23,24,27,
  29..32,35,37,40）に新出なし。first∈[11,41] の出版値 20 本が
  異なる列挙経路（全分母一括 vs q0 別標的実行）から独立に再派生。
  s=40 の 24 値集合は 0130z 出版と完全一致。
- 11×11 の m の最大は 12（21 円・すべて q0 ≤ 2）。

## エピステミック状態

有限完全列挙による全称証明（2 独立実装で一致）。11×11 空盤の勝敗は
UNKNOWN 不変・verdicts 不消費。本項は 11×11 長期レーンへの構造入力
（勝利円宇宙 2,074 円の明示リストを含む）であり、勝敗の主張ではない。
check.py/build.py は未実施（repo checkout なし環境の慣例開示）。

## 次課題

1. 11×11 長期レーンへの接続: 2,074 円の勝利円リストを探索・
   検証器の入力として使う（D4・平行移動で割った同値類はさらに小さい）。
2. 分母 4・6 の 240 円の幾何学的特徴づけ（K2543 残課題の
   「分母 3/6 円の特徴づけ」の 11×11 版）。
3. ~~n=16..41 の分母集合の s=15..40 一括での連続確定~~
   （アドエンダムで完了・上記の盤別表と denom-set-s15..s40 を参照）。

## アドエンダム: 0315z 独立再現（s=10/12/13 一致）

並走 0315z セッションが config_enum_all.js（0130z 出版版・
byte-identical・MANIFEST 再検証 11/11）で s=10/12/13 を再実行し、
denomSet={1,2,4,6}（s=10）と {1,2,3,4,6,14}（s=12/13）が本項の
盤別表（n≤11・n≤13）と一致することを確認した（kit
`first-ext-xcheck-gap-0315z-20261217`・outputs/xcheck-record.json）。
s=10 の勝利円計数 252（原点正規化フレーム・q0 別 1:68・2:136・4:24・
6:24）も独立に再現された。

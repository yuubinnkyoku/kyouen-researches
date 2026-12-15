---
id: K2422
title: TSMI-MASKGEO — winner mask 56 通りの幾何学的特徴付け（K2416 次課題 (a) 決着）: mask 幾何は (d2,wk) 平面の単調構造、cross-sign は近距離広バンドに集中
kind: computation
status: computed
relations:
  - {type: extends, target: K2416, note: "次課題(a)決着: winner mask 56通りの幾何学的特徴付け・same/cross分離条件"}
  - {type: extends, target: K2419, note: "次課題(d)決着: K2416(a)と同課題"}
  - {type: extends, target: K2417, note: "census・変種定義・全checkを共有（出版kitの逐次再利用鎖）"}
artifacts:
  - research/experiments/n11-tsmi-maskgeo-1915z-20261215/
date: 2026-12-15
---

# K2422 TSMI-MASKGEO

K2416 次課題 (a)「winner mask 56 通りの幾何学的特徴付
け——mask と (dm2,d2,wk,g) の関係・same-sign/cross-sign
の分離条件（census 内で測定可能）」を決着する。出版
K2419 kit（xc_k7m.py・sha256 0945de1a…）を verbatim
再利用し part Z のみ追加（part O〜Y の全 pin を同 run
で再現）。

## 測定

- **Z1 per-mask 幾何**: 56 winner mask（att12i < 12 の
  23,233 ペア）各々に n・sign・特徴平均（dm2, d2, g,
  wk, bk, nbd の厳密有理数）・merged tt 分布。per-mask
  n は part V mask ヒストグラムと同 run pin。
- **Z2 same vs cross 対照**: 人口特徴平均・tt 分布・
  (d2, wk) 中央値分割 2×2 表（med d2 = 40・med wk =
  2・23,233 ペア全体の厳密整数中央値・a-priori 開示）。

## 主結果

1. **mask 幾何は (d2, wk) 平面の単調構造**: 単一小 k
   mask は遠距離・狭バンド——(neg_1) 単独 2,663: d2
   57.11・wk 1.49・(pos_1) 単独 2,096: d2 61.17・wk
   1.45・(neg_1,neg_2) 2,682: d2 47.72・wk 1.88・
   (pos_1,pos_2) 3,155: d2 47.87・wk 1.82。大 k 複数
   mask は近距離・広バンド——pos 全部 1,025: d2
   20.54・wk 2.71・(pos_2..32) 871: d2 20.99・wk
   2.51・(pos_4..32) 894: d2 33.32・wk 2.20。
2. **cross-sign は近距離広バンドに集中**: cross 3,538
   d2 30.88・wk 2.83 vs same 19,695 d2 51.09・wk
   1.74。quadrant（med d2 = 40・med wk = 2）で
   cross の 54.1% が lo_d2_hi_wk vs same 22.8%・
   same の 51.3% は hi_d2_lo_wk。
3. **K2416 V2 との幾何的一致**: tsmxm 両極化（interleave
   勝者 = 遠距離狭バンド・tsmxm 敗者 = 近距離広バン
   ド）と同一の (d2, wk) 平面で interleave 族内の符
   号混合も特徴付けられる。
4. **top mask の厳密値**: (neg_1,neg_2,pos_1,pos_2)
   1,639（cross・d2 25.33・wk 3.03）・(pos_8..32)
   698（d2 mean = 49 の厳密値）ほか、全 56 行を JSON
   に厳密有理数で収録。

## 検証

- XCMASKG_OK checks=5,283,267 failures=0・3 回
  byte-identical（run log sha256 5cc28842…・JSON
  sha256 15644022…・stderr 空・~32s/run・stdlib の
  み・float 不使用・決定論的 LCG）。
- Z1 per-mask n == part V mask ヒストグラム（56 mask
  全件）・Z1 行総和 == 23,233・Z2 人口 n pin・
  quadrant 総和 pin・中央値はソート中央要素。

## エピステミック状態

229 合成 census（固定 LCG・568,836 ペア・126,518 未解
決・NONE 28,682）の証明会計。mask・特徴量は census
fit で普遍定数ではない。表・チェーンは sound な walk
順序の費用選択で soundness に影響しない。**11×11 空盤
は UNKNOWN（不変）**・verdicts 不消費・check.py/
build.py 未実行（repo checkout なし・慣例開示）・
mount 不可（scheduled task 実行）。

- 番号は暫定 K2420 で構築したが、push 直前スキャン
  で K2420・K2421 が並走レーン（invariant-coinvariant-
  transfer-compat・localisation-splitting-rank-
  equality）に取得されていたため K2422 へ再採番した
  （K2416 と同じ手順・kit docstring の暫定番号は検
  証チェーン保持のため不変）。

## 次課題

- (a) pos_1 の OOS 価値の源泉（K2419(a) と同課題）。
  【→ K2425 で決着: 浮上の過半は c13 index 順の tie-
  breaking artifact・単独 OOS 価値は fold 分割依存・
  頑健に OOS 正な第 6 変種は neg_32 のみ】
- (b) 実 df-pn 局面での 5 変種 prefix 表再フィット
  （K2416(c) と同課題・mount 必須）。
- (c) closed 残差 45,917 の per-pair 試行シミュレー
  ション（K2416(d) と同課題・xcert 意味論の精読を要
  する）。

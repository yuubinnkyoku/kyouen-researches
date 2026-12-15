# N11 TSMI-MASKGEO kit (K2422, long lane 1915z, 2026-12-15)

K2416 次課題 (a) の決着キット（winner mask 56 通りの幾
何学的特徴付け）。出版 K2419 kit（xc_k7m.py・sha256
0945de1a…）を verbatim 再利用し、part Z（Z1・Z2）のみを
追加する（part O〜Y は全 pin を同 run で再現）。

## 設計（part Z・MASKGEO）

- **Z1**: per-mask 幾何。56 winner mask（att12i < 12 の
  23,233 ペア）各々に n・sign（same/cross）・特徴平均
  （dm2, d2, g, wk, bk, nbd の厳密有理数）・merged tt
  分布。per-mask n は part V の mask ヒストグラムと同
  run pin。
- **Z2**: same-sign vs cross-sign の対照。人口特徴平
  均・tt 分布・(d2, wk) 平面の中央値分割 2×2 表（中央
  値は 23,233 ペア全体の厳密整数値・a-priori 開示）。

## 主結果

1. **mask 幾何は (d2, wk) 平面の単調構造（K2416(a) の
   決着）**: 単一小 k mask は遠距離・狭バンド——
   (neg_1) 単独 2,663 ペア: d2 mean 57.11・wk 1.49・
   (pos_1) 単独 2,096 ペア: d2 61.17・wk 1.45・
   (neg_1,neg_2) 2,682: d2 47.72・wk 1.88・
   (pos_1,pos_2) 3,155: d2 47.87・wk 1.82。大 k 複数
   mask は近距離・広バンド——pos 全部 1,025: d2
   20.54・wk 2.71・(pos_2..32) 871: d2 20.99・wk
   2.51・(pos_4..32) 894: d2 33.32・wk 2.20。遠距離
   ペアは単一の小さい周期 k で決着し、近距離ペアは大
   きい k の変種を必要とする。
2. **cross-sign（符号混合）は近距離・広バンドに集中**:
   cross-sign 3,538 ペアの d2 mean 30.88・wk 2.83 に
   対し same-sign 19,695 ペアは d2 51.09・wk 1.74。
   中央値分割（med d2 = 40・med wk = 2）で cross-sign
   の 54.1% が lo_d2_hi_wk（近距離・広バンド）に対し
   same-sign は 22.8%。same-sign の 51.3% は
   hi_d2_lo_wk。符号混合の分離条件は (d2, wk) 平面
   の位置でほぼ決まる。
3. **K2416 V2 との幾何的一致**: tsmxm 両極化の駆動力
   は (d2, wk) 平面の位置（interleave 勝者 = 遠距離
   狭バンド・tsmxm 敗者 = 近距離広バンド）だった。
   interleave 族内の符号混合も同じ近距離広バンド領域
   に集中し、census 内の費用構造の変化はすべてこの
   平面で特徴付けられる。
4. **Z1 の詳細値（top mask）**: (pos_1,pos_2) 3,155
   （same）・(neg_1,neg_2) 2,682（same）・(neg_1) 単独
   2,663（same・d2 57.11）・(pos_1) 単独 2,096（same・
   d2 61.17）・(neg_1,neg_2,pos_1,pos_2) 1,639（cross・
   d2 25.33・wk 3.03）・pos 全部 1,025（same・d2
   20.54）・(pos_4..32) 894（same・d2 33.32）・
   (pos_2..32) 871（same・d2 20.99）・(pos_8..32) 698
   （same・d2 mean = 49 の厳密値）・(neg_4..32) 629
   （same・d2 36.47）。全 56 mask の行は JSON に厳密
   有理数で収録。

## 検証層

- K2419 kit の全 pin を同 run で再現（part O〜Y・
  XCK7M_OK 相当の全 check）+ K2416 V1 出版値 hard
  pin: not-full 23,233・same 19,695・cross 3,538・
  56 mask。
- part Z 固有: Z1 per-mask n == part V mask ヒストグラ
  ム（56 mask 全件）・Z1 行総和 == 23,233・Z2 人口 n
  pin・quadrant 総和 == n pin（両 sign）・中央値は
  ソート中央要素（23,233 奇数・厳密整数）。
- XCMASKG_OK checks=5,283,267 failures=0・3 回
  byte-identical（run log sha256 5cc28842…・JSON
  sha256 15644022…・stderr 空・~32s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。

## エピステミック状態

全測定は K2370〜K2419 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。mask・特徴量は census fit で普遍定数ではな
い。表・チェーンは sound な walk 順序の費用選択で
soundness に影響しない。**11×11 空盤は UNKNOWN（不
変）**・verdicts 不消費・check.py/build.py 未実行
（repo checkout なし・慣例開示）・mount 不可
（scheduled task 実行）。

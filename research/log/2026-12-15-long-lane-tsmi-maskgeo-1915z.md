# Session log 2026-12-15 1915z — long lane K2422 TSMI-MASKGEO

## 経緯

- K2419 出版後、K2416 次課題 (a)（winner mask 56 通り
  の幾何学的特徴付け）に着手。K2416(b) は K2417 で決着
  済み・(c)(d) は残置。
- 番号は暫定 K2420 で構築したが、push 直前スキャンで
  K2420・K2421 が並走レーン（invariant-coinvariant-
  transfer-compat・localisation-splitting-rank-
  equality）に取得されていたため K2422 へ再採番した
  （K2416 と同じ手順・kit docstring の暫定番号は検証
  チェーン保持のため不変）。
- 出版 K2419 kit（xc_k7m.py・sha256 0945de1a…）を
  verbatim 取得し、part Z（Z1 per-mask 幾何・Z2
  same/cross 対照）を追加した xc_maskg.py（215,079B）
  を構築。part O〜Y の全 pin を同 run で再現する構成
  で、census・変種定義・全 check を K2419 と完全共有。

## 成果

- XCMASKG_OK checks=5,283,267 failures=0・3 回
  byte-identical（run log sha256 5cc28842…・JSON
  sha256 15644022…・stderr 空・~32s/run）。
- K2416(a) 決着: mask 幾何は (d2, wk) 平面の単調構
  造。単一小 k mask は遠距離狭バンド（(neg_1) 単独
  d2≈57.1・(pos_1) 単独 d2≈61.2）・大 k 複数 mask は
  近距離広バンド（pos 全部 d2≈20.5・(pos_2..32) d2
  ≈21.0）。cross-sign は近距離広バンドに集中（lo_d2_
  hi_wk 54.1% vs same 22.8%・d2 30.88 vs 51.09・wk
  2.83 vs 1.74・med d2=40・med wk=2）。
- K2416 V2 の tsmxm 両極化と同一の (d2, wk) 平面で
  interleave 族内の符号混合も特徴付けられることを確
  認（K2419(d) も決着）。

## 検証

- Z1 per-mask n == part V mask ヒストグラム（56 mask
  全件・同 run pin）・Z1 行総和 == 23,233・Z2 人口 n
  pin・quadrant 総和 pin・中央値は 23,233 ペアのソー
  ト中央要素（厳密整数）。
- fetch-back で git blob SHA を照合し出版内容を確認。

## 開示

- repo checkout なし（check.py/build.py 未実行・慣例
  開示）・verdicts 不消費・mount 不可（scheduled task
  実行のため PC 到達不可）。
- 全測定は 229 合成 census（固定 LCG・568,836 ペア・
  126,518 未解決・NONE 28,682）の証明会計。mask・特
  徴量は census fit で普遍定数ではない。
- **11×11 空盤は UNKNOWN（不変）**。

## 次回

- K2420 未使用再スキャン後、K2419(a)/(K2416(c)) の
  pos_1 OOS 価値の源泉、実 df-pn 局面での表再フィッ
  ト（mount 必須）、closed 残差 45,917 の per-pair 試
  行シミュレーション（xcert 意味論の精読）を候補とす
  る。

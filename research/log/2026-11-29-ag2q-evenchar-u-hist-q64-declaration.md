# 宣言: AG(2,64) 完全 cap の u-histogram 大規模greedy標本 (仮K1426・高速レーン)

- 日時: 2026-11-29
- HEAD pin: b31a0a3e6ec8568a9bd7a443b49ca7afae405aa9 (main)
- 番号: 仮K1426 (main最新はK1425まで・統合時に要再確認)
- single-owner, publish-then-execute

## 主題

K1425 予想C1' (AG(2,2^h) の完全 cap は u≤2) の h=6 (q=64) での検証。

1. **[HEURISTIC] greedy 極大化標本**: 極大cap⟺完全cap (K1425・初等同値) を使い、
   AG(2,64) (=GF(2^6), modulus 0x43) で乱順greedy極大化を多数回実行し、
   完全 cap の u-histogram とサイズ別 u 分布を取る。
   事前登録: seed 64, restarts 5000, 決定的 (mulberry32)。u≥3 標本の有無が主眼。
2. **[VERIFIED-WITNESS]** u∈{1,2,3+} の完全 cap witness を最大3件ずつ採り、
   別構造実装 (全ペア secant 列挙) で cap 性・完全性・u 値を独立検証する。
3. **帰結**: u≥3 完全 cap が見つかれば C1' は反例で閉じる (h=6)。
   ゼロなら q=64 標本として C1' を補強する (非存在主張ではない)。
4. 併せて u=1 完全 cap のサイズ別出現 (q16 では10/11/12のみ) の h=6 パターンを記録する。

## 区別

greedy標本は HEURISTIC。witness 検証は VERIFIED-WITNESS (有限事実)。
全称定理の主張はしない。反例が見つかった場合の主張は構成的存在に限る。

## 較正

- q16 で同一コードにより K1425 の u-hist {0:18651,1:515,2:834} (seed 42, 20000) と
  最小完全サイズ9 (K1410)・サイズ16 全部 u=2 (K1421)・サイズ18 全部 u=0 (K1419) を再現する。
- GF(2^6) modulus 0x43 は既存の GF moduli 表 (e6) と一致。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費。

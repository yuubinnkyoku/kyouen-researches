# y=28 パラメトリック閉形式fit (K3493, observed) — 予言テスト #2

日付: 2026-12-26 / レーン: 高速レーン / 環境: lightweight (Python不可)・TSサンドボックス実測

## 何をしたか

一般y予想 (K3490) の予言テスト第2弾として、y=28 (偶数y系ボディ Y=28、B子=cand27) を
y=28 固有の探索なしに電池で検証した。**予言は的中** (全電池 bad 0)。

- opts28: A子 = (x==28 ? cand27(z,28,R-1) : cand28(z,x-1,R-1))、B子 = cand27(z,x,R-1)、
  C子 = 1⊕cand28(z-1,x,R-1)。fit鎖レベル5 (28→27→26→25→24→published cand23)。
- pin クラスは K3490 均一則どおり (z奇 d≡0 / z偶 d≡2)。K3492 により d 範囲制限は
  vacuous であることが既に証明済み。

## 電池 (すべて TS サンドボックス実測・bad 0)

| 電池 | 範囲 | 点数 | 不一致 |
|---|---|---|---|
| box1 engine vs cand28 | z=0..14, x=28..40, R≤x+z+50 | 17,940 | 0 |
| box1 identity (mex(opts28)) | 同上 (R≥1) | 17,940 | 0 |
| box1 tail (R≥x+z+29 → (x+28) mod 2) | 同上 | 4,290 | 0 |
| box2 engine vs cand28 | z=15..30, x=28..46, R≤x+z+40 | 30,552 | 0 |
| box3 engine vs cand28 | z=53..64, x=28..35, R≤x+z+30 | 11,616 | 0 |
| box3 merge (single_token(x+28,z,R)) | x≤z-29 の行 | 4,428 | 0 |
| far LCG (seed 20261238, 2,000) | z≤60, 28≤x≤54, R≤150 | 1,938 (skip 62) | 0 |
| far LCG tail | 同上 | 625 | 0 |

合計: engine vs cand28 62,046点・恒等式 17,940点・merge 4,428点・tail 4,915点、すべて bad 0。

box3 は z=53..58 (5,664点・merge 351) と z=59..64 (5,952点・merge 4,077) に分割実行。

## 正直記録

- fit レベル (observed)。全称は未証明 (K3490 は open)。
- ボディは予想が事前確定。完全電池の事前宣言はなし。
- cand28.js は node 移植版で公開時点でネイティブ未実行。実測値は output/audit.json。
- 機械翻訳 byte 同一検証は未実施。
- 標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま (verdicts not consumed, adoption-pending)。

## セッション内の位置づけ

本日で fit鎖は y=23..28 の6連続 (23 は published fit + preflight、24..28 は本日の fit)。
予言テストは y=27, y=28 の2連続で的中。一般y予想の証拠目録は y=21..28 に拡大
(21,22 全称・23 preflight・24..28 fit、うち27,28 は予言テスト)。

## 次段階

1. y=29 fit (次の予言テスト) または恒等式の記号的場合分析の開始。
2. ネイティブ環境復旧時: y=23 全称ネイティブ14チェック電池が最優先。

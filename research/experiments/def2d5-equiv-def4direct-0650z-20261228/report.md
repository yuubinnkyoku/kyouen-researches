# DEF2-D5 二重抽出等価検証 + DEF4-D8/D9 直接交叉検証 (0650z fast lane, 2026-12-28)

## 1. 経緯

本レーン (0615z 開始) は DEF2-D5 (H(s-2,X,s-7), s>=7) と DEF3-D7
(H(s-3,X,s-10), s>=10) の両法則を独立に抽出・実装・検証 (census +
OOS + far-OOS + TAMPER + Python xcheck) まで完了した段階で出版前
チェックを実施し、並走レーンが同一法則を出版済みであることを検出:

- DEF2-D5: K3612 (e59ee1e56, 06:16:44Z)
- DEF3-D7: K3615 (9d00a6d63, 06:28:09Z)
- さらに 0645z レーンが K3616 (1e463f3e1, 06:42:07Z) として
  DEF3-D7 の二重抽出等価検証 + V13/V14 電池 (本レーンの V12'/
  V13-FULL と同一内容) を出版済み。

K3607/K3610 前例に従い、本レーンは重複部分を等価検証・交叉検証に
切り替え、なお出版されていない以下の 2 成果を本 kit で出版する:

1. **DEF2-D5 二重抽出等価検証** (K3617): K3612 は等価検証されて
   いない残りの法則だった。
2. **DEF4-D8/D9 直接交叉検証** (K3618): K3613/K3614 の法則を
   mex 電池経由ではなく claim と pinned engine の直接比較で
   他レーンとして検証。

## 2. DEF2-D5 二重抽出等価検証

2 実装のテキスト差 (diff 32 行、すべて表現上の差):
- m1: 本レーンは r=1→0 を先に、K3612 は m=3→parp(s) を先に判定
  (in-domain では m=3 は r>=4 を伴うので順序は非交互)。
- p2: 本レーンは r<=1→parp を明示分岐、K3612 は三項演算子に統合。
- p3/mu5/mu4/mu3 (n1/R): 本レーンは明示クラス分岐、K3612 は
  デフォルト層 `r===1?0:1` に統合。機能同一。
- mu2: 本レーンは明示分岐、K3612 は三項演算子。機能同一。

3 方比較 (engine vs 本レーン抽出 vs K3612 正典):
- census s=7..24: 7,308 族
- OOS s=25..30: 21,291 族
- far-OOS s=31..34: 37,644 族 (27 chunk, 1500 族/chunk, chunk 毎
  fresh node)
- 計 66,243 族で badMine=0・badTheirs=0・claimDisagree=0
  (`equiv_check.js` / `equiv_faroos_chunk.js`)。

TAMPER 28/28 検出 (`tamper_def2d5.js`, s=7..30 の 28,619 行に
対する 28 変異)。独立 Python xcheck (生再帰・独立ポート,
`xcheck_def2d5.py`): s=7..24, 7,308 族 bad=0。

## 3. DEF4-D8/D9 直接交叉検証 (K3613/K3614)

0620z レーンの DEF4-D8 (K3613)・DEF4-D9 (K3614) 正典
(byte-exact: git-blob e08109d08b / 3fb8e3071a) を、本レーンの
新規ハーネスで pinned engine と直接比較 (K3616 の V13/V14 は
mex 電池経由の間接検証のみ):

- DEF4-D8: s=12..30 直接 28,434 族 + far-OOS s=31..34 37,644 族
  = 66,078 族 bad=0
- DEF4-D9: s=13..30 直接 28,357 族 + far-OOS s=31..34 37,644 族
  = 66,001 族 bad=0

いずれも K3613/K3614 の検証 envelope s<=34 と同一範囲を他レーン
実装・別ハーネスで全数再現。

## 4. 電池の独立再現 (K3616 V13/V14 との一致)

本レーンが並走検出前に完了していた V12'/V13-FULL 電池は K3616 の
V13/V14 と同一の mex 構成・同一結果:

- V12' (K3616 V13 に一致): def3d8 = mex{A子 def3d7claim (K3615
  等価), B子 engine DEF3-D6, C子 1^def4d8claim (K3613)},
  s=11..30, 28,490 族 badEngine=0 badCanon=0 (vs engine
  H(s-3,X,s-11) と K3608 正典)。
- V13-FULL (K3616 V14 に一致): def3d9 = mex{A子 def3d8claim
  (K3608), B子 def3d7claim (K3615 等価), C子 1^def4d9claim
  (K3614)}, s=12..30, 28,434 族 badEngine=0 badCanon=0
  (vs engine H(s-3,X,s-12) と K3606 正典) → DEF3-D9 縦還元の
  4 本目の完全 claim-only chain。

## 5. 結論 (観察)

- DEF2-D5 法則は 2 レーンの独立抽出・独立実装で同一の分岐表に
  収束 (K3612 の信頼性強化)。
- DEF4-D8/D9 法則は抽出レーンとは別レーンの直接比較で
  envelope s<=34 全域が再現 (K3613/K3614 の信頼性強化)。
- いずれも CLAIM (empirical law) の等価・交叉検証であり全称定理
  ではない。

## 6. 慣例の開示

- engine.js は kit ピンと byte-exact (git-blob 563e361faf,
  sha256 865b2f7168e31179)。正典 claims は repo の git-blob と
  照合済み (def2d5_theirs 00b3fc261a, def3d8 cabc1900b2,
  def3d9 c1c8981ead, def4d8 e08109d08b, def4d9 3fb8e3071a)。
- 11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権・
  check.py/build.py 未実行 (scheduled task, PC 到達不可)。

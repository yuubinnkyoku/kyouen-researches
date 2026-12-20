# involution-theta0-1320z (fast lane s11 1320z task)

K2728 (FAMDEBUT ATLAS) 次課題 1「7 形式窓依存 involution の機構解明」への回答。
7 対の達成集合スワップ (ep− のみ / ep+ のみ) の代数的機構を **θ₀ 置換
(theta0 substitution)** として特定した。

## 何がわかったか

1. **θ₀-degeneracy 補題 [PROVED]**: 窓領域 W_k = (π/(4k−3), π/(4k−5))
   の内部で符号付き原子曲線 (f_{2r} = sin(2rθ−π/4)・g_{2r} = sin(2rθ+π/4)・
   '1' = 1/√2、各 ±) が交差する点はすべて共有窓境界
   θ₀ = π/(4k−4) に等しい (三角方程式のケース解析で全称証明・
   k=8..30 の 23 点で機械検証: 交差の θ₀ からの偏差 < 7e−17)。
   θ₀ での一致族は 5 族 (k 奇数は +1):
   P (a+b = 2k−2: f_a = −f_b・g_a = g_b) / Q (a+b = 4k−4:
   f_{X−4} = g_X・g_{X−4} = f_X) / R (f_{X−2} = g_{X−2} = '1') /
   E (f_X = g_2) / A (f_2 = −g_X) / Z (k 奇数: f_{k−1} = 0)。
   交差数は 4·floor((k−2)/2)+14 (+1・k 奇数)。
2. **successor map [COMPUTED k=8..15]**: 各 ep− のみ形式を達成する
   5-部分集合を特定し、同一部分集合がもう一方の窓の midSpot でどの形式の
   値を取るかを全列挙で追跡。結果は rung 記法 X = 2K で k 普遍
   (部分集合数は k 非依存の定数):
   S1 +2g{X−2}↔+2f{X−2} (6)・S2 +g{X−4}+g{X}↔+f{X−4}+f{X} (34)・
   S3 −f{X−10}+g{X}↔−f{X−10}+f{X−4} (4)・
   S4 −f{X−6}+g{X−2}↔−f{X−6}+f{X−2} (4)・
   S5 −f{X−4}+f{X}↔+f{X}−g{X} (4)・
   S6 −f{X−4}+g{X−4}↔+g{X−4}−g{X} (4)・
   S7 −f{X−4}+g{X−4}↔+f{X}−g{X} (4・S6 と 8 部分集合を分割)・
   exit S8 +f{X−4}+g{X−4}→+g2+f{X−4} (2)・
   exit S9 +f{X}+g{X}→+g2+g{X} (2・+g2+g{X} は ep− pin)。
   各リンクは原子ごとの θ₀ 一致族置換 (Q/R/P/E) として読める
   (例: S2 は g{X−4}→f{X}・g{X}→f{X−4} の Q 置換、S8 は g{X−4}→g2 の
   P 置換)。
3. **θ₀ 一致の全 k 検証 [COMPUTED k=8..30]**: S1–S9 の 9 リンクは
   23/23 点すべてで θ₀ で厳密に同値 (|Δ| < 1e−12)。
   K2728 の提示ペア #4–#7 は θ₀ で不一致 (#4/#6 は窓領域内で交差なし・
   #5/#7 は k 依存 s* で交差し s→4 へ収束: #5 は 4.5703 (k=8) →
   4.1908 (k=30)、#7 は 3.0633 → 3.7782)。提示ペアと機構ペア (successor)
   が一致するのは #1 のみ。#2/#3 は θ₀ で同値だが successor ではない
   (#2 LHS の successor は exit S8・#3 LHS の successor は S2)。
4. **θ₀ 値クラス**: スワップ 14 形式 + exit 2 形式は θ₀ で 5 クラスに崩壊:
   A {+2g{X−2}, +2f{X−2}} / B {+f{X−4}+g{X−4}, +f{X−4}+f{X},
   +g{X−4}+g{X}, +f{X}+g{X}, +g2+f{X−4}, +g2+g{X}} /
   C {−f{X−10}+g{X}, −f{X−10}+f{X−4}} /
   D {−f{X−6}+g{X−2}, −f{X−6}+f{X−2}} /
   E {−f{X−4}+f{X}, −f{X−4}+g{X−4}, +f{X}−g{X}, +g{X−4}−g{X}}。
   successor はクラス保存 (θ₀ 近傍の分支では連続性 + 補題から [PROVED]、
   midSpot 間は k=8..15 の実測で [COMPUTED])。
5. **partB (セッション内実行・famdebut kit の achieve.json 依存)**:
   ep− のみ × ep+ のみの 49 組合せの trig 交差行列では 15 (k=8)・
   17 (k=9..15)・18 (k=16..30) 組が窓領域内のどこかで交差し、
   「領域内交差」だけではスワップ対を特徴づけられない
   (例: k=10 で +2g18×+f16+f20 が s* = 4.1763 で交差)。機構の特徴づけは
   successor map + θ₀ 一致 (partB2) による。

## ファイル

- `inv1.js` — 実験本体。モード A (successor map・全列挙・k は INV_KS 環境
  変数・既定 10,12) / B (49 組合せ交差行列・famdebut-atlas-1210z kit の
  achieve.json を読む) / B2 (S1–S9・K4–K7 の θ₀ 一致と交差 s*・k=8..30) /
  C (符号付き原子交差補題の機械検証・k=8..30) / pub (A+B2+C・
  achieve.json 非依存の出版用構成)。
- `diag.js` — θ₀ 一致族の診断ダンプ (k=10, 11 の全交差対リスト)。
- `model.js` — famdebut-atlas-1210z kit と同一 (sha256 56eaf81d…)。
- `outputs/inv1-results.json` — pub モード結果
  (sha256 b885fa7a…・2 回実行で byte 一致を確認)。

## 実行方法

```sh
INV_KS=8,9,10,11,12,13,14,15 node inv1.js pub   # 約 5 分・自己完結
node inv1.js B2                                  # 純 trig・数秒
node inv1.js B                                   # famdebut kit の achieve.json が必要
node diag.js                                     # 族の目視確認
```

## 検証状況

- 決定性: `outputs/inv1-results.json` は pub モード 2 回実行で byte 一致。
- partB は famdebut-atlas-1210z-20261220 kit の `outputs/achieve.json`
  (出版済み・blob SHA 照合済み) を読む。セッション内で 2 回実行し
  byte 一致を確認したが、出版 results JSON には含めない
  (依存ファイルサイズの都合・上記 5 に数値を記録)。
- check.py / build.py は未実施 (repo checkout なし・慣例開示)。

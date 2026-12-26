# mscan200: ROSTER-200-EXACT（完全 witness 名簿の h ≤ 200 拡大）

- 日時: 2026-12-26 1235Z（fastlane 1113z セッション・成果 4）
- 前段: K3432（MN-REDUCE・CASEA-WINDOW・mscan 完全列挙・1831 witness）・
  K3433（CASEB-EMPTY・K-DIV・ROSTER-EXACT）・K3447（K-2ADIC）・
  K3448（K-DIV-H: k = jh+1・K-LOW-UNIVERSAL: k ≥ 12）・
  K3449（J-PARITY-NEC・J-COVERAGE・J-CROSS）
- 本キットの検証器: `scripts/mscan200-verify.js`（compact 生成 + 全検証・BigInt 決定性）
- 入力データ: 出版済み `dmin-mnscan-1015z-20261226/scripts/ksolve.js` v2
  （**無変更**・本キットの MANIFEST 前提・repo 上で sha256 固定）と
  出版済み `kfam-1113z-20261226/outputs/jfam-j{1..8}-2-200.json`

## 概要

出版済み ksolve.js v2 の mscan（BCAP=0）を h ∈ {121..200} の 80 帯に
適用した。mscan の完全性は K3432 CASEA-WINDOW 定理（m < 2h²t/(t+h) の
m-scan は b について完全）に基づくため、これは **h ∈ {121..200} の
完全列挙** である。

- **2822 witness・80 帯すべてで nHits ≥ 1（欠落帯 0）**。
  h ∈ {2,3} は空名簿のまま（DMIN-DICHOTOMY と整合）。
- 出版済み名簿（h ∈ {4..120}・1831）と合わせて、
  **完全名簿は h ∈ {4..200}・4653 witness** に拡大。
  1831 + 2822 = 4653。
- 定理回帰（全 2822 witness・BigInt・違反 0）:
  K-PARAM/kInt・K-2ADIC（K3447: h 奇 ⟺ k ≡ 0・h 偶 ⟺ k ≡ 1 mod 4）・
  K-DIV-H（K3448: h | k−1・j = (k−1)/h）・
  J-PARITY-NEC（K3449: h 奇 ⟹ j 奇 かつ jh ≡ 3 mod 4・j 偶 ⟹ h 偶）。
- j 分布: j=1: 33・j=2: 29・j=3: 34・j=4: 46・j=5: 11・j=6: 11・
  j=7: 10・j=8: 21・j>8: 2627。
- **J8-CROSS-EXACT**: j ≤ 8 スライス 195 witness が K3449 J-COVERAGE の
  h ∈ {121..200} 族 witness と (h,t,b,k) 双方向完全一致
  （mscanNotInFamily = 0・familyNotInMscan = 0）。名簿 mscan・
  族除数方程式・検証ラダーの 3 経路が h ≤ 200 全域で一致。
- 極値: 最大 M = 321821882956205708688030607063140516516865 ≈ 3.22e41
  （h=192）・最大 k = 7694514514082305 ≈ 7.69e15（h=192）・
  最小 M = 8855457119041・**最小 k = 128 = 127+1**（h=127・j=1・
  Family A 帯。K3448 K-LOW-UNIVERSAL の構造予測どおり k = h+1）。
  j=1 の 33 個は FAMA-COVERAGE の新 witness 33 個と完全一致。

## 再現手順

```sh
# 1. 生の mscan（出版済み ksolve.js v2・無変更・約 80 秒）
node ../dmin-mnscan-1015z-20261226/scripts/ksolve.js mscan 121 160 0 > raw-121-160.json
node ../dmin-mnscan-1015z-20261226/scripts/ksolve.js mscan 161 200 0 > raw-161-200.json

# 2. compact 名簿の生成（scripts/mscan200-verify.js compact）
node scripts/mscan200-verify.js compact raw-121-160.json 121-160 outputs/mscan200-121-160.json
node scripts/mscan200-verify.js compact raw-161-200.json 161-200 outputs/mscan200-161-200.json

# 3. 全検証（定理回帰 + 族交叉 + summary 生成）
node scripts/mscan200-verify.js
```

生の mscan 出力（各 hit に y・A・m・n・pts まで含む完全検証済みデータ）
は大きいため本キットには含めない。ksolve.js の mscan は各 hit を
素因数分解に基づく完全検証器（クラスがちょうど 3 点・(-h,h,0) 形・
D = h・原始性・D 恒等式）に通してから出力するため、compact 名簿の
各 witness は幾何検証済みである。全数値は決定的（乱数不使用・
Pollard-Brent のみでミリ秒欄以外は再現可能）。

**注意（再生成の経緯）**: 本キットは実行環境リセットにより一度失われた
ローカル成果物を、出版済み ksolve.js（sha256 照合済み）から再生成した
ものである。再実行で 2822 witness・全定理違反 0・j 分布・極値・
族交叉 195/195 がすべて初回実行と完全一致したことを確認の上で
出版している。

## ファイル

- `scripts/mscan200-verify.js` — compact 生成 + 検証器
- `outputs/mscan200-121-160.json` — compact 名簿（h ∈ {121..160}・1265 witness）
- `outputs/mscan200-161-200.json` — compact 名簿（h ∈ {161..200}・1557 witness）
- `outputs/mscan200-summary.json` — 検証サマリ
- `MANIFEST-sha256` — 上記 5 ファイル（MANIFEST 自身を除く）の sha256

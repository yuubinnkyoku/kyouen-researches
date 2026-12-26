# mscan240: ROSTER-240-EXACT（完全名簿の h ≤ 240 拡大）+ J8-CROSS-240

- 日時: 2026-12-26 1205Z（fastlane 1113z セッション・成果 6）
- 前段: K3432/K3433（mscan 完全性・名簿 h ≤ 120）・K3447（K-2ADIC）・
  K3448（K-DIV-H）・K3449（J-PARITY-NEC・J-COVERAGE）・K3451（ROSTER-200）・
  K3452（J-PARITY-DUAL・HJ-CENSUS-200）
- 本キットの検証器: `scripts/mscan240-verify.js`（compact 生成 + 全検証・
  BigInt 決定性・定理回帰 5 本・族交叉・センサス延長）
- 入力データ: 出版済み `dmin-mnscan-1015z-20261226/scripts/ksolve.js` v2
  （無変更）と出版済み `kfam-1113z-20261226/outputs/jfam-j{1..8}-201-240.json`
  （本追加分）

## 概要

出版済み ksolve.js v2 の mscan（BCAP=0）を h ∈ {201..240} の 40 帯に適用。

- **1843 witness・40 帯すべてで nHits ≥ 1（欠落帯 0）**。
  完全名簿は **h ∈ {4..240}・6496 witness** に拡大（4653 + 1843）。
- 定理回帰（全 1843・BigInt・違反 0）: K-PARAM/kInt・K-2ADIC（K3447）・
  K-DIV-H（K3448）・J-PARITY-NEC（K3449）・**J-PARITY-DUAL（K3452）**。
  (h mod 4, j mod 4) の支持は理論どおり 6 セルのみ
  （(1,3)=453・(3,1)=479・(0,0)=264・(0,2)=166・(2,0)=246・(2,2)=235）。
- **J8-CROSS-240**: j ≤ 8 スライス 149 witness が族走査
  （出版済み jfam.js・h ∈ {201..240}・全フィルタ + verifyTB）の 149 個と
  (h,t,b,k) 双方向完全一致（j 別 57/20/17/29/10/1/6/9・不一致 0）。
  三経路一致（名簿 mscan・族除数方程式・検証ラダー）が h ≤ 240 に拡大。
- 新極値: **最大 M ≈ 1.05e43**（h=233・t=25298446・b=128001069818902・
  k = 29824255162287796 ≈ 2.98e16。h=192 の旧記録 3.22e41 の約 32 倍）・
  最小 M = 146193917258825・最小 k = 204 = 203+1（h=203・j=1・
  Family A・h ≡ 3 mod 4 ✓）。
- **多重度新記録: 27 at (h,j) = (223, 1)**（Family A 帯 1 帯に 27 witness。
  K3452 の旧記録 14 at (199,9) を更新。多重度の非有界性の更なる証拠）。
  h ∈ {201..240} の (h,j) 対は 1714（多重度分布 1:1657・2:35・3:11・4:4・
  5:3・6:1・9:1・10:1・27:1）。
- センサス延長: h ∈ {201..240} で j ≤ 64 のうち 53 個の j が実現
  （残り 11 個は h ≤ 200 側で実現済みなので h ≤ 240 全体では
  j ≤ 64 全実現は不変）。

## 再現手順

```sh
# 1. 生の mscan（出版済み ksolve.js v2・無変更）
node ../dmin-mnscan-1015z-20261226/scripts/ksolve.js mscan 201 220 0 > raw-201-220.json
node ../dmin-mnscan-1015z-20261226/scripts/ksolve.js mscan 221 240 0 > raw-221-240.json

# 2. compact 名簿の生成
node scripts/mscan240-verify.js compact raw-201-220.json 201-220 outputs/mscan240-201-220.json
node scripts/mscan240-verify.js compact raw-221-240.json 221-240 outputs/mscan240-221-240.json

# 3. 族走査（出版済み jfam.js・無変更・../kfam-1113z-20261226/scripts/）
node ../kfam-1113z-20261226/scripts/jfam.js 1 201 240 verify > ../kfam-1113z-20261226/outputs/jfam-j1-201-240.json
# ... j = 2..8 同様

# 4. 全検証
node scripts/mscan240-verify.js
```

## ファイル

- `scripts/mscan240-verify.js` — compact 生成 + 検証器
- `outputs/mscan240-201-220.json` — compact 名簿（h ∈ {201..220}・875 witness）
- `outputs/mscan240-221-240.json` — compact 名簿（h ∈ {221..240}・968 witness）
- `outputs/mscan240-summary.json` — 検証サマリ（違反 0・j 分布・mod4 表・
  極値・族交叉 149/149・多重度・per-j 表）
- `MANIFEST-sha256` — 上記 5 ファイル（MANIFEST 自身を除く）の sha256

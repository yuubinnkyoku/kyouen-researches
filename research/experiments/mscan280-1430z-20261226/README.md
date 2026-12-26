# mscan280: ROSTER-280-EXACT（完全名簿の h ≤ 280 拡大）+ J8-CROSS-280

- 日時: 2026-12-26 1430Z（fastlane 1113z セッション・成果 11）
- 前段: K3432/K3433（mscan 完全性・名簿）・K3447（K-2ADIC）・K3448
  （K-DIV-H）・K3449（J-PARITY-NEC・J-COVERAGE）・K3451（ROSTER-200）・
  K3452（J-PARITY-DUAL・HJ-CENSUS-200）・K3460（ROSTER-240-EXACT・
  J8-CROSS-240）
- 本キットの検証器: `scripts/mscan280-verify.js`（mscan240-verify.js の
  範囲変更のみ・compact 生成 + 全検証・BigInt 決定性・定理回帰 5 本・
  族交叉・センサス延長）
- 入力データ: 出版済み `dmin-mnscan-1015z-20261226/scripts/ksolve.js` v2
  （無変更・sha256 78061e55…照合済み）と出版済み
  `kfam-1113z-20261226/outputs/jfam-j{1..8}-241-280.json`（本追加分）。

## 概要

出版済み ksolve.js v2 の mscan（BCAP=0）を h ∈ {241..280} の 40 帯に適用。

- **2038 witness・40 帯すべてで nHits ≥ 1（欠落帯 0）**。
  完全名簿は **h ∈ {4..280}・8534 witness** に拡大（6496 + 2038）。
- 定理回帰（全 2038・BigInt・違反 0）: K-PARAM/kInt・K-2ADIC（K3447）・
  K-DIV-H（K3448）・J-PARITY-NEC（K3449）・J-PARITY-DUAL（K3452）。
  (h mod 4, j mod 4) の支持は理論どおり 6 セルのみ
  （(1,3)=493・(3,1)=461・(0,0)=306・(0,2)=240・(2,0)=298・(2,2)=240）。
  PHASE-2ADIC（K3462）の許容セルと完全一致。
- **J8-CROSS-280**: j ≤ 8 スライス 102 witness が族走査
  （出版済み jfam.js・h ∈ {241..280}・全フィルタ + verifyTB）の 102 個と
  (h,t,b,k) 双方向完全一致（j 別 13/22/17/24/2/3/7/14・不一致 0）。
  三経路一致（名簿 mscan・族除数方程式・検証ラダー）が h ≤ 280 に拡大。
- 新極値: **最大 M ≈ 2.52e44**（h=278・t=42969631・
  b=369275405605309・k = 102658574703756037 ≈ 1.03e17。
  K3460 の旧記録 1.05e43 の約 24 倍）・**最大 k ≈ 1.03e17 も更新**。
  最小 M = 521956666873385・最小 k = 244 = 243+1（h=243・j=1・
  Family A・h ≡ 3 mod 4 ✓）。
- 多重度: (h,j) ペア最大 11 at (248,2), (261,3)（記録 27 at (223,1) は
  不変）。帯あたり witness 数の最大は 87 at h=272（h=262: 83・
  h=257: 80・h=254: 78・h=248: 77。全名簿の帯レベル最大は
  h=223 の 90 が不変）。h ∈ {241..280} の
  (h,j) 対は 1925（多重度分布 1:1858・2:47・3:10・4:6・5:2・11:2）。
- センサス延長: h ∈ {241..280} で j ≤ 64 のうち 58 個の j が実現
  （未実現 6 個 {22,25,37,49,53,64} は h ≤ 240 側で実現済みなので
  h ≤ 280 全体で j ≤ 64 全実現は不変）。

## 再現手順

```sh
# 1. 生の mscan（出版済み ksolve.js v2・無変更）
node ../dmin-mnscan-1015z-20261226/scripts/ksolve.js mscan 241 260 0 > raw-241-260.json
node ../dmin-mnscan-1015z-20261226/scripts/ksolve.js mscan 261 280 0 > raw-261-280.json

# 2. compact 名簿の生成
node scripts/mscan280-verify.js compact raw-241-260.json 241-260 outputs/mscan280-241-260.json
node scripts/mscan280-verify.js compact raw-261-280.json 261-280 outputs/mscan280-261-280.json

# 3. 族走査（出版済み jfam.js・無変更・../kfam-1113z-20261226/scripts/）
node ../kfam-1113z-20261226/scripts/jfam.js 1 241 280 verify > ../kfam-1113z-20261226/outputs/jfam-j1-241-280.json
# ... j = 2..8 同様

# 4. 全検証
node scripts/mscan280-verify.js
```

## ファイル

- `scripts/mscan280-verify.js` — compact 生成 + 検証器
- `outputs/mscan280-241-260.json` — compact 名簿（1014 witness）
- `outputs/mscan280-261-280.json` — compact 名簿（1024 witness）
- `outputs/mscan280-summary.json` — 全検証サマリ（allTheoremsPass: true）
- `MANIFEST-sha256` — 上記 4 ファイル + README（MANIFEST 自身を除く）の sha256

## スコープと注意

- mscan の完全性スコープは K3432/K3433（Case A・m < 2h²·t/(t+h)）と
  同じ前提。40 帯すべて nHits ≥ 1 で名簿の「帯抜け」なし。
- 定理回帰は有限照合であり、K-2ADIC/K-DIV-H/J-PARITY 系の全称主張の
  根拠は各 item の紙の証明。
- 多重度・極値の記録は有限観測（h ≤ 280）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。

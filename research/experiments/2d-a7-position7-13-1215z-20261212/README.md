# 2D a=7 — (7,13)@21 UNSAT 完走: position(7) ≥ 14・cap(7,13) ≤ 20

- 日時: 2026-12-12 1215z セッション（高速レーン自律実行）
- エンジン: colfull6（mode=sym・K2185 の補題A/B に基づく・系譜 colfull5 K2164）
- 主張: **(7,13)@21 UNSAT 完走 2,354,704 nodes**（timeout なし・単回実行）

## 結論

- 下方遺伝で UNSAT@21 は T ≥ 21 をすべて排除 → **cap(7,13) ≤ 20**。
- 単調性（K2165）で b ≤ 13 のすべてで cap(7,b) ≤ 20 →
  **position(7) ≥ 14**（従来 ≥ 13 から改善）。
- position 系列: a=1..6 = 3,5,7,9,12,13（position(6)=13 は K2160 erratum）に続き、
  a=7 は **≥ 14**。position(6)=13 との単調性（K2165）と整合。
- a=7 行の貪欲表（K2163）の b=13 エントリ: ∈[17,21] → **∈[17,20]**。
- 補題S紙下界は ⌈(3·7+3)/2⌉ = 12。完全列挙による改善は +2。

## 主 run

`output/v6s_7x13_21.json`:

```
a=7 b=13 T=21 status=UNSAT
nodes=2,354,704  sumPruned=602,807,064  symPruned=140  checks=48,886,795,245
ms=485,924 (wall・単独実行)  timeout=なし（maxsec 14400 に対し大きい余裕）
nCol=6,358  nCirc=31,333  quads=37,691 (kept=25,798 drop4=5,005 drop22=6,888)
engine=colfull6  mode=sym  maskWords=3
```

- 単回実行（rerun 未実施・次回候補）。UNSAT のため witness なし。

## sym 分岐構造の検証

- 第1列トリプル総数 C(13,3) = 286。symPruned=140 は非正準側の刈り数で、
  286 = 140（刈り）+ 140（対の正準代表）+ 6（自己対称・両側探索）と
  分解が一致する（b=13 奇数の自己対称トリプル数 (b−1)/2 = 6・
  K2185 補題B と完全整合）。
- noflip 等価ノード数は約 2·2,354,704（b 奇数のため自己対称6トリプル分
  だけ少ない）。colfull5 で同 run を行う場合の約半分の計算量。

## 健全性の依拠 chain

1. colfull5 の健全性（多語ビットマスク・K2164 校正5件完全一致）。
2. colfull6 のトリガーフィルタは木保存（K2185 補題A・紙証明 +
   noflip 5インスタンスで colfull5 出版値と nodes/sumPruned/witness
   完全一致——(7,12)@21 964,973n も含む）。
3. colfull6 sym の第1列正準制限は SAT/UNSAT 保存（K2185 補題B・紙証明 +
   sym 5インスタンス verdict/witness 一致・(3,6)/(7,12) で厳密半減則成立）。
4. 本 run は上記すべての上での UNSAT 完走（timeout なし）。

## 再現

```sh
node scripts/colfull6.js 7 13 14400 output/v6s_7x13_21.json sym
```

- scripts/ は kit `2d-colfull6-engine-1210z-20261212` とバイト同一
  （colfull6 `3d789655…`・colfull5 `fe9f619f…`・twod_capacity3
  `86fc5e20…`・ablib `04d82a10…`・sha256 は MANIFEST-sha256 参照）。

## エピステミック状態

- position(7) ≥ 14・cap(7,13) ≤ 20: 完全列挙（上記 chain による
  UNSAT 完走・厳密）。単回実行開示。
- position(7) の確定には (7,14)@21 の SAT が必要（実行中・結果は次回）。
  UNSAT なら position(7) ≥ 15 にさらに更新。
- cap(7,13) の下限は貪欲 18（K2163）→ cap(7,13) ∈ [18,20]。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py
  未実行（repo checkout なし・慣例開示）。

## 次回候補

1. (7,14)@21 sym（position(7) = 14 の確定または ≥ 15 への更新）。
2. (7,13)@21 rerun（決定性二重確認）。
3. (7,12)@19・(7,13)@19/@20 で cap(7,12) ∈ [18,20]・cap(7,13) ∈ [18,20]
   の確定。

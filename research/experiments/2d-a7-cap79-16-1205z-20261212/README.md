# 2D a=7 cap(7,9)=16 exact — (7,9)@17 UNSAT complete run

- 日時: 2026-12-12 1205z セッション（高速レーン自律実行）
- エンジン: colprof5（v5 多語マスク・全 n 健全・K2164）
- 主張: **(7,9)@17 UNSAT 完走 4,699,552 nodes**（timeout なし・単回実行）

## 結論

出版済み (7,9)@16 SAT 332,189n（kit `2d-a7-row-precision-20261212`・K2180）と
本 run の UNSAT@17 を合わせて **cap(7,9) = 16 が完全確定**（完全列挙による単点値）。

- 素朴法則 cap(7,b)=b+6 の b=9 での上側破綻は**ちょうど +1**（法則値 15 に対し実値 16）。
- a=7 行の精確値: cap(7,7)=14, cap(7,8)=14, **cap(7,9)=16**。
- cap(7,9)=16 は cap(7,10) の法則値（16）に等しい——b を1つ増やして法則値に
  追いつく形。交互振動パターン（K2180）の b=9 エントリが確定値に。

## 主 run

`output/cp5_7x9_17.json`:

```
a=7 b=9 T=17 status=UNSAT
nodes=4,699,552  sumPruned=360,075,132  checks=53,836,758,441
ms=896,756 (wall, 単一コア混雑下)  timeout=なし（maxsec 7200 に対し余裕）
nCol=1545  nCirc=11865  engine=colprof5  maskWords=2
```

- 単回実行（rerun 未実施・下記「再現」参照）。UNSAT のため witness なし。

## 較正（クロスマシン決定性）

本 kit の `output/cal_cp5_7x7_14.json`・`cal_cp5_7x7_15.json` は、出版 kit
`2d-a7-row-precision-20261212` の同名較正 run の**別マシンでの独立再実行**である。

| run | 出版値 nodes / sumPruned / checks | 本再実行 nodes / sumPruned / checks |
|---|---|---|
| (7,7)@14 SAT | 28,074 / 975,142 / 95,062,414 | 28,074 / 975,142 / 95,062,414（完全一致） |
| (7,7)@15 UNSAT | 686,004 / 21,663,467 / 3,115,332,176 | 686,004 / 21,663,467 / 3,115,332,176（完全一致） |

- witness（@14）も完全一致。相違は wall ms のみ（負荷差）。
- colprof5 の探索は決定的であり、nodes・sumPruned・checks はマシン非依存。

## 再現

```sh
node scripts/colprof5.js 7 9 17 7200 output/cp5_7x9_17.json
node scripts/colprof5.js 7 7 14 7200 output/cal_cp5_7x7_14.json
node scripts/colprof5.js 7 7 15 7200 output/cal_cp5_7x7_15.json
```

- scripts/ は出版 kit `2d-a7-row-precision-20261212` とバイト同一
  （sha256 は MANIFEST-sha256 参照・colprof5 `894cb0ff…`・
  twod_capacity3 `86fc5e20…`・ablib `04d82a10…`）。

## エピステミック状態

- cap(7,9)=16: 完全列挙（UNSAT 完走 + 出版 SAT witness）。単回実行開示。
  健全性は colprof5（K2164）+ 上記クロスマシン較正一致に依拠。
- cap(7,10) ≥ 16・cap(7,11) ≥ 17・cap(7,12) ∈ [18,20] は従来通り
  （K2180）。11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。

## 次回候補

1. (7,10)@17 UNSAT なら cap(7,10)=16（法則値と一致・a=7 行 b=10 成立）。
   colprof5 で `node colprof5.js 7 10 17 7200 …`。
2. (7,9)@17 rerun による決定性二重確認（ノード数完全一致を期待）。
3. cap(7,12) ∈ [18,20] の確定: (7,12)@19（colfull6 sym が有望・別 kit 参照）。

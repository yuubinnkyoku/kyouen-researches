# 2d colfull7 7x13 sym7 SPD840 1555z — 第三者検証 xcheck 1740z

長期レーン（2026-12-12 1740z・1710zセッション継続）。出版キット
`2d-colfull7-7x13-sym7-spd840-1555z-20261212`（(7,13)@21 sym7 完走・
K2195 Lemma D SPD=840 予言の機械確認）の第三者検証キット。

## 総合判定: XCHECK_SPD840 OK（X1〜X5 全軸 PASS）

## X1: pin（scripts/x1_pin_check.sh → output/x1_pin_check.txt）

**13/13 PASS**。エンジン3本（colfull7.js db80badd…・ablib.js 04d82a10…・
twod_capacity3.js 86fc5e20…）は spd840 キット MANIFEST と一致し、
**1250z recursive-flip キット MANIFEST-sha256.txt とも同一pin（クロスキット
3/3・バイト一致）**。出版出力3件（cf7_7x13_21_sym7・較正2件）も pin 一致。
追加で: 1250z battery1 の (5,9)@15 sym7 出版run（2d43fb02…）・K2163 の
colfull6 (7,13)@21 sym 出版run（1215zキット・589383eb…）・colfull6 エンジン
（3d789655…）と colfull6 (5,11)@15 sym 出版較正（aaac179b…）を取得・pin検証。

## X2: 較正再実行（scripts/run_x2_cal.sh → output/cal36_rerun.json 他）

- (3,6)@9 sym7: **43 nodes** — 出版較正と ms 以外全フィールド一致。
- (5,11)@15 sym7: **109,014 nodes・symPrunedDeep=400** — 同じく一致。
- (5,9)@15 sym7 probe: **5,317 nodes・symPrunedDeep=160** — 1250z battery1
  出版runと ms 以外完全一致（b=9 の SPD=160 観測の直接再現）。
- クロスキット決定性: (3,6)@9 の rerun（sym7・sym 両モード）は
  **1250z recursive-flip キット battery2 の出版run（o_3x6_sym7.json・
  o_3x6_sym.json）と sha256 完全一致**（ms を含む・異コンテナ・異セッション
  での全バイト再現）。

## X3: 主計算再実行（scripts/run_x3_main.sh → output/cf7_7x13_21_sym7_rerun.json・x3_verdict.json）

**(7,13)@21 colfull7 sym7 完走 603,260 ms（出版 1,038,792 ms）で
全19フィールドが出版値と一致（X3-RERUN-OK・bad=0）**: UNSAT・
nodes=2,321,795・symPruned=140・**symPrunedDeep=840**・
checks=48,068,451,371・sumPruned=594,328,878・symPruned=140・nCol=6,358・
nCirc=31,333・quadsKept=25,798・drop4=5,005・drop22=6,888・quadsPat31=0・
maskWords=3。決定性の第三者確認（出版は単回実行開示だった）。

## X4: Lemma D 算術（scripts/x4_lemma.js → output/x4_lemma.json）

**X4-LEMMA-OK**:
- SPD(b) = ((b−1)/2)×(C(b,3)−(b−1)/2)/2 の3点が観測と厳密一致:
  **b=9: 4×(84−4)/2 = 160**（(5,9)@15 sym7 観測 160）・
  **b=11: 5×(165−5)/2 = 400**（(5,11)@15 sym7 観測 400）・
  **b=13: 6×(286−6)/2 = 840**（(7,13)@21 sym7 観測 840）。
- 節点削減: colfull6 sym 2,354,704n → colfull7 sym7 2,321,795n =
  **−1.3976%**（出版主張 −1.40% と一致）。
- symPruned=140 不変（colfull6 sym 出版run と colfull7 sym7 rerun で同一・
  第1列制限は sym7 でも不変の出版主張を確認）。
- **盤面レベルカウンタ（nCol・nCirc・quadsKept・drop4・drop22・quadsPat31・
  maskWords）が colfull6 sym と colfull7 sym7 で完全一致**（列挙レベルの
  クロスエンジン整合。差異は探索順依存カウンタ nodes/checks/sumPruned/
  symPrunedDeep/ms のみで、いずれも engine/mode 説明と整合）。
- quadsPat31=0（[3,1] 不存在の防御カウンタ）・verdict UNSAT 両エンジン一致。

## X5: sym回帰 + クロスエンジン（output/cal36_sym_rerun.json 他）

- (3,6)@9: sym と sym7 が出力完全一致（b 偶数で sym7==sym の出版主張どおり）。
- (5,11)@15 sym: **111,396 nodes** — colfull7 sym と出版 colfull6 較正
  （v6s_5x11_15.json）の両方と一致。
- **colfull6 による (5,11)@15 sym 再実行（4,781 ms）が出版 colfull6 較正と
  ms 以外完全一致**（エンジン入手経路も pin 検証済み）— colfull6↔colfull7
  のクロスエンジン確認が (7,13) の盤面カウンタに加えて較正点でも成立。

## エピステミックな区分

- 本キットは (7,13)@21 UNSAT（cap(7,13) ≤ 20・K2163）の異エンジン世代に
  よる交叉確認の第三者検証であり、11×11 空盤の勝敗には影響しない。
  **11×11 空盤は UNKNOWN のまま**・verdicts 不消費。
- Lemma C・Lemma D は全称・紙証明（K2195）。本キットの数値は有限実験。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。
  パソコン到達不可（scheduled task 実行）。

## ファイル

- scripts/: x1_pin_check.sh・run_x2_cal.sh・run_x3_main.sh・x4_lemma.js
- input/: エンジン4本（colfull7・ablib・twod_capacity3・colfull6・pin検証済み）+
  出版run 6件（spd840主計算・較正2件・1250z (5,9) battery・K2163 (7,13)
  colfull6・colfull6 (5,11) 較正）
- output/: x1_pin_check.txt（13/13）・x3_verdict.json（X3-RERUN-OK 19/19）・
  cf7_7x13_21_sym7_rerun.json・較正・sym回帰・(5,9) probe・colfull6
  クロスの各rerun JSON・x4_lemma.json（X4-LEMMA-OK）・cal_rerun_output.txt

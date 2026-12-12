# 2d colfull7 7x13 sym7 SPD840 1555z — (7,13)@21 sym7 完走・K2195 の SPD=840 予言の機械確認

2026-12-12 1555z 長期レーンセッション。K2195（colfull7 再帰的flip正準化）
の未解決①「b=13 の SPD=840（=6×140）falsifiable 予言の検証」を実行した。

## 主結果

- **(7,13)@21 colfull7 sym7 UNSAT 完走: nodes = 2,321,795**（単回実行・
  timeout なし・1,038,792 ms・1コアを (7,10)@17 colprof5 ジョブと分割）。
- **symPrunedDeep = 840** —— Lemma D の厳密予言
  SPD = ((b−1)/2) × (C(b,3) − (b−1)/2)/2 = 6 × (286−6)/2 = **6 × 140 = 840**
  と厳密一致。b=9: 160・b=11: 400・b=13: 840 の3点すべてで予測式が完全支持。
  SPD が 840 を超えない（列2以降の再帰発火なし）ことも Lemma D の退化予測
  （深さ2）どおり。
- symPruned = 140 は colfull6 sym 出版値（K2163・2,354,704n run）と同一
  （第1列制限は sym7 でも不変）。
- 節点削減: colfull6 sym 2,354,704n → sym7 2,321,795n = **−1.40%**
  （a=7 スケール。(5,9) −3.24%・(5,11) −2.14% と同じく ≤2% 帯で、
  K2195 の低収益確定を補強）。
- verdict 保持: **UNSAT**（colfull6 sym 出版 UNSAT と一致）。
  cap(7,13) ≤ 20（K2163）の異エンジン世代（colfull7 sym7）による交叉確認。
  K2163 の証拠 run は colfull6 sym のまま・本 run は第2確認。
- 補助カウンタ: checks = 48,068,451,371・sumPruned = 594,328,878・
  quadsPat31 = 0（[3,1] は存在しないという出版主張どおり・防御カウンタ）・
  nCol = 6,358・nCirc = 31,333・quadsKept = 25,798・drop4 = 5,005・
  drop22 = 6,888。

## エンジン・較正

- colfull7.js sha256 db80badd…・ablib.js 04d82a10…・twod_capacity3.js
  86fc5e20… —— いずれも出版キット `2d-colfull7-recursive-flip-1250z-20261212`
  と sha256 完全一致（fetch→ローカル→sha256 照合）。
- 較正（本コンテナ・(7,10)@17 と CPU 分割の状態で実行）:
  - (3,6)@9 sym7: **43 nodes**（出版値と完全一致・b 偶数で sym7==sym）。
  - (5,11)@15 sym7: **109,014 nodes・symPrunedDeep=400**（出版値・Lemma D
    予測 5×80=400 と完全一致）。

## 再現手順

```sh
sha256sum scripts/*.js output/*        # MANIFEST-sha256 と照合
node scripts/colfull7.js 3 6 60 /tmp/cal36.json sym7       # 43n 期待
node scripts/colfull7.js 5 11 60 /tmp/cal511.json sym7     # 109,014n・SPD=400 期待
node scripts/colfull7.js 7 13 7200 out.json sym7           # UNSAT 2,321,795n・SPD=840 期待
```

## エピステミック状態

- 本 run は単回実行開示（決定性は出版キットの battery 2回実行
  DETERMINISM_OK=19 BAD=0 による）。UNSAT 主張の第1証拠は colfull6 sym
  出版 run（K2163）であり、本 run は異エンジン世代による交叉確認と
  SPD=840 予言の確認。
- Lemma C・Lemma D は全称・紙証明（K2195）。本キットの数値は有限実験。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py 未実行
  （repo checkout なし・慣例開示）。パソコン到達不可（scheduled task 実行）。

# odd-band-minm-first103-0420z-20261218 — 奇数帯 minM FIRSTHIT 走査（q0∈[101,199] 奇数 50 分母・F=[1,4e8]）+ first(103) 直接確定

高速レーン s11 (0420z) セッション。**状態: クレーム（part1）— 主計算実行中**。

## 着手の判断（重複確認済み）

- 奇数帯 open（witness 既知）残り {161,167} は 0015z 第4弾（commit 227b372d）・
  {191,199} は 0235z レーン（commit 3b0971af）がクレーム済みのため避けた。
- **奇数帯の minM は 113..151 の 5 分母も含めて上界のみ**（0015z 第2/3弾は
  minM 初認証上界を残した・FIRSTHIT 走査は奇数帯全域で未実施）。
  sqMin null の奇数分母（105,115,123,125,133,135,139,… の 31 分母）は
  witness 未知・first も未知。本セッションは
  ① 奇数 50 分母（101..199 奇数全て）+ 偶数アンカー 4 本の FIRSTHIT 走査
    [1,4e8] で minM の確定または minM>4e8 認証・witness 取得、
  ② witness 既知・未クレームで最安の first(103)（K2603 sqMin=279・span 278）
    を 1 回確定補題で直接確定、
  を主目標とする。search_code で first(103) は K2603 上界のみ（0305z 時点で
  確定値なし）・奇数帯 minM 走査の既存主張なしを確認済み。
- K 番号: K2609（K2608 は 0240z 使用済み・K2609 は items になし。
  part2 push 直前に再確認する）。

## 手法（出版キットと同一コード・sha256 照合済み）

1. corn キャッシュ [5,4e8]（corn_build_seg.js・出版 1945z ビルドと
   byte-identical 期待: 10,667,607 素数・128,011,284B）。
2. scan4q.js（出版 sha256 88a2d108…）で 54 ターゲット一括走査
   （visitedF=29,390,799 は出版アンカー値と一致期待）。
   偶数アンカー 78/82/112/164 は出版 minM と完全一致が必須。
3. q103 witness 独立機械検証（verify_witness_q103.js・K2603 census 4 類）。
4. first(103): 構成列挙 s=278（8 分割 ux チャンク・merge）→ minSpan5 →
   first=minSpan5+1（1 回確定補題・M 上界なし）+ 括弧 s=minSpan5−1。

## エピステミック状態（part1 時点）

- 主張なし（計算実行中）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
  check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可
  （scheduled task）。

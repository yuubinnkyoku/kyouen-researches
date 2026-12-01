---
id: K1506
title: "W(3,11) pencil族閉式の全件機検証: X(11)=17,515,355 が列挙で確定（K1504 予測と厳密一致）。定理A duality は q=11 の全395,385,408インスタンスで不一致0、定理B 重複度（q+1/1）と定理C with0_k=17,292·C(11,k)・b_{1,10}=15,851・b_{2,9}=951,060・b_{3,8}=2,853,180・b_{4,7}=5,706,360・b_{5,6}=7,988,904 が全クラス列挙一致、全17,515,355 distinct 族がちょうど{k,11−k}の2 param生成"
kind: verification
status: verified
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: verifies, target: K1504, note: "K1504 の閉式群（定理A/B/C・b_class・X(q)）を q=11 で完全列挙により機械検証。K1504 が予測値としていた X(11)=132·131·(1024−1−11+11/12)=17,515,355 が、全 with0 タプル（35,379,432）の外部ソート dedup と global merge で 17,515,355 に厳密一致し予測から確定値に昇格。定理B の per-param 重複度（{1,10}: 12 タプル/集合・{k,11−k} 2≤k≤5: 1 タプル/集合）と『各 distinct 族はちょうど param k と 11−k の2値のみで生成される』ことも全 17,515,355 族で mult_other=0 として列挙確定。定理A は q=11 全 395,385,408 インスタンス（q=8 までの 14,067,540 を大きく上回る）で dual equal・不一致 0。q=11 の with0_k = 17,292·C(11,k) も全 k で厳密一致。これにより K1504 限界節の『q=11, 13 の追加機械検証は長期レーン規模』は q=11 については約25分の高速レーン計算で達成と判明（3GB RAM 制約下の外部 chunk ソート設計による）"}
  - {type: extends, target: K1499, note: "K1499 の X(q) 数列が q=11 まで確定値で埋まった（q=2..9 列挙/出版 + q=11 本項）。クラス細分 b_{k,11−k} 5クラス全て列挙確定"}
artifacts:
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/w44.js, role: verifier, note: "単一ソース多モード検証器: pass（全インスタンス掃引・定理A instance-level bit 比較・per-k/with0-k 計数・with0 key 書き出し・blocking 決定サンプル）/ dedup（外部 chunk sort + k-way merge）/ globalmerge（{k,q−k} 2重複度検証と X 計数）/ blockingfull。幾何は w39gf.js の再転写 + fieldSpec に q=11 追加のみ"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/README.md, role: manifest, note: "再現手順・q=4/q=5 キャリブレーション（X(4)=1,444・X(5)=9,425 出版一致）・q=11 結果表・誤り履歴の開示"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/pass_summary.json, role: data, note: "q=11 pass: instances 395,385,408=期待値・perK=193,248·C(11,k)・with0K=17,292·C(11,k) 全 k・dual 395,385,408/0・blocking 5,055 サンプル bad 0・wall 776s"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/dedup.log, role: data, note: "k=1/k=10 側 dedup: 190,212 keys → 15,851 uniques 各側（b_{1,10} 閉式一致）"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/dedup2.log, role: data, note: "k=2..9 側 dedup: 951,060/2,853,180/5,706,360/7,988,904 uniques 対称（全 b 閉式一致・per-param 重複度1）"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/globalmerge.log, role: data, note: "globalmerge q=11: distinct_with0_families=17,515,355・mult_k_and_qk=17,515,355・mult_other=0（X(11) 確定・2重複度全件）"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/cal4.log, role: data, note: "q=4 最終コードキャリブレーション: X(4)=1,444・クラス 304/1,140/304・duality 全 OK"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/cal5.log, role: data, note: "q=5 最終コードキャリブレーション: X(5)=9,425・クラス 725/8,700/8,700/725・duality 全 OK・blockingfull r=0 bad=0"}
  - {path: research/experiments/w44-q11-closed-form-verification-20261201/outputs/sha256_w44.txt, role: data, note: "sha256"}
---

# W(3,11) pencil族閉式の全件機検証（X(11)=17,515,355 確定）

## 検証内容（全て有限完全列挙・q=11・単一実装+二重キャリブレーション）

K1504（全称証明済み）の閉式群を q=11 で独立実装により完全列挙検証した。
幾何・インスタンス定義は K1504 kit（w39gf.js）の再転写で、有限体層に
素数 11 を追加したのみ。検証チャネル:

1. **インスタンス恒等式**: 全順序対 (r,x)×マスクの掃引で
   395,385,408 = (q²+1)(q+1)·(q²+q)·(2^q−2) が厳密一致、
   per-k = 193,248·C(11,k) 全 k 一致。
2. **with0_k（定理C）**: 全 k で 17,292·C(11,k) = (q²+q)C(q,k)(q²+q−1)
   に厳密一致（190,212 / 951,060 / 2,853,180 / 5,706,360 / 7,988,904 対称）。
3. **定理A（duality）**: 各インスタンスで双対タプル (x,r,F_q∖S) を独立
   構成し点集合 bit 比較 → **395,385,408/395,385,408 equal・不一致 0**。
   従来の全件 dualcheck（q=2..8 合計 14,067,540）を1桁超える規模。
4. **定理B（クラス重複度）**: with0 key の k 別外部ソート dedup で
   k=1 側 190,212→15,851（b_{1,10}=q²(q²+q−1)=15,851）、
   k=2..5 側が各 951,060 / 2,853,180 / 5,706,360 / 7,988,904 uniques
   （= with0_k・per-param 重複度1）、k=6..10 対称側も同数。
5. **X(11)（定理C 閉式）**: 10 側の unique ストリームを global merge し
   **distinct with0 族集合 = 17,515,355**、全族がちょうど param k と 11−k
   の2値のみで生成（mult_other=0・q=11 は奇素数なので q/2 クラスなし）。
   K1504 の予測 17,515,355 と厳密一致し、予測から列挙確定値へ昇格。
6. **|W|=131 全件**・**blocking**: 5,055 with0 サンプル bad=0
   （全件再検査は K1490 全称証明があるため省略・サニティチャネル）。

## キャリブレーション（同一最終コード）

- q=4: X(4)=1,444（出版一致）・クラス 304/1,140/304・duality 全 OK。
- q=5: X(5)=9,425（出版一致）・クラス 725/8,700/8,700/725・duality 全 OK・
  blockingfull r=0（900 インスタンス）bad=0。

## 主張の区別

- 本項は**有限完全列挙による検証**（q=11 のみ）。全称定理は K1504 が既に
  持つ（証明は本項に依存しない）。本項の価値は、(a) q=11 という K1504 が
  列挙していなかった素数冪で閉式の数値確定、(b) 独立実装による実装誤り
  チャネル、(c) 定理B の全クラス列挙確定、(d) X(q) 数列の q=11 埋め。
- 11×11 標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費。
- 生 key（約6.5GB）は非出版。全数値は w44.js で再生成可能。

## 残課題・接続

- q=13 同様検証: instances ~ (q²+1)(q+1)(q²+q)(2^13−2) ≈ 7.0×10^9 で
  pass が約2時間超・RAM 内 pairArr が ~5.7GB になり 3GB 環境では
  pair store の外部化が必要（長期レーン相当）。
- q=11 の n_i 表（軌道別）は本項では未実施（K1504 §5 の拡張・別課題）。
- check.py / build.py は repo 全体が sandbox に無く未実行
  （K1474–K1504 と同じ開示）。

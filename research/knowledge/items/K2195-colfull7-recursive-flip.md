---
id: K2195
title: "colfull7 再帰的flip正準化: Lemma C（φ不変prefixの次列でも軌道代表制限が健全）+ Lemma D（valid配置の自己対称列は高々1つ——和 b−1 の一意性）により再帰は深さ2で退化し、b奇数の節点削減は (5,9) −3.2%・(5,11) −2.1% と小さい。b偶数で sym7 木 ≡ sym 木（機械的完全一致）。次回候補④（flip²複合）の閉鎖・低収益確定・SPD=840 予言は (7,13)@21 sym7 完走で機械確認（2,321,795n・−1.40%）"
kind: proposition
status: proved
topics: [circle-4, collinear-4, 2d-grid, engine, symmetry, complete-enumeration, stabilization-length, strip-theorem]
aliases: [colfull7, recursive flip canonicalization, lemma C, lemma D, sym7 mode, self-symmetric column at most one, SPD decomposition]
relations:
- type: extends
  target: K2185
  note: "colfull6 の補題B（第1列反転正準制限・b偶数で nodes_sym=(n+1)/2・b奇数で (n+1+Σ_fixed)/2）を再帰化したのが Lemma C。Lemma D は Σ_fixed の中身（自己対称列0部分木）の構造を特徴付け、再帰が複利しない理由を与える。"
- type: depends_on
  target: K2164
  note: "colfull5 健全エンジン系譜（多語マスク・K2164）。colfull7 は colfull6 と同一のトリガーフィルタ（[4]/[2,2] 除去・木保存）と健全マスクを持ち、noflip/sym モードは colfull5/colfull6 出版値と木完全一致で回帰検証した（(3,6)@9 85/43・(5,10)@15 48,221/24,111・(5,11)@15 218,022/111,396・(7,12)@21 sym 482,487）。"
- type: uses
  target: K2159
  note: "Lemma D の証明は補題S機構（異なる列の2点組のペア和一致 ⟺ 2+2 共円で禁止・2+2 共線は不可能）による。自己対称トリプル {i,m,b−1−i} は常に和 b−1 を含むため、2つ目の自己対称列は必ず和衝突する。"
- type: related
  target: K2163
  note: "a=7 行の列満杯完走 ((7,12)・(7,13)@21) は colfull6 sym で実行済み。将来の奇数 b run（例: (7,15)@21）には sym7 が使えるが、Lemma D の退化により収益は ~2% 以下（(7,13) では −1.40% を機械確認）。b=13 の SPD=840（=6×140）予言は 1555z の (7,13)@21 sym7 完走（2,321,795n・UNSAT）で厳密一致を確認済み。"
artifacts:
- path: research/experiments/2d-colfull7-recursive-flip-1250z-20261212/README.md
  role: proof
  note: Lemma C/D の紙証明・検証バッテリー・SPD 厳密分解・収益定量化の全体記録
- path: research/experiments/2d-colfull7-recursive-flip-1250z-20261212/scripts/colfull7.js
  role: code
  note: "colfull7 エンジン（mode=noflip/sym/sym7）。sym7: dfs に φ不変フラグ inv を伝播し、inv な prefix の次列にも軌道代表制限を適用"
- path: research/experiments/2d-colfull7-recursive-flip-1250z-20261212/scripts/battery.sh
  role: code
  note: 決定的検証バッテリードライバ（19 run・2回実行で決定性確認）
- path: research/experiments/2d-colfull7-recursive-flip-1250z-20261212/output/o_5x11_sym7.json
  role: data
  note: (5,11)@15 sym7 UNSAT 109,014n（sym 111,396n から −2.14%・SPD=400=5×80 は Lemma D 予測と厳密一致）
- path: research/experiments/2d-colfull7-recursive-flip-1250z-20261212/output/o_7x12_sym.json
  role: data
  note: (7,12)@21 sym 482,487n——colfull6 出版値と完全一致（a=7 スケールの回帰）
- path: research/experiments/2d-colfull7-recursive-flip-1250z-20261212/output/determinism.txt
  role: data
  note: battery 2回実行の JSON 全フィールド比較（ms除外）DETERMINISM_OK=19 BAD=0
- path: research/experiments/2d-colfull7-7x13-sym7-spd840-1555z-20261212/README.md
  role: proof
  note: (7,13)@21 sym7 UNSAT 完走 2,321,795n・SPD=840 予言機械確認の実行記録（単回実行・timeoutなし）
- path: research/experiments/2d-colfull7-7x13-sym7-spd840-1555z-20261212/output/cf7_7x13_21_sym7.json
  role: data
  note: (7,13)@21 sym7 UNSAT 2,321,795n・symPrunedDeep=840（Lemma D 予測 6×140 と厳密一致）・colfull6 sym 2,354,704n から −1.40%
- path: research/experiments/2d-colfull7-7x13-sym7-spd840-1555z-thirdparty-xcheck-1740z-20261212/README.md
  role: proof
  note: spd840キットの第三者検証（長期レーン・XCHECK_SPD840 OK・X3独立完走19/19フィールド一致・SPD 160/400/840三点再現・盤面カウンタクロスエンジン完全一致）
scope: >-
  曲線4点ゲーム（q=4）2D格子の列満杯完全探索エンジンの対称性刈り込み。
  Lemma C（再帰的flip正準化の健全性）と Lemma D（自己対称列は高々1つ）は
  全称・紙証明。節点削減率は有限実験（(5,9)/(5,11)）の観測。
  verdict（SAT/UNSAT）保存は全称。11×11 空盤には影響しない。
---

## 主結果

### 1. Lemma C（再帰的flip正準化・紙証明）

反転 φ: y → b−1−y のもとで DFS prefix が φ不変（全割当トリプルが
自己対称）なら、その部分木は φ で閉じるため、次列のトリプルを軌道代表
{U : U ≤lex φ(U)} に制限しても completeness が保たれる。証明は
K2185 補題Bの議論の再帰適用: 任意の valid 配置 C の最初の非自己対称列
x* までの prefix は φ不変で制限がかかり、C と φ(C) の x* トリプルは
異なるのでちょうど一方が正準を通過し、通過側は以後制限なしに完全探索
される（φ は valid 性を保存）。和衝突・トリガー刈りは無条件に健全。∎

### 2. Lemma D（自己対称列は高々1つ・紙証明）

自己対称トリプル {i, m, b−1−i}（m=(b−1)/2・b 奇数）のペア和は常に
b−1 を含む（対 {i, b−1−i}）。補題S機構により valid 配置の列間ペア和は
すべて異なるので、**自己対称な列は高々1つ**。ゆえに Lemma C の再帰は
列1でしか発火せず（列0・列1が両方自己対称なら和 b−1 が衝突し列1は
和チェックで棄却）、**深さ2で退化する**（対称性の複利は不可能）。∎

### 3. 機械検証（kit `2d-colfull7-recursive-flip-1250z-20261212`）

- 回帰: colfull7 noflip/sym は colfull5/colfull6 出版値と木完全一致
  （(3,6)@9 85/43・(5,10)@15 48,221/24,111・(5,11)@15 218,022/111,396・
  (7,12)@21 sym 482,487）。
- b偶数: sym7 は sym と完全一致（(3,6) 43n・(5,10) 24,111n・SPD=0）。
  Lemma D の固定点解析（b偶数は自己対称トリプル不存在）と一致。
- b奇数: 同一 verdict で節点減少——(5,9)@15 5,495→5,317（−3.24%・
  SPD=160=4×40）・(5,11)@15 111,396→109,014（−2.14%・SPD=400=5×80）。
  **SPD は Lemma D の厳密予測
  ((b−1)/2)×(C(b,3)−(b−1)/2)/2 と完全一致**し、列2以降の発火が
  ないことの機械的確認になっている。b=13 では SPD=840（=6×140）と予言した（1555z run で機械確認済み・下記 Amend）。
- SAT 保存: b奇数 SAT 面 (3,7)/(3,9)/(3,11)@9 は全モード SAT・
  証人 verify3d（両 ablib 述語）verified=true。
- 決定性: battery 2回実行で JSON 全フィールド（ms除外）完全一致
  （DETERMINISM_OK=19 BAD=0）。

### 4. 結論（次回候補④の閉鎖）

再帰的flip正準化は健全だが、Lemma D の退化により収益は
自己対称列0部分木（木の ~2%・K2185 の Σ_fixed）の列1非正準半分
（平均 ~6 node/枝）に限られ、観測値 −2〜−3%（b偶数 0%）。
**flip 軌道の再帰利用では colfull6 の第1列制限を超える収穫はない**。
奇数 b への追加対称性投資は低収益と確定し、候補④を閉鎖する。

## Amend（2026-12-12 1555z・(7,13)@21 sym7 完走・SPD=840 予言の機械確認）

kit `2d-colfull7-7x13-sym7-spd840-1555z-20261212`（単回実行・timeoutなし・1コアを
(7,10)@17 colprof5 ジョブと CPU 分割）:

- **UNSAT nodes=2,321,795**（ms=1,038,792）。
- **symPrunedDeep=840 = Lemma D の厳密予言 6×140 と厳密一致**。
  b=9:160・b=11:400・b=13:840 の3点すべてで予測式
  ((b−1)/2)×(C(b,3)−(b−1)/2)/2 が完全支持。symPruned=140 は
  colfull6 sym 出版 run と同一（第1列制限は sym7 でも不変）。
- 節点削減: colfull6 sym 2,354,704n → 2,321,795n = **−1.40%**
  （a=7 スケールで ≤2% 帯・低収益確定の補強）。
- verdict 保持: UNSAT（cap(7,13)≤20 の異エンジン世代による交叉確認。
  第1証拠は colfull6 sym 出版 run のまま）。
- 補助カウンタ: checks=48,068,451,371・sumPruned=594,328,878・
  quadsPat31=0。
- 較正再現: (3,6)@9 sym7 43n・(5,11)@15 sym7 109,014n・SPD=400
  （出版値と完全一致）。

## Amend 2（2026-12-12 1740z・長期レーン第三者検証・XCHECK_SPD840 OK）

xcheckキット `2d-colfull7-7x13-sym7-spd840-1555z-thirdparty-xcheck-1740z-20261212`
（fetch-back byte-exact）が上記1555z Amendの全主張を検証:

- **X1 pin 13/13**: エンジン3本はspd840キットMANIFESTと一致し
  **1250z recursive-flipキットとも同一pin（クロスキット3/3）**。
  K2163 colfull6 (7,13)@21 sym出版run・colfull6エンジン・1250z battery
  (5,9)@15 sym7 runも取得・pin検証済み。
- **X3 主計算再実行**: (7,13)@21 sym7を独立に完走（603,260 ms・出版の
  1,038,792 msと別コンテナ負荷状態）し**全19フィールドが出版値と一致
  （X3-RERUN-OK）**——出版が単回実行開示だった決定性の第三者確認。
- **X4-LEMMA-OK**: SPD予測式の3点が第三者runで厳密再現——
  b=9: 4×(84−4)/2=**160**（(5,9)@15 sym7 probe 5,317n・1250z battery1
  出版runともms以外完全一致）・b=11: **400**（較正rerun）・
  b=13: **840**（X3 rerun）。削減率 −1.3976%（主張 −1.40%）・
  symPruned=140不変・quadsPat31=0。
- **クロスエンジン整合（新規観測）**: colfull6 sym（K2163出版run）と
  colfull7 sym7（X3 rerun）で**盤面レベルカウンタ（nCol・nCirc・
  quadsKept・drop4・drop22・quadsPat31・maskWords）が完全一致**。
  差異は探索順依存カウンタ（nodes/checks/sumPruned/symPrunedDeep/ms）
  のみ。加えてcolfull6 (5,11)@15 sym再実行が出版較正と完全一致。
- **X5 sym回帰**: (3,6)@9 sym==sym7完全一致・(5,11)@15 sym=111,396n
  （colfull7・colfull6両方）。(3,6)@9 rerun（sym7・sym）は
  **1250z battery2出版runとsha256完全一致（ms含む）**——異コンテナ
  での全バイト決定性。

## エピステミック状態

- Lemma C・Lemma D・verdict 保存: 全称・紙証明。
- 削減率（−2.14%/−3.24%）: 有限実験の観測（全称主張しない）。
  「高々列1まで発火」は Lemma D から全称。
- SPD=840（b=13）は 1555z run で機械確認済み（b=9:160・b=11:400・b=13:840 の
  3点で予測式完全支持）。a=7 削減率 −1.40% は有限実験の観測。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
  パソコン到達不可（scheduled task 実行）。

## 未解決（次回候補）

1. 対称性以外の軸: K2170 ミラー積共線補題の枝刈り実装は 1555z に
   colfull8 として実現（K2211・tree-preserving・トリガー走査 3.72x 減・
   同一コンテナ速度 1.45〜2.39x）。残る軸は [1,1,1,1] 円（K2170 不適用）
   と slope map の定数倍最適化。

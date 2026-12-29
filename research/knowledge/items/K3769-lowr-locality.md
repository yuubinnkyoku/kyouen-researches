---
id: K3769
title: 低 R 域の局所性構造: H(R,X,z)=H(R,trunc_R(X),z) (定理 L)・H(R,X,z) は z≥R で定数 (定理 Z)・R=1,2 の完全分類が帰納的手証明+機械検証で確定。経験則 CS (H は trunc 後 count ベクトルと min(z,R) のみで決まる) は R≤5 で有限検証のみ・全称証明が次課題
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - grundy
  - stabilization
  - local-structure
aliases:
  - low-r locality
  - truncation theorem
  - z-stabilization theorem
  - count-vector sufficiency
relations:
  - type: depends_on
    target: K0002
    note: H(R,X,z) の再帰定義 (engine セマンティクス) 上の構造定理
  - type: related
    target: K3758
    note: K3758 は w 方向の大域安定化・本項は R が小さい側の有限性構造 (対照的な方向)
  - type: related
    target: K3759
    note: K3759 は行方向の最終安定化・本項の定理 Z は z 方向の安定化
artifacts:
  - research/experiments/lowr-locality-0930z-20261229/verify_lowr.py
  - research/experiments/lowr-locality-0930z-20261229/probe_stab.py
  - research/experiments/lowr-locality-0930z-20261229/output/verify_lowr.txt
  - research/experiments/lowr-locality-0930z-20261229/output/probe_stab.txt
experiment: research/experiments/lowr-locality-0930z-20261229/
---

# K3769: 低 R 域の局所性定理

**スコープ**: pinned engine model 447f639d セマンティクス内の
H(R,X,z) (予算 R・組成 X・z 座標) の構造定理。R の量化範囲は
定理ごとに明示する。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 L (局所性・全 R≥0)

**H(R, X, z) = H(R, trunc_R(X), z)**・ただし trunc_R(X) は各パイル x を
min(x,R) で置き換えた組成 (パイル数は保存)。

**証明 (R についての帰納)**: R=0 は H(0,·,·)=0。R−1 で成立と仮定。
trunc_R(X)=trunc_R(X') なら、min(x,R)=v<R のパイルは両者で同じ値 v を
持ち、v=R のパイルは x,x'≥R。X の各パイル削減 (x≥2 は x−1・x=1 は
除去で z+1) に対し X' の対応パイル (同じ v) の削減の子は
trunc_{R−1} で等しい: v<R なら min(v−1,R−1)=v−1 (v≥2)・v=1 は両側で
除去・v=R なら min(x−1,R−1)=R−1=min(x'−1,R−1)。よって子の値は
帰納法で等しく、選択肢集合が等しいので mex も等しい。∎

機械検証: L1 (R≤8・全組成 s≤12・z≤8) 8,361 チェック FAIL=0・
L2 (400 ランダム組成 s≤40・R≤8・z≤6) 15,932 チェック FAIL=0。
L4 TAMPER: R−1 での打ち込みは R=2..8 の全てで identity を破壊
(DETECTED) — 打ち切りレベル R はシャープ。

## 定理 Z (z 安定化・全 R≥0)

**H(R, X, z) は z≥R で定数** (すなわち H(R,X,z)=H(R,X,R))。

**証明 (R についての帰納)**: R=0 は自明。z≥R では、パイル削減の子は
H(R−1,·,z) で z≥R>R−1、z 手は 1^H(R−1,X,z−1) で z−1≥R−1。
どちらも帰納法により z について定数。よって mex も定数。∎

機械検証 (Probe B): R=1..6 の各 150 ランダム組成で最大 z 安定化点は
ちょうど R。**シャープ性の witness**: R=3 で X=(11,2,1,1,1)・
H(3,X,2)=1≠H(3,X,3)=2・R=4 で H(4,X,3)=1≠H(4,X,4)=0。

## 分類表 (R=1・R=2・手証明+機械検証)

- **R=1**: X 非空のとき H(1,X,z) = [1@z=0, 2@z≥1] (X 非依存)。
  (X=∅: 全 z で 0。)
- **R=2**: H(2,X,z) = X=(1,) のとき全 z で 1。それ以外は
  [0@z=0, 1@z=1, 0@z≥2] — **X への依存は [X==(1,)] のみ**。
  (手証明: z=0 では選択肢 {1}∪{2 or 0} の mex・z=1 では {0,2}・
  z≥2 では {2,3}∪{0 if X=(1,)}。機械検証 s≤12・z≤6 FAIL=0。)

## 経験則 CS (未証明・次課題)

**CS(R): H(R,X,z) は (min(cs_1,R),…,min(cs_R,R), min(z,R)) のみで
決まる**・ただし cs_i=#{パイル: min(x,R)=i} (cs_R=#{x≥R}・trunc 後の
値で数える)。

L+Z と合わせると CS は「R 局所域が (R+1)^R×(R+1) の有限テーブルに
なる」ことを意味する。機械検証: CS(3) 252 エントリ表 + 1,000 ランダム
チェック FAIL=0・CS(4) 3,120+1,250 FAIL=0・CS(5) 46,650+1,500 FAIL=0。
L3: R=3,4 の表内で count を R で打ち切って矛盾ゼロ。R=4 で打ち切り 3 は
不十分 (c1=3 vs c1≥4 で 5 箇所衝突) — レベル R のシャープ性の傍証。
**CS の全称証明は未解決**。

## 注意 (probe の初期バグ・教訓)

probe_stab.py v1 は cs を「実際の値 i の個数」として計算していた
(trunc 後の値ではない) — この仮説は X=(15,7,5,5,2) 等で偽と判定
(FAIL=181/250)。定理 L と矛盾しない (L は trunc 後のカウントを要求)。
v2/v3 で修正し CS は全検証 PASS。**カウント不変量は trunc の後で数える**。

## 意義

- R が小さい領域で H が「R で打ち切った組成」と「z=min(z,R)」の
  有限関数になることが確定し、低 R の全走査が有限テーブルに圧縮される。
- K3758/K3759 の大域安定化 (w 方向) と対になる R 方向・z 方向の
  有限性構造として、H の 3 変数すべてに安定化・局所性の対応物が
  揃った。
- CS が証明されれば R ごとの完全分類が有限計算になる (R=3,4,5 の
  テーブルは既に構築済み)。

## エピステミック定型

pinned engine model 447f639d セマンティクス内。定理 L・Z・R=1/R=2 分類は
engine 再帰からの帰納的手証明 + 有限機械検証 (検証は独立確認)。
CS は有限検証のみの経験則 (R≤5・ランダム組成・表内整合)。
全称定理として過大主張しない。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・adoption-pending scratch・WIN/LOSS 判定は
chain-owner 専権・check.py/build.py 未実行 (PC 到達不可・scheduled task)。

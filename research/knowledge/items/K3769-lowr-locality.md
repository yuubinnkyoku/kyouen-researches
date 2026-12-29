---
id: K3769
title: 低 R 域の局所性構造: H(R,X,z)=H(R,trunc_R(X),z) (定理 L)・H(R,X,z) は z≥R で定数 (定理 Z)・R=1,2 の完全分類が帰納的手証明+機械検証で確定。CS は定理に昇格 (帰納法で全称証明: H は (min(cs_i,R), min(z,R)) のみで決まる・R 局所域は (R+1)^R×(R+1) の有限テーブル)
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
    note: K3759 は行方向の最終安定化・本項の定理 Z は z 方向の安定化 (CS からも第二証明)
artifacts:
  - research/experiments/lowr-locality-0930z-20261229/verify_lowr.py
  - research/experiments/lowr-locality-0930z-20261229/probe_stab.py
  - research/experiments/lowr-locality-0930z-20261229/output/verify_lowr.txt
  - research/experiments/lowr-locality-0930z-20261229/output/probe_stab.txt
  - research/experiments/cs-proof-1030z-20261229/cs_proof_check.py
  - research/experiments/cs-proof-1030z-20261229/output/cs_proof_check.txt
experiment: research/experiments/cs-proof-1030z-20261229/
---

# K3769: 低 R 域の局所性定理

**スコープ**: pinned engine model 447f639d セマンティクス内の
H(R,X,z) (予算 R・組成 X・z 座標) の構造定理。R の量化範囲は
定理ごとに明示する (L・Z・CS は全 R≥0)。11×11 空盤は管轄外
(UNKNOWN 不変)。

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
L4 TAMPER: R−1 での打ち切りは R=2..8 の全てで identity を破壊
(DETECTED) — 打ち切りレベル R はシャープ。

## 定理 Z (z 安定化・全 R≥0)

**H(R, X, z) は z≥R で定数** (すなわち H(R,X,z)=H(R,X,R))。

**証明 (R についての帰納)**: R=0 は自明。z≥R では、パイル削減の子は
H(R−1,·,z) で z≥R>R−1、z 手は 1⊕H(R−1,X,z−1) で z−1≥R−1。
どちらも帰納法により z について定数。よって mex も定数。∎
(CS からも第二証明: z≥R では min(z,R)=R。)

機械検証 (Probe B): R=1..6 の各 150 ランダム組成で最大 z 安定化点は
ちょうど R。**シャープ性の witness**: R=3 で X=(11,2,1,1,1)・
H(3,X,2)=1≠H(3,X,3)=2・R=4 で H(4,X,3)=1≠H(4,X,4)=0。

## 定理 CS (count 依存の有限性・全 R≥0・経験則から昇格)

**H(R,X,z) は (min(cs_1,R), …, min(cs_R,R), min(z,R)) のみで決まる**・
ただし cs_i=#{パイル: min(x,R)=i} (cs_R=#{x≥R}・**trunc 後の値で数える**)。

**証明 (R についての帰納・手証明)**: 基底 R=0 は H(0,·,·)=0。
帰納段: CS(R−1) を仮定。定理 L で X を trunc_R(X) に置き換えてよい
(cs_i 不変・パイルはすべて ≤R)。engine の選択肢は (i) 各 distinct 値 v
について 1 個の子 (v≥2: v→v−1, z 不変 / v=1: 除去, z+1・X=(1,) は空子)、
(ii) z≥1 の z 手 1⊕H(R−1,X,z−1)。trunc_R(cs) が等しい 2 組成で:

- (a) distinct 値集合は一致 (cs_v≥1 ⟺ min(cs_v,R)≥1)。
- (b) 各 move type の子の level-(R−1) 打ち切り計数ベクトル
  (t_u=min(cs_u(child),R−1) [u≤R−2]・
  t_{R−1}=min(cs_{R−1}(child)+cs_R(child),R−1)・値 R のパイルは
  level R−1 では bucket R−1) は親の打ち切りベクトルから決まる。
  核は吸収: 親で打ち切りが効く bucket (cs_i≥R) は子で 1 減っても
  ≥R−1 なので R−1 に飽和し区別が消える。
- (c) min(z_child,R−1) は min(z,R) から決まる (z 不変/z+1/z−1)。
- (d) 空子 (X=(1,)) は R≥2 では打ち切りベクトルから決まる。R=1 は
  子がすべて H(0,·,·)=0 で (1,) と (1,1) の差が吸収される。

IH により対応する子の値が等しく、選択肢集合が一致し、mex も等しい。∎

**機械検証 (cs_proof_check.py・全 PASS・証明の算術の独立確認)**:
D1 Lemma D (a)(b)(d) を R=2..6・計数 0..R+2 の全対 (打ち切り境界込み)
で網羅 (R=6 で 5,961,033 pair-checks・FAIL=0)・D4 z 決定 (c) 全対・
D2 CS 直接を R=1,2,3 でパイル≤R・計数≤R+1・z≤R+1 の全組成について
網羅 (R=3: 256 keys・FAIL=0)・D3 R=4,5,6 ランダム 500 対×3 z
(打ち切り超過の計数・piles>R 混入・FAIL=0)。

**系**: (1) **R 局所域は (R+1)^R×(R+1) の有限テーブル**
(R=3 で 4³×4=256・D2 で全 key が実現する事実と一致)。
(2) 定理 Z の第二証明。(3) 各 R の H の全域が有限テーブルに圧縮され、
R ごとの完全分類が有限計算になる (R=3,4,5 の表は probe_stab.py で構築済み)。

## 分類表 (R=1・R=2・手証明+機械検証)

- **R=1**: X 非空のとき H(1,X,z) = [1@z=0, 2@z≥1] (X 非依存)。
  (X=∅: 全 z で 0。)
- **R=2**: H(2,X,z) = X=(1,) のとき全 z で 1。それ以外は
  [0@z=0, 1@z=1, 0@z≥2] — **X への依存は [X==(1,)] のみ**。
  (手証明: z=0 では選択肢 {1}∪{2 or 0} の mex・z=1 では {0,2}・
  z≥2 では {2,3}∪{0 if X=(1,)}。機械検証 s≤12・z≤6 FAIL=0。)

## 注意 (probe の初期バグ・教訓)

probe_stab.py v1 は cs を「実際の値 i の個数」として計算していた
(trunc 後の値ではない) — この仮説は X=(15,7,5,5,2) 等で偽と判定
(FAIL=181/250)。定理 L と矛盾しない (L は trunc 後のカウントを要求)。
v2/v3 で修正し CS は全検証 PASS。**カウント不変量は trunc の後で数える**。

## 意義

- R が小さい領域で H が「R で打ち切った組成」と「z=min(z,R)」の
  有限関数になることが確定し、低 R の全走査が有限テーブルに圧縮される
  (CS は定理・テーブルサイズ (R+1)^R×(R+1))。
- K3758/K3759 の大域安定化 (w 方向) と対になる R 方向・z 方向の
  有限性構造として、H の 3 変数すべてに安定化・局所性の対応物が
  揃った。
- 証明は K3757 の安定化証明と同じ形の「R に一様な帰納」で、
  R の有限飽和を必要としない (D1/D2 は算術の独立確認)。

## エピステミック定型

pinned engine model 447f639d セマンティクス内。定理 L・Z・CS・R=1/R=2 分類は
engine 再帰 (distinct 値ループ・1⊕XOR z 手・z+1 除去) からの帰納的手証明 +
有限機械検証 (検証は独立確認)。CS は 2026-12-29 1030z に経験則から定理へ
昇格 (帰納法で全称証明・D1-D4 で算術を機械確認)。
全称定理として過大主張しない (量化は全 R≥0・全組成・全 z≥0)。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
(PC 到達不可・scheduled task)。

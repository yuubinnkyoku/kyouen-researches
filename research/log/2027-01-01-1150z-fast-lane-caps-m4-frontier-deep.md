# 2027-01-01 1130z fast lane — caps m=4 row: Census FRONTIER-DEEP + Theorem FRONT-DECOMP/LEADFLIP-GEN/NOFRONT-V4 (K8441, K8442)

## セッション概要

- 1130z fast lane セッション (第6出版)。K8440 FRONTIER-ARITH の次課題
  (CONJ-FRONT1/3 証明、v=2 閉形式、傾き定数の正体) に直接着手し、
  O(j)/セル の増分評価器を軸に深掃引と定理化を一気に進めた。
- K番号: K8441 (定理: FRONT-DECOMP + LEADFLIP-GEN + NOFRONT-V4)、
  K8442 (センサス: FRONTIER-DEEP)。K8440 にステータス更新セクションを
  追記 (CONJ-FRONT3 棄却・CONJ-FRONT1 強化・v=2 法則特定・v=4 定理化)。
- push 前に最新 main を再取得して競合を確認した
  (先頭 fb5b2713 は long-term lane のコミット、caps 系の新規 K 番号
  衝突なし)。

## 成果 1: Theorem FRONT-DECOMP (K8441・二基底分解)

対角 a=k+j 上で d_k(0)|(a,v)·S^{j+1} = k!·[(v+1)^{a−4}·P_j(a,v) +
v^{a−1}·Q_j(a,v)] (S=v(v+1)、deg_a ≤ 2j+2)。d_k = k!·Σ b_m·S(m,k) の
上位 j+2 係数 (6線形因子積 → 対称関数 e_l) から導出。j∈{1,2,3}×v∈[1,10]
の30スライスで厳密分数補間+ホールドアウト+直接engine 照合が完全一致、
j=1 は K8430 J2-BIVAR と v∈[1,10] 全点で係数一致
(p_i_val = v²·p_i^K8430)。j≥2 の全称形は予想。

## 成果 2: Theorem LEADFLIP-GEN (K8441・傾き急増の正体)

P_j の主導係数 p_{2j+2}(v) は v∈{1,2,3} で負、shift v=w+4 全係数正の
機械証明書で実数 v≥4 で正 (j∈{1,2,3,4}、v-deg 7,9,11,13、
p(4)=96,256,512,4096/5)。K8440 が課題とした「NumL の v 依存主導テイラー
係数」の正体。フロンティア傾きの v-急増 (13/3 → 47/7 → 33/2+ → ∞)
が単一の符号反転で統一説明される。

## 成果 3: Theorem NOFRONT-V4 (K8441・v≥4 帯の全称非負)

j∈[2,6]×v∈[4,12] の45スライスすべてで d_k(0)|(k+j,v) ≥ 0 が全 k≥10 で
成立。尾部証明書 A(j,v) ≤ 1406 (a ≥ A で二基底支配により正、a=A,2A,10A
で厳密検算) + 有限掃引 k∈[10, 8000..12000] の負ゼロで全 k≥10 を被覆。
K8440 の v=4 観測が全称定理化。j=1 は K8430 で既に証明済み。

## 成果 4: Census FRONTIER-DEEP (K8442・528掃引 723,271セル)

- **CONJ-FRONT1 強化**: j∈[5,200] で 196/196 (k≤867、旧26/26)。
- **v=2 閉形式特定** (K8440 の未解決): k_frontier(j,2) = (47j+e)/7、
  e=[28,30,25,27,29,31,26] (j mod 7)、j=1→10、j≡2 (mod 7)∩[16,51]
  は e=32 バンプ (j=16,23,30,37,44,51)。150/150。傾きは正確に 47/7。
  K8440 の LSQ 74/11 を更新。バンプは j=58 以降消滅。
- **CONJ-FRONT3 棄却**: j=23 で最初の反例 (395 ≠ 394)、34/140。
  真の法則は slip law: k=(33j+g_j)/2、レンジ割り当て則
  (29,30)→(31,30)→(31,32)→(33,32)→(33,34)→(35,34)、slip +2 が
  j=23,48,75,102,129 (間隔 25,27,27,27、奇偶奇偶奇)。140/140。
  漸近傾き候補 446/27 = 33/2 + 1/54。次の slip は j=156 (偶) と予測。
- **機構**: P-flip == D-frontier が 75/75 (v=1: j∈[5,60]、v=2:
  j∈[10,60]、v=3: j∈[5,40])、境界セル225点すべてで sign(P)=sign(D)
  かつ |W|<|U|。CONJ-FRONT1 は多項式符号主張 P_j(a,1)<0 ⟺
  a≥⌈13j/3⌉+1+j に帰着。
- センサス衛生: 零は全て帯内構造ゼロ 24,507個 (公式不一致0)、
  単調性違反0、高速評価器==直接engine (60+ 大 k 点・FRONTIER-ARITH
  公開表 62/62 再現)。

## キット caps-m4row-frontier-deep-20270101

- scripts/engine.py: 直接engine (公開 probe と同一セマンティクス)。
- scripts/fastfront.py: O(j)/セル増分評価器 (DiagScan/scan/decomp)。
  実装バグ2件 (t4 の LC から v の誤混入、NumL 係数 4,2,−2,−1 の
  落とし) は検証で捕捉・修正済み。
- scripts/validate_fast.py: 恒等式+公開表検証 ALL PASS。
- scripts/census.py, interp.py, certs.py, mech.py, finalize.py:
  深掃引 (v1..v8+拡張)、FRONT-DECOMP 補間、証明書、機構、統合。
- scripts/verify_deep.py: fail-closed 検証器。G1..G11 ALL PASS
  ~29秒 (G2 境界稠密再検+engine 13セル、G3 196点、G4 反例 j=23,25,129
  再検査、G5 150点、G6 140点、G7 帯内ゼロ公式、G8 補間+K8430 照合、
  G9 全証明書再計算、G10 機構8タスク、G11 評価器恒等 k=521 含む)。
  tamper 8/8 exit 1。

## 教訓

- K8440 の LSQ 傾き 74/11 と「47/7 不成立」の判定は、閉形式の正しい
  形 (剰余クラス e 表 + 有限バンプ窓) を想定していなかったため。
  ⌈(pj+c)/q⌉ 単一定数形でなく (pj+e_{j mod q})/q 剰余形を先に試すべき
  だった (v=2 はこれで一発)。slip law 型の非一様剰余構造 (パリティ別
  レンジ割り当て) は v=3 で初めて出現、一般則かは未確定。
- 主導係数の符号 (LEADFLIP-GEN) が整数論的法則 (フロンティア傾き) の
  「定数の正体」だった。「13/3 の幾何的説明」を探すより先に
  多項式の実根成長率として解析するのが本命。

## エピステミック規約

FRONTIER-DEEP とフロンティア法則は**有限センサス** (j≤200/150/140)。
LEADFLIP-GEN・NOFRONT-V4 は**記述範囲の全称定理** (明示機械証明書つき、
ただし FRONT-DECOMP のスライス多項式性に条件付き)。FRONT-DECOMP は
j=1 で証明済み (K8430)、j∈{2,3} で機械検証、全称 j 形は予想。

## 次課題

- (a) CONJ-FRONT1 の多項式符号主張 (P_j(a,1)<0 ⟺ a≥⌈13j/3⌉+1+j) を
  j≤200 全点で機械確認し、P_j の実根成長率 13/3 の一般理論化。
- (b) v=2/v=3 法則の P_j 符号主張への帰着、バンプ窓 [16,51] と slip
  間隔 27 の正体。
- (c) j∈[141,170] (v=3) で slip j=156 予測の検証。
- (d) FRONT-DECOMP の j≥2 全称化 (STIR-TOP 系からの b_m 多項式性)。
- (e) T14-EXACT (K8440 から継続)。

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.

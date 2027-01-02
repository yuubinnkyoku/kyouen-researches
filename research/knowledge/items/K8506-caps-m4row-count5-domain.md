---
id: K8506
title: "行 k−3 の count-5 法則の厳密な成立域 (K8505 D5b の残差を閉じる): count が失敗範囲 [1,N3(k)) 全体で正確に 5 になるのは h3_k(B)=S_{k−3}(B)−r(N3(k)−1)·P_{k−3}(B)>0 (厳密・等号なら最上位 N=N3−1 が count 4) のとき、かつそのときに限る (行符号条件 ncP[k−3][0..3]>0 と増加鎖 t_0<t_1<t_2<t_3 のもと、両条件は B0inc(k)≤B≤1500 の全 base で機械検証済み)。h3_k は B の3次式でリード α_S−r(N3−1)α_P=α_P(t_{k−3,3}−r(N3−1))>0 が全称 (N3 最小性+K8505 D4 no-tie)。各 k=7..45 で定義域内の符号変化は単一の B3(k) (k=7,8 はなし・B3=k+1)、h3<0 が [k+1,B3) で厳密・h3(B3)>0・h3'>0 が [B3,∞) で厳密な2次解析 (判別式・頂点の有理数比較) により全称、よって count-5 は全 base B≥max(B3(k),B0inc(k)) で成立し B0inc(k)≤B<B3(k) で崩れる。B3 表 (k=7..45): 8,9,11,47,16,15,21,17,20,27,51,21,23,24,26,26,27,70,43,36,33,95,43,36,64,41,97,44,89,44,64,44,52,82,47,53,67,125,51 (最大 125 at k=44、単調性なし、K8503 B1 の 702 at k=23 と対照的に穏やか)。canonical census: h3_k(a0(k)−2)<0 はちょうど k=10,17,28 (B3>a0−2 の3件と正確に一致=K8505 D5b の3失敗の説明)、dips {10:{9:2},17:{27:3},28:{61:3}} はエンジン直接評価で再現し出版 K8505 レポートの g6/g9 フィールドと完全一致"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, count-law, exit-law, universal-theorem]
aliases: [count-5 domain, B3 threshold table, canonical count-5 census, h3 cubic single-crossing]
relations:
  - type: depends_on
    target: K8505
    note: "P/S 閉形式・N3(k)・D4 no-tie・B0inc 表・D5b census (3失敗 k=10,17,28) を前提。D5b が未解決として残した「count-5 の B 依存性」を h3_k(B)>0 として完遂。キットは出版 K8505 レポートの g6/g9 フィールドとクロスチェック"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) の単一条件形を使用"
  - type: related
    target: K8503
    note: "行 k−2 の count-4 ドメイン (B1 表・2次凸) の行 k−3 類似 (3次・単一交差)。機構は同じ (リード正性 = α_P(top 閾値−r(N_exit−1))>0) が B1 は不規則 (702 at k=23)・B3 は穏やか (125 at k=44)。行間で count ドメインの粗さが違う初の定量比較"
  - type: generalizes
    target: K8494
    note: "k=28 異常 (61,25):3 の base 依存性まで含む完全な説明: canonical base 90 は B3(28)=95 未満なので count-5 が最上位ステップで崩れる"
artifacts:
  - path: research/experiments/caps-m4row-count5-domain-20270102/scripts/count5_domain.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定+出版 K8505 レポート PASS 再検証・G1 リード正性と閉形式クロスチェック・G2 B3 構造 (3次フィット再現・単一交差・厳密符号・h3'>0 の厳密2次解析で全 B≥B3 まで全称)・G3 同値 count-5⟺h3>0 を各 k ~8 probed base でエンジン直接評価 (鎖域 probe は ncP>0+鎖+exit==N3 も要求、canonical/B3±1 は直接評価で鎖状態を記録)・G4 canonical census と3 dip の再現と出版レポート照合・G5 ncP>0 と鎖を [B0inc,1500] 全 57438 点で検証 (K8505 の [B0inc,199] から拡大)・G6 tamper 5/5、173692 チェック PASS・再実行バイト同一・約37秒)"
  - path: research/experiments/caps-m4row-count5-domain-20270102/output/count5_domain_report.json
    role: data
    note: "記録された実行 (status PASS・B3 表・canonical census・鎖破れ記録 (k=7 のみ・B=8 で exit=4>N3=3 の定義域端)・below-chain 記録)"
  - path: research/experiments/caps-m4row-count5-domain-20270102/README.md
    role: certificate
    note: "C9 の手証明 (nbad 分解・r 単調性で N3−1 が binding・等号で count 4・リード正性の全称議論)・B3 表・限界 (B0inc 未満は記録のみ・B3(k≥46) 未扱い・鎖は B≤1500 まで機械記録)・watch items (k=46 で B3(46)>a0(46)−2 なら canonical 行43 の count-5 失敗という反証可能予測・B3(k) の閉形式)"
---

## 命題

**C9 (count-5 成立域; k ごとに B について全称).** k≥7 を固定し、
行 k−3 の符号条件 (ncP[k−3][j]>0, j=0..3) と増加鎖
(t_0<t_1<t_2<t_3) が満たされる base B (両条件は
B0inc(k)≤B≤1500 の全 base で機械検証済み・57438点) で

- 行 k−3 が失敗範囲 [1, N3(k)) 全体で count 正確に 5
  ⟺ h3_k(B) = S_{k−3}(B) − r(N3(k)−1)·P_{k−3}(B) > 0 (厳密)。

**手証明.** ncP[j]>0 のもと nbad(N) = #{j: r(N)<t_j} + [r(N)≤t_0]
なので count 5 ⟺ r(N)<t_j ∀j。鎖により t_0 が最小なので
count 5 ⟺ r(N)<t_0。r は厳密単調増加なので binding は N=N3−1。
h3_k(B) = P_{k−3}(B)(t_0−r(N3−1)) (P>0 は grid 検証) で
同値が従う。等号 r(N3−1)=t_0 では最上位ステップの count は
4 (境界指标は 1 だが j=0 が s_0=0 で bad に数えられないため
#{j}<4)。失敗範囲では r(N)<t_3 (N3 最小性) により j=3 は常に
bad で count の枠を乱さない。

**リード正性 (k 全称).** h3_k の B^3 係数は
α_S − r(N3−1)·α_P = α_P(t_{k−3,3} − r(N3−1)) > 0
(α_P>0、r(N3−1)<t_{k−3,3} は N3 の最小性と K8505 D4 no-tie)。
K8503 の 2α_P(t_2−r(N2−1))>0 と同じ機構。

**単一交差構造 (機械・k=7..45).** 各 k で3次式 h3_k は定義域内
に単一の符号変化 B3(k) を持ち (k=7,8 はなし・B3=k+1)、
h3<0 が [k+1,B3) で厳密、h3(B3)>0、h3>0 が [B3,1500] で厳密、
かつ h3'(B)=3c3B²+2c2B+c1 が [B3,∞) で正 (上に凸の放物線・
実根なしまたは大きい根≤B3 を有理数演算で判定)。
よって **h3>0 は全 B≥B3(k)** で成り立ち、count-5 は
全 base B≥max(B3(k),B0inc(k)) で成立、B0inc(k)≤B<B3(k) で崩れる。

**B3 表 (k=7..45).** 8,9,11,47,16,15,21,17,20,27,51,21,23,24,
26,26,27,70,43,36,33,95,43,36,64,41,97,44,89,44,64,44,52,82,
47,53,67,125,51。最大 125 (k=44)。単調性なし。

**canonical census.** h3_k(a0(k)−2)<0 はちょうど k=10,17,28
(B3(k)>a0(k)−2 と正確に一致)。K8505 D5b の3失敗
(dips {9:2},{27:3},{61:3}) の完全説明。k=28 は出版 K8494 異常
(61,25):3 (canonical base 90 < B3(28)=95)。

## 検証

キット `caps-m4row-count5-domain-20270102` (173692 チェック、
PASS、再実行バイト同一、約37秒、tamper 5/5)。全評価は完全分数
演算。鎖域外 (k=7 の B=8..17) は記録のみ: 等号は経験的に成立も
定義域端 B=8 で exit=4>N3=3。

## 反証可能な watch items

- k=46 表の行 43: B3(46)>a0(46)−2 なら canonical で count-5 が
  崩れる (最初の検査対象)。
- B3(k) の閉形式・全称上界: 未解決 (3次の係数は K8505 Taylor
  表と r(N3−1) から陽に書けるので原理的に記号解析可能)。

## 限界

- C9 の同値は符号条件+鎖のもと (B0inc..1500 で機械検証)。
  B0inc 未満の base は記録のみ (k=7 の B=8 は exit≠N3)。
- B3(k) は k ごとの機械計算 (k=7..45)。単一交差は各 k で検証、
  k 全称の単一交差は未証明 (リード正性のみ全称)。
- 鎖の機械記録は B≤1500 まで (それ以降の count-5 全称主張は
  鎖が続く限りでの条件付き)。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。

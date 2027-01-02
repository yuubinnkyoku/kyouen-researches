---
id: K8505
title: "en_scan 最終から3番目の行 (family row k−3) の全称閉形式定理: 第3先頭係数法則 (Lemma C: x^{t−3} 係数 c_{t−3}(a)=t^{t−2}(t−1)(t−2)(8a^3−24a^2t+(21t^2+21t−20)a−129t^2+591t−876)/24、a の3次) と抽出恒等式 ROW-KMINUS3 (P_{k−3}・S_{k−3} とも a の3次、k≥4・a≥k+1)、完全 Taylor 表 (α/β/γ/δ の8閉形式、k=5..45 機械照合)、top 閾値 t_{k−3,3}=5(k−1)^{k−1}(k−3)/(k^{k−2}(5k^2+2k+2)) が base-free かつ全 k≥4 で μ_k 未満 (12k^2>2)、サポート則 {0,1,2,3} 全 base、支配構造 t_3>t_2⟺k≥6 (Wronskian W=k^{k−2}(k−1)^{k+1}(k−2)^2(k^3+2k^2−35k−46)/6、ncS[3]ncP[2]−ncS[2]ncP[3]=12W)・増加鎖 t_0<t_1<t_2<t_3 は B≥B0inc(k) から (k≥8: k+2、k=7: 18、k=6: 56)、k=5 は全 base で逆順、no-tie 補題 (k^{N+k−3}(5k^2+2k+2)=5(k−3)(k−1)^{N+k−1} は整数解なし、奇素数 p|k∉{3,5}・p=3・p=5・k=2^α の v_p 全ケース手証明)、exit 法則 N3(k)=min{N: k^{N+k−3}(5k^2+2k+2)≥5(k−3)(k−1)^{N+k−1}} が canonical base で k=7..45 全39件 exit=N3、count-5 の canonical 失敗はちょうど k=10,17,28 の3件でいずれも N=N3−1 の単一最終ステップ dip (2,3,3)、階段 t_{k−3,3}<t_{k−2,2}<μ_k (9k^2+11k−8>0) で N3≤N2≤NEXP が3最深行に全称、セグメント [N3,N2)={k−1:3,k−2:4}・[N2,NEXP)={k−1:3} (k=28..45 18/18)、K8494 解剖と 8/8 クロスチェック"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, universal-theorem, closed-form, exit-law, no-tie, count-law]
aliases: [row k-3 closed-form theorem, Lemma C third lead law, N3 exit law, row k-3 dominance, third lead coefficient law, canonical count-5 census]
relations:
  - type: depends_on
    target: K8501
    note: "Lemma B (x^{t−2} 係数) と行 k−2 の抽出・支配・no-tie の枠組みを前提。ROW-KMINUS3 の抽出は c_{k−3},c_{k−2},c_{k−1} (Q_k) と d_{k−4},d_{k−3},d_{k−2} (Q_{k−1}) を Lemma A/B/C で組み合わせる。D6 の第2段 t_{k−2,2}<μ_k は K8501 C1"
  - type: depends_on
    target: K8500
    note: "Lemma A (lead(Q_t)=3t^t(a−5)) が c_{k−1}・d_{k−2} スロットと canonical base a0(k) 定義を供給"
  - type: generalizes
    target: K8494
    note: "解剖の行 k−3 側の閉形式化。k=28 異常 (61,25):3 を r(61)∈(t_0,t_1] の最終ステップ dip として説明し、行 k−3 の exit を k=28..35 で 8/8 一致 (出版表レベルデータ vs 閉形式 exit 法則の独立第3経路)"
  - type: related
    target: K8503
    note: "count ドメイン対比: 行 k−2 の canonical count-4 失敗は k<28 の5件 (6,9,14,18,23) だが行 k−3 は k=10,17,28。count-5 ⟺ r(N3−1)≤t_0(B) なので成立域は3次式 h3_k(B)=S_{k−3}(B)−r(N3−1)P_{k−3}(B)≥0 が支配 (B1(k) の行 k−3 類似、次の課題)"
  - type: related
    target: K8490
    note: "caps m4 単一スカラー模型の行 k−3 に閉形式を与える"
  - type: related
    target: K8493
    note: "キット P0 は t35 エンジンの blob ピン (3f36104f...) を再使用、出版出力の PASS を再検証"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus3-theorem-20270102/scripts/rowkminus3_theorem.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・G1 Lemma C 258 grid 点・G2 抽出 168 点・G3 サポート/t3/Taylor 表・G4 Wronskian 恒等式と両方向符号・B0inc 表・k=5 逆順・G5 no-tie N3 近傍・G6 exit 法則+count-5+dip 位置+セグメント (k=28..45 canonical)・K8494 解剖 8/8・G7 階段 k=4..59・G9 canonical 小 k 拡張 (k=6..27、exit==N3 21/21・dips {10:(9):2, 17:(27):3}・k=6 境界)・G8 tamper 7/7、20146 チェック PASS・再実行バイト同一)"
  - path: research/experiments/caps-m4row-rowkminus3-theorem-20270102/output/rowkminus3_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc 表・N3 系列 k=28..45: 62,65,68,72,75,79,82,86,89,93,96,100,104,107,111,115,119,122・per-k canonical 表)"
  - path: research/experiments/caps-m4row-rowkminus3-theorem-20270102/README.md
    role: certificate
    note: "手証明 (Lemma C の位置・D1 12k^2>2・D3 Wronskian と k≥6 3次式符号・D4 p 進全ケース・D6 9k^2+11k−8>0) と機械範囲の明示的区別、限界と watch items"
---

## 定理連鎖

**Lemma C (第3先頭係数法則).** t≥3, a≥t+1 に対し T-FACTOR 商 Q_t(a,x) の
x^{t−3} 係数は c_{t−3}(a) = t^{t−2}(t−1)(t−2)(8a^3−24a^2t+(21t^2+21t−20)a
−129t^2+591t−876)/24 (a の3次)。sympy 補間 + 258 grid 点の独立検証
(K8501 Lemma B と同じ証拠構造; e_3 簿記導出はスケッチに留まる)。

**ROW-KMINUS3 (抽出).** k≥4, a≥k+1:

P_{k−3}(a) = (k−1)^2 c_{k−3}(a) + (k−1)(k−2)(a−k+1) c_{k−2}(a)
           + C(k−1,2)(a−k+1)^2 c_{k−1}(a)

S_{k−3}(a) = (k−1)^3 d_{k−4}(a) + (k−1)^2(1+(k−3)(a−k+1)) d_{k−3}(a)
           + (k−1)(a−k+1)((k−2)+C(k−2,2)(a−k+1)) d_{k−2}(a)

(c_j は Q_k、d_j は Q_{k−1} の係数; ともに a の3次)。純代入証明、168 点検証。

**D1.** t_{k−3,3} = 5(k−1)^{k−1}(k−3)/(k^{k−2}(5k^2+2k+2)) は base-free
(3次族の Newton 位置3 は 6α) で、全 k≥4 で μ_k 未満 (12k^2>2)。

**D3.** t_3>t_2 ⟺ k≥6 が base-free (W = k^{k−2}(k−1)^{k+1}(k−2)^2
(k^3+2k^2−35k−46)/6、3次式は (5,6) に単一根)。増加鎖 t_0<t_1<t_2<t_3 は
B≥B0inc(k) から全称 (B0inc: k≥8 で k+2、k=7 で 18、k=6 で 56)。k=5 は
全 base で逆順 (行 k−2 の k=5 特殊と逆向きに対応)。

**D4 (no-tie).** k^{N+k−3}(5k^2+2k+2)=5(k−3)(k−1)^{N+k−1} に整数解なし。
奇素数 p|k は ∉{3,5} で矛盾、p=3 と p=5 は v_p バランス矛盾、k=2^α は
v_2(LHS)≥2 vs v_2(RHS)=0。全ケース手証明、N3 近傍で機械検証。

**D5 (exit 法則).** 支配域 (k≥6, B≥B0inc(k)) で行 k−3 は N<N3(k) で
ちょうど失敗。canonical base a0(k)−2 では k=7..45 全39件 exit=N3。
**D5b (canonical count-5 census).** count-5 の失敗はちょうど k=10
(dip {9:2}, r(9)∈(t_1,t_2))・k=17 (dip {27:3}, r(27)∈(t_0,t_1))・k=28
(dip {61:3}, 出版 K8494 異常 (61,25):3 と一致) の3件のみで、全て
N=N3(k)−1 の単一最終ステップ dip。k=6 は canonical base 8<B0inc(6)=56
で鎖非増加のため exit=2>N3=1 (D5 の定義域境界)。

**D6 (階段).** t_{k−3,3}<t_{k−2,2}<μ_k が全 k≥4 (9k^2+11k−8>0 と
K8501 C1)。よって N3(k)≤N2(k)≤NEXP(k) は3最深行に全称。m=1,2,3 の
「行 k−m の最深閾値は m とともに減少」機構が確定。

**D7 (セグメント).** canonical base, k=28..45: [N3,N2) は {k−1:3, k−2:4}、
[N2,NEXP) は {k−1:3} (行 k−3 が N3 で脱落する分だけ K8501 の表が1行深く)。

## 検証

キット `caps-m4row-rowkminus3-theorem-20270102` (20146 チェック、PASS、
再実行バイト同一、tamper 7/7)。全評価は完全分数演算。

## 反証可能な watch items

- k≥46: canonical base で exit≠N3 または count-5 追加失敗が観測されたら
  D5/D5b の canonical 全称 (k=7..45 の機械事実) の限界。最初の検査対象は
  k=46 表の行 43。
- h3_k(B)=S_{k−3}(B)−r(N3−1)P_{k−3}(B)≥0 の解域 B3(k) (K8503 B1(k) の
  3次類似): k=10,17,28 で canonical base が解域外。B3 の符号構造・
  k に関する全称は未解決。
- Lemma D / x^{t−4} (行 k−4) が次の段。a の4次族で Newton 位置4 まで
  サポートが伸びるか。

## 限界

- Lemma C は計算機代数補間 + grid 検証 (e_3 簿記は未形式化)。
- D5 の exit 法則の全称部分は支配域限定 (k≥6, B≥B0inc(k))。
  canonical k=7..45 の 39/39 は機械事実。count-5 は k=10,17,28 以外の
  canonical での機械事実で、B についての全称には h3_k(B)≥0 が必要 (未解決)。
- k=5 は逆順のため D5 の枠外 (exit は t_0 が支配)。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。

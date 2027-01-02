---
id: K8501
title: "en_scan 最終から2番目の行 (family row k−2) の全称閉形式定理: P_{k−2}(a)=k^{k−1}(k−1)^2(−2a^2+5ak−29k+62)/2+3k^k(k−1)(a−5)(a−k+1)・S_{k−2}(a)=3(k−1)^k(a−5)(1+(k−2)(a−k+1))+(k−2)(k−1)^k(−2a^2+5a(k−1)−29(k−1)+62)/2 (k≥3, a≥k+1、ともに a の2次)、第2先頭係数法則 (Lemma B: x^{t−2} 係数 t^{t−1}(t−1)(−2a^2+5at−29t+62)/2)、top 閾値 t_{k−2,2}=2(k−2)(k−1)^{k−1}/((2k+1)k^{k−1}) が base-free かつ μ_k 未満、サポート則 {0,1,2}、支配構造 t_2>t_1⟺k≥4 (3次式 k^3+14k^2−79k+64 の符号)・t_1>t_0⟺g(k,B)<0 (B についての陽な2次式、B0(k) 表 k=4..45 最大 46)、no-tie 補題 ((2k+1)k^{N+k−2}=2(k−2)(k−1)^{N+k−1} は整数解なし、k=2^α の v_2 議論で全ケース決着)、exit 法則 N2(k)=min{N: k^{N+k−2}(2k+1)≥2(k−2)(k−1)^{N+k−1}} が支配域 (k≥4, B≥B0(k)) で全称・正準 base で k=28..45 全18件 exit=N2・count 正確に 4・純粋 {k−1:3} セグメント [N2(k),NEXP−1] (長さ系列 1,1,2,1,2,1,2,1,2,1,2,2,1,2,2,1,1,2) を機械確認"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, universal-theorem, closed-form, exit-law, no-tie]
aliases: [row k-2 closed-form theorem, Lemma B second lead law, N2 exit law, row k-2 dominance, second lead coefficient law]
relations:
  - type: depends_on
    target: K8423
    note: "T-FACTOR 割り算の全称完全性 (DIV-UNIV) を前提として商 Q_t の係数論を展開。キット内で grid 上に再検証"
  - type: depends_on
    target: K8406
    note: "NumL/W の出版定義が Lemma B の対象。独立全長構成と blob-SHA 固定出版エンジンで 176 grid 点 0 不一致"
  - type: depends_on
    target: K8500
    note: "第1先頭係数法則 (Lemma A: lead(Q_t)=3t^t(a−5)) が抽出恒等式の c_{k−1}・d_{k−2} に必要。行 k−1 定理の1段深い兄弟"
  - type: extends
    target: K8500
    note: "行 k−1 (線形族・tie 恒等式) を行 k−2 (2次族・3位置サポート) に拡張。e_1 簿記を e_2=(e_1^2−p_2)/2 簿記に深め、t2/t4/t6 の余分な t 因子 (次数 a−1 項の x^{a−2} ブランケット) という新たな陰穴を特定"
  - type: related
    target: K8490
    note: "単一スカラー閾値モデルの行 k−2 側: 失敗判定の実質が (2k+1)k^{N+k−2} vs 2(k−2)(k−1)^{N+k−1} 比較 (N2) と確定"
  - type: related
    target: K8491
    note: "表レベル初回パス則に向けて: 行 k−2 の exit N2(k) が base-free 陽公式になった (NEXP との差が純粋セグメント長)"
  - type: related
    target: K8493
    note: "t35 exact の行 33 (=35−2) が本定理の k=35 実例。キットの P0 は t35 エンジンを blob 固定して再利用"
  - type: related
    target: K8494
    note: "解剖観測の「最後から2番目の行」側: canonical base で k=28..45 全18件 exit=N2(k)・count 4 を機械確認"
  - type: related
    target: K8496
    note: "tie 恒等式 (行 k−1) と対照的に、行 k−2 は tie が存在しない (C4 no-tie) ため閾値位置が明確に分離する"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus2-theorem-20270102/scripts/rowkminus2_theorem.py
    role: verifier
    note: "自己完結 fail-closed 検証器 (P0 出所: t35 script blob SHA 固定 + 出版エンジン回帰・G1 Lemma B 176 grid 点・G2 閉形式 172 点 k=3..45・G3 t_{k−2,2} と μ_k 比較 210 点・G4 サポート {0,1,2} 210 点・G5 支配符号 252 点+B0(k) 表・G6 no-tie 境界機械検査 k=3..45 (k=3,4 は N2=1 境界ケースとして r(1)>t_2 を記録)・G7 exit 法則 canonical base k=28..45 全18件 exit=N2・count 4・純粋セグメント・G8 tamper 7/7、195967 チェック PASS・再実行バイト同一)"
  - path: research/experiments/caps-m4row-rowkminus2-theorem-20270102/output/rowkminus2_report.json
    role: data
    note: "記録された実行 (status PASS・195967 チェック・k=28..45 の per-k exit 表と純粋セグメント長系列)"
  - path: research/experiments/caps-m4row-rowkminus2-theorem-20270102/README.md
    role: certificate
    note: "手証明全文 (Lemma B の e_2 簿記 (sympy 支援+grid 検証であることを明記)・s^{k−2} 抽出恒等式 P=(k−1)[c_{k−2}+(a−k+1)c_{k−1}]・S=(k−1)d_{k−2}[1+(k−2)(a−k+1)]+(k−1)^2d_{k−3}・C1 比率証明・C3 3次式の単調性と g(k,B)・C4 gcd+v_2 全ケース証明・C5 nbad=4 分解と残差 t_0≥r(N2−1) の限界)・評価経路の2つの潜在バグ (newton_eval の w<0 規約・newton_to_taylor 誤変換) の記録と監査結果への接続"
---

## 命題 (手証明つき全称主張; キットが grid 上で機械検証)

caps m4 閾値プログラム (K8490 単一スカラーモデル) の en_scan 表における
最終から2番目の行 (family row k−2) について、k≥3・a≥k+1 の全整数で
成立する (記述の通り追加条件付きのものはその条件を明記)。

**Lemma B (第2先頭係数法則).** t≥2・a≥t+1 のとき T-FACTOR 商 Q_t(a,x)
の x^{t−2} 係数は **t^{t−1}(t−1)(−2a^2+5at−29t+62)/2** (a の2次)。
導出は e_2=(e_1^2−p_2)/2 簿記 + Faulhaber 和 (次数 a−1 の項 t2/t4/t6 が
x^{a−2} ブランケットに持つ余分の t 因子を含む)。展開は computer algebra
(sympy) 支援であり手計算とは主張しない; 恒等式は記号処理で確定し、
キットが独立全長構成 vs blob 固定出版エンジンで 176 grid 点 0 不一致で
検証する (K8500 の Lemma A と同じ証拠構造)。

**定理 ROW-KMINUS2.** S 側慣行 (mult power = divisor = k−1) で

- P_{k−2}(a) = k^{k−1}(k−1)^2(−2a^2+5ak−29k+62)/2 + 3k^k(k−1)(a−5)(a−k+1)
- S_{k−2}(a) = 3(k−1)^k(a−5)(1+(k−2)(a−k+1)) + (k−2)(k−1)^k(−2a^2+5a(k−1)−29(k−1)+62)/2

ともに a の2次。証明は抽出恒等式
P_{k−2}=(k−1)[c_{k−2}+(a−k+1)c_{k−1}] (c_{k−1} は Lemma A・c_{k−2} は
Lemma B at t=k)、
S_{k−2}=(k−1)d_{k−2}[1+(k−2)(a−k+1)]+(k−1)^2d_{k−3} (d_{k−2} は
Lemma A at t=k−1・d_{k−3} は Lemma B at t=k−1) に代入するだけ。

**系 C1 (base-free top 閾値).** 2次族の j=2 Newton 位置の閾値は
**t_{k−2,2}=2(k−2)(k−1)^{k−1}/((2k+1)k^{k−1})** と base に依存せず、
μ_k=((k−1)/k)^k 未満 (比 2k(k−2)/((2k+1)(k−1))<1 ⟺ 3k>1)。
行 k−2 の最深位置は全 k≥3 で行 k−1 の tie 線より下。

**系 C2 (サポート則).** ncP[k−2]・ncS[k−2] のサポートは全 base で
正確に {0,1,2} (2次族ゆえ 3 Newton 位置)。

**系 C3 (支配).** t_{k−2,2}>t_{k−2,1} ⟺ **k≥4** (符号は
k^3+14k^2−79k+64 で k=3 のみ負・k≥3 で導関数正)。t_{k−2,1}>t_{k−2,0}
⟺ g(k,B)<0 (B の2次式、README に陽な式)。B0(k)=min{B: g<0} は
k=4..45 で機械計算 (最大 46)。

**系 C4 (no-tie).** r(N)=t_{k−2,2}、すなわち
(2k+1)k^{N+k−2}=2(k−2)(k−1)^{N+k−1} は **k≥3, N≥1 で整数解なし**。
k の奇素数 p は右辺を割れない (p|k と p|k−2 から p|2、p|2k+1 から p|1)
ので k=2^α。α≥2 のとき v_2(左辺)=α(N+k−2)≥6 に対し v_2(右辺)
=1+v_2(k−2)=2 で矛盾。k=3 は奇素数 3 で Case 1 が排除。

**系 C5 (exit 法則).** nbad(行 k−2)=[r≤t_0]+[r<t_1]+[r<t_2] で、
C3 支配 (k≥4, B≥B0(k)) のもとで nbad=0 ⟺ r>t_2。r(N) と N2 比較は
ともに単調 (比 (k/(k−1))^N) で tie は C4 で排除されるから、
**行 k−2 の exit は全 base で N=N2(k)=min{N≥1: k^{N+k−2}(2k+1)≥2(k−2)(k−1)^{N+k−1}}**
(base-free 陽公式)。失敗範囲での count 正確に 4 にはさらに
t_0≥r(N2(k)−1) が要る (base 依存・正準 base で k=28..45 全18件機械確認、
G5 grid でも確認)。純粋 {k−1:3} セグメントは [N2(k), NEXP(k)−1]。
per-k: k=28..45 → N2=63,66,69,73,76,80,83,87,90,94,97,101,105,108,112,
116,120,123 (全18件 exit=N2 一致)、長さ系列 1,1,2,1,2,1,2,1,2,1,2,2,1,
2,2,1,1,2。k=45 の N2=123 は k45 prelim (df7ac23e72) の純粋 {44:3} ペア
N=123,124 と一致 (prelim ログの「terminal 3-run length 2」は本定義では
NEXP−N2 に等しい; 兄弟 prelim の series 2,1,2,5,4,4,4 はどの定義でも
再現せず、用語の未整備が残る)。

## 検証

キット `caps-m4row-rowkminus2-theorem-20270102` (195967 チェック、
status PASS、再実行バイト同一、tamper 7/7)。P0: t35 エンジン blob SHA
固定。G1: Lemma B 176 点。G2: 閉形式 172 点 (k=3..45)。G3/G4: 210 点
(k=4..45 × 5 base)。G5: 支配 252 点 + B0(k) 表。G6: no-tie を N2 周辺で
機械検査 (k=3,4 は N2=1 境界: r(1)>t_2 で「下側証人なし」を明記)。
G7: canonical base (a0−2) で k=28..45 全18件 exit=N2・count 4・純粋
セグメント。G8: tamper 7/7。

## 限界

- Lemma B の展開は sympy 支援 (記号恒等式 + 176 grid 点の独立検証)。
  K8500 Lemma A のような純手計算簿記としては提示しない。
- count 正確に 4 の全称化には t_0≥r(N2−1) の base-free 符号解析が残る
  (次候補)。exit=N2 自体は支配域で全称。
- 支配の t_2>t_0 (B0 経由でなく直接) は grid 検証のみ。
- k=3 は t_2>t_1 が偽 (支配崩壊) で行 k−2 の構造が特殊。k=3,4 は N2=1。
- 表レベルの初回パス法則 (全行 NEXP パス) は引き続き未主張。行 k−3
  以深 (3次以降の族) への拡張が次の自然な課題: Lemma C (x^{t−3} 係数)
  が必要になり e_3 簿記に深くなる。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。

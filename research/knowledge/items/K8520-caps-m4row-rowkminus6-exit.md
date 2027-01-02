---
id: K8520
title: "en_scan 最終から6番目の行 (family row k−6) の t6 閉形式・exit 法則・canonical センサス: t_{k−6,6} = 4(k−6)(k−1)^{k−1}/(k^{k−5}·D6(k))、D6 = 4k⁵+k⁴+k³+k²+k+1 (族法則 j=6 成分・base-free、k=9..60 を3基底で機械検証・本キットで独立再検証)、増加鎖表 B0inc6(k) (t_0<…<t_6 が B≥B0inc6(k) から全称、k=14..60、k=14 はスパイク738 (B の増加とともに上段から段階的に治癒: B=20 で -----+、B=200 で ----++、B=500 で --++++、738 で完成)、k=21..24 は最小台地47、k=60 で108、k=9..13 は記録基底 k+2..200 の全域で t_6<t_5 の j=6 反転窓)、支配窓 j=6..9 (t_j>t_{j−1} は k≥14 (j=6), 17 (j=7), 19 (j=8), 21 (j=9)、j=8/9 は本キットで初測定、シフト則表 6,9,12,14,17,19,21・ステップ +3,+3,+2,+3,+2,+2)、no-tie D4''' 手証明 (gcd(k,k−1)=1 から k^{N+k−6}|4(k−6)、しかし k^{N+k−6}≥k²>4(k−6) (k²−4k+24>0) で矛盾)、exit 法則 (鎖域 k≥14・B≥B0inc6(k) で行 k−6 は N<N6*(k) でちょうど失敗、N6*(k)=min{N: k^{N+k−6}·D6(k)>4(k−6)(k−1)^{N+k−1}} は base-free)、canonical base で exit==N6* が k=12..60 全49件 (k=19..60 は定理実例、k=12..18 は模型的事実: k=12..16 は行最大 t_0 を r(N6*) が全帯ジャンプ、k=17,18 は行最大 t_6 だが canonical<B0inc6)、k=9,10,11 は exit=N6*+1、count-8 センサス (dip は k=37 (N6*−1=89, count 5), 40 (100, 2), 50 (138, 4), 59 (174, 1), 60 (178, 6) の5件で5つの異なる深さ、k=59,60 が連続という新現象、count 5⟺r∈(t_1,t_2), 4⟺(t_2,t_3), 2⟺(t_4,t_5), 1⟺(t_5,t_6), 6⟺(t_0,t_1) を機械検証)、セグメント [N6*,N5*)={k−1:3, k−2:4, k−3:5, k−4:6, k−5:7} (k=12..60、例外はちょうど出版 K8518 の行 k−5 dip 点 N=N5*−1 の k=31,35,44,51,59 (行 k−5 が count 4/3/4/3/4)、新規例外なし)、6行階段 N6*≤N5*≤N4*≤N3≤N2≤NEXP (k=9..60、新ステップ t_6<t_5 は Δ_6=27k⁵+12k⁴+12k³+12k²+20k−35>0 (k≥2) で全称)、出版 anatomy クロスチェック (k=58,59,60 の行 k−6 exit = N6* = 170, 175, 179 の 3/3)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, count-law, segments, canonical-census]
aliases: [row k-6 exit law, N6star exit law, t6 closed form, B0inc6 chain table, canonical count-8 census, row k-6 segments, D4 triple-prime no-tie, dominance shift law j=8 j=9]
relations:
  - type: depends_on
    target: K8519
    note: "t6 閉形式は族法則の j=6 成分、階段ステップ t_6<t_5 の正値性は成分5 (Δ_6)。本キットで3基底・k=9..60 の独立再検証"
  - type: depends_on
    target: K8518
    note: "stage-2 枠組みと行 k−5 の N5*・dip 点 {31,35,44,51,59}・5行階段の参照元。E7 セグメント例外は出版 dip 点そのもの (行 k−5 count 4/3/4/3/4、帯所属も再検証)"
  - type: depends_on
    target: K8508
    note: "行 k−4 の N4* (6行階段) と stage-2 キット形式の先例"
  - type: depends_on
    target: K8507
    note: "no-tie 手証明の形式 (D4')。支配窓 j=4 (k≥9) はシフト則表の一部"
  - type: depends_on
    target: K8505
    note: "支配窓 j=3 (k≥6) と N3 (6行階段)"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) 定義・行 k−1 (μ_k)・NEXP=a0−k"
  - type: related
    target: K8515
    note: "k=58..60 prelim の anatomy 表 (H9 クロスチェックの相手、独立経路)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus6-exit-20270102/scripts/rowkminus6_exit.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・X1 拡張 Newton ブリッジ96点両方向・G1 t6 法則 (k=9..60・3基底)・G2 B0inc6 表+上方向鎖 (k=14 は B=1000 まで、他は B=200) と k=9..13 反転・G3 支配窓 j=6,7,8,9・G4 no-tie 機械エコー (k=9..60×N=1..300)・G5 canonical exit 法則 49/49+count-8 センサス+5深度の帯所属・G6 セグメント+6行階段 (例外は出版5点のみ)・G7 family law j=9 (K8521 側)・H9 anatomy クロスチェック 3/3・G8 tamper 6/6、186978 チェック PASS・再実行バイト同一・約37秒)"
  - path: research/experiments/caps-m4row-rowkminus6-exit-20270102/output/rowkminus6_exit_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc6 表 (k=14 は738)・per-k canonical 表・dips {37:{89:5}, 40:{100:2}, 50:{138:4}, 59:{174:1}, 60:{178:6}}・セグメント例外 k={31,35,44,51,59})"
  - path: research/experiments/caps-m4row-rowkminus6-exit-20270102/README.md
    role: certificate
    note: "手証明 (D4''' no-tie の全文・E2 exit 法則の組み立て・Δ_6 と Δ_9 の正値性) と機械範囲の明示的区別。未主張: B0inc6 閉形式・支配窓の base-free 手証明・count-8 ドメイン閾値 B6(k)・j≥10 の族法則"
---

## 定理連鎖 (stage-2, row k−6)

**E1 (t6 閉形式).** t_{k−6,6} = 4(k−6)(k−1)^{k−1}/(k^{k−5}·D6(k))、
D6(k) = 4k⁵+k⁴+k³+k²+k+1。base-free、サポート {0..6}、
P/S 両側で a について次数6、ncP[0..6]>0。k=9..60 を各3基底で
エンジンと直接比較して機械検証 (族法則 K8519 の j=6 成分の
独立再検証)。

**E2 (増加鎖・B0inc6 表).** 各 k=14..60 に最小基底 B0inc6(k)
が存在し、B≥B0inc6(k) で t_0<…<t_6 が全称 (k=14 は B=1000
まで、他は B=200 まで機械検証)。表: 738 (k=14、スパイク。
B の増加とともに上段から段階的に治癒: B=20 でステップ
列 -----+、B=200 で ----++、B=500 で --++++、738 で完成)、
154 (k=15)、93, 70, 59, 53, 49、47 (k=21..24 最小台地)、
48, …, 108 (k=60)。k=9..13 は記録基底 k+2..200 の全域で
t_6<t_5 (j=6 反転窓、支配窓 j=6: k≥14 と整合)。B0inc6(k) の
閉形式は表以外未主張。

**E3 (支配窓・シフト則拡張).** 行 k−j のトップ支配 t_j>t_{j−1}
は k=9..60 のキット枠で j=6: k≥14、j=7: k≥17、j=8: k≥19、
j=9: k≥21 (反転集合 {9..13}, {9..16}, {9..18}, {10..20}、
各 k で2基底間で符号一致 = base-free 証拠)。j=8/9 の窓は
本キットで初測定。K8505 (j=3: k≥6)・K8507 (j=4: k≥9)・
K8518 (j=5: k≥12) と合わせシフト則表は
6, 9, 12, 14, 17, 19, 21 (ステップ +3, +3, +2, +3, +2, +2)。
Wronskian 型の手証明は未解決。

**E4 (no-tie・D4''' 手証明).** k^{N+k−6}·D6(k) = 4(k−6)(k−1)^{N+k−1}
に k≥9, N≥1 の整数解なし。手証明: gcd(k^{N+k−6}, (k−1)^{N+k−1})=1
なので k^{N+k−6}|4(k−6)、したがって k^{N+k−6}≤4(k−6)。しかし
N≥1, k≥9 で N+k−6≥4 なので k^{N+k−6}≥k²、k²−4(k−6) =
k²−4k+24 > 0 (判別式 16−96<0) で矛盾。機械エコー: k=9..60 ×
N=1..300 で解ゼロ。一般化は K8521 の一般 no-tie 補題。

**E5 (exit 法則・手証明).** 鎖域 (k≥14, B≥B0inc6(k)) で行 k−6
は N<N6*(k) でちょうど失敗。N6*(k)=min{N≥1: k^{N+k−6}·D6(k) >
4(k−6)(k−1)^{N+k−1}} は base-free。証明は K8518 E2 と同構
(サポート {0..6} + 鎖 + r の単調性 + D4''' で nbad(N)=0 ⟺
r(N)≥t_6、最初の交叉が N6*)。canonical base (a0(k)−2) では
exit==N6* が k=12..60 全49件: k=19..60 は定理実例
(canonical≥B0inc6)、k=12..18 は鎖域外の模型的事実
(k=12..16 は行最大 t_0 を r(N6*) が帯全体を飛び越え、
k=17,18 は行最大 t_6 だが canonical<B0inc6)。k=9,10,11 は
exit=N6*+1 (r は N6* で帯内の t_6 を越え、N6*+1 で行最大を
クリア)。

**E6 (count-8 センサス).** canonical base で失敗範囲の count は
k=12..60 でちょうど8、dip は k=37 (N6*−1=89, count 5)、
k=40 (100, 2)、k=50 (138, 4)、k=59 (174, 1)、k=60 (178, 6)
の5件のみ。行 k−5 (深さ4,3のみ) と違い5つすべて異なる深さで、
k=59,60 が連続するという新現象。帯所属は機械検証:
count 5 ⟺ r∈(t_1,t_2)、4 ⟺ (t_2,t_3)、2 ⟺ (t_4,t_5)、
1 ⟺ (t_5,t_6)、6 ⟺ (t_0,t_1) (count 1 はトップスロットのみ
bad、count 6 は t_1..t_6 の6スロット bad だが r>t_0 で
j=0 二重カウント不発火)。count-8⟺r(N6*−1)≤t_0(B) なので
成立域は h6_k(B)≥0 が支配 (6次の単一交差解析は未解決)。

**E7 (セグメント+6行階段).** canonical base, k=12..60:
[N6*,N5*) の失敗集合は {k−1:3, k−2:4, k−3:5, k−4:6, k−5:7} —
ただし出版 K8518 の行 k−5 dip 点 N=N5*−1 の k=31,35,44,51,59
では行 k−5 が count 4/3/4/3/4 で他行は不変 (dip は新セグメント
内に位置、帯所属も再検証)。新規例外なし。6行階段
N6*≤N5*≤N4*≤N3≤N2≤NEXP が全 k=9..60 で表レベル成立。
新ステップ t_{k−6,6}<t_{k−5,5} は Δ_6(k) = 4(k−5)D_6 −
7k(k−6)D_5 = 27k⁵+12k⁴+12k³+12k²+20k−35 で k≥2 の全称手証明
(K8519 成分5)。したがって両 exit が存在する限り N6*≤N5* は
全称。

**E8 (出版データクロスチェック).** 出版 k58/59/60 prelim の
anatomy 規約 (真の first-pass exit) で行 k−6 の exit は
3件とも N6* (170, 175, 179)。独立経路 (出版モデル表データ vs
閉形式)。k=59 では行 k−6 の dip {174:1} が anatomy exit 175
の1ステップ下に位置。

## 限界 (過大主張なし)

- B0inc6(k) の閉形式は表以外未主張 (k=14 の738・k=21..24 の47
  は表の読み)。
- 支配窓 (j=6..9) の base-free 手証明は未解決 (2基底符号一致のみ)。
- count-8 ドメイン閾値 B6(k) (6次 h6 の単一交差) は未解決。
- k≤11 の exit 法則は未主張 (k=9,10,11 の canonical exit は模型
  的事実)。k=12..18 も鎖域外の模型的事実。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。

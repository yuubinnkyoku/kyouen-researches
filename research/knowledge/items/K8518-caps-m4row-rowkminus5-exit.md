---
id: K8518
title: "en_scan 最終から5番目の行 (family row k−5) の t5 閉形式・exit 法則・canonical センサス: t_{k−5,5} = 7(k−5)(k−1)^{k−1}/(k^{k−4}·A5(k))、A5 = 7k⁴+2k³+2k²+2k+2 (base-free、k=9..60 を3基底で機械検証、52点 exact rational fit による機械導出で Lemma-E 手導出は未解決)、増加鎖表 B0inc5(k) (t_0<…<t_5 が B≥B0inc5(k) から全称、k=12..60、B=200 まで検証、k=18 で最小値20・k≥18 では表上 k+2、k=9..11 は記録基底 k+2..200 の全域で t_5<t_4 の反転)、exit 法則 (鎖域 k≥12・B≥B0inc5(k) で行 k−5 は N<N5*(k) でちょうど失敗、N5*(k)=min{N: k^{N+k−5}·A5(k)>7(k−5)(k−1)^{N+k−1}} は base-free、D4'' no-tie 手証明 (gcd(k,k−1)=1 から k^{N+k−5}|7(k−5)、しかし k^{N+k−5}≥k²>7(k−5) で矛盾) と単調比較で手証明)、canonical base (a0(k)−2) で exit==N5* が k=11..60 の全50件 (k=16..60 は定理実例、k=11..15 は模型的事実: k=11 は行最大 t_0 を r(N5*) が全帯ジャンプ、k=9,10 は exit=N5*+1 で帯内 t_5 クリア→1ステップ遅れの行最大クリア)、count-7 センサス (dip はちょうど k=31,35,44,51,59 の5件、いずれも N5*−1 の単一最終ステップ、count 4⟺r(N5*−1)∈(t_1,t_2)、count 3⟺r∈(t_2,t_3)、行 k−4 の失敗集合 {24,28} と不同)、セグメント [N5*,N4*)={k−1:3, k−2:4, k−3:5, k−4:6} (k=12..60、例外は行 k−4 dip 点 N=N4*−1 の k=24,28 (出版 K8508 dip) と k=52,58 (新規の同型 dip、いずれも r(N4*−1)∈(t_2,t_3) of row k−4)、5行階段 N5*≤N4*≤N3≤N2≤NEXP が全 k、新階段ステップ t_5<t_4 は Δ_5=20k⁴+10k³+10k²+17k−24>0 (k≥1) の手証明で全称)、出版 prelim k58/59/60 とのクロスチェック (rows_k_minus 規約で exit=N5*,N5*,N5*−1、k=59 の規約値175は F6 dip 点 {175:4} と一致、anatomy 規約では3件とも N5*)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, count-law, segments, canonical-census]
aliases: [row k-5 exit law, N5star exit law, t5 closed form, B0inc5 chain table, canonical count-7 census, row k-5 segments, D4 double-prime no-tie]
relations:
  - type: depends_on
    target: K8508
    note: "stage-2 枠組み (B0inc 表・exit 法則・canonical センサス・セグメント+階段検証の形式) と行 k−4 の N4*・dip 点 {24,28}・4行階段の参照元。F7 のセグメント例外 k=24,28 は出版 dip、k=52,58 が新規同型"
  - type: depends_on
    target: K8507
    note: "no-tie 手証明の構造 (D4') を行 k−5 向けに D4'' に拡張。支配窓 j=4 (k≥9) の参照元で、F3 シフト則表 (6,9,12,14,17) の一部"
  - type: depends_on
    target: K8505
    note: "行 k−3 の枠組み (B0inc 表・exit 法則・count センサスの先例) と支配窓 j=3 (k≥6)。5行階段の N3"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) 定義と行 k−1 (μ_k)。F7 セグメントの行 k−1 count 3 と NEXP=a0−k"
  - type: related
    target: K8501
    note: "行 k−2 (t2) の出版閉形式。F8 family law (K8519) の j=2 成分がこれに一致し、本キットの G7 でも t_fam(k,2)==t2_pub を検証"
  - type: related
    target: K8515
    note: "k=58..60 prelim 表。F9 クロスチェックの相手 (出版モデル表データ vs 閉形式の独立経路)"
  - type: related
    target: K8516
    note: "cross-order dichotomy センサス (k=9..60) と同じ k フレームでの行別センサス。dip 構造の対照"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus5-exit-20270102/scripts/rowkminus5_exit.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・X1 拡張 Newton ブリッジ96点両方向・G1 t5 法則 (k=9..60・3基底)・G2 B0inc5 表+上方向鎖 (k=12..60, B=200) と k=9..11 反転・G3 支配窓 j=5,6,7・G4 no-tie 機械エコー (k=9..60×N=1..300)・G5 canonical exit 法則 50/50+count-7 センサス+dip 帯所属・G6 セグメント+5行階段 (例外 {24,28,52,58})・G7 family law (K8519 側)・G8 tamper 6/6、190453 チェック PASS・再実行バイト同一・約37秒)"
  - path: research/experiments/caps-m4row-rowkminus5-exit-20270102/output/rowkminus5_exit_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc5 表・per-k canonical 表・dips {31:{69:4}, 35:{83:3}, 44:{116:4}, 51:{143:3}, 59:{175:4}}・セグメント例外 k={24,28,52,58})"
  - path: research/experiments/caps-m4row-rowkminus5-exit-20270102/README.md
    role: certificate
    note: "手証明 (D4'' no-tie の全文・E2 exit 法則の組み立て・Δ_5 と staircase-gap family の正値性) と機械範囲の明示的区別。未主張: Lemma-E 手導出・B0inc5 閉形式・支配窓の base-free 手証明・count-7 ドメイン閾値 B5(k)・j≥9 の族法則"
---

## 定理連鎖 (stage-2, row k−5)

**E1 (t5 閉形式).** t_{k−5,5} = 7(k−5)(k−1)^{k−1}/(k^{k−4}·A5(k))、
A5(k) = 7k⁴+2k³+2k²+2k+2。base-free、サポート {0..5}、P/S
両側で a について次数5、ncP[0..5]>0。k=9..60 を各3基底で
エンジンと直接比較して機械検証。導出は u5(k) = t5·k^{k−3}/
(k−1)^{k−1} = 7k(k−5)/A5(k) の52点 exact rational fit による
機械導出 (Lemma-E の手導出は未解決)。A5 は K8519 の族法則
D_5 に一致。

**E2 (増加鎖・B0inc5 表).** 各 k=12..60 に最小基底 B0inc5(k)
が存在し、B≥B0inc5(k) で t_0<…<t_5 が全称 (B=200 まで機械
検証)。表: 161 (k=12), 79, 56, 42, 29, 22, 20 (k=18 最小)、
k=19..60 では表上ちょうど k+2 (k=60 で62)。k=9..11 は記録基底
k+2..200 の全域で t_5<t_4 (K8507 D3' の1行深い類型の反転窓)。
B0inc5(k) の閉形式は表以外未主張。

**E3 (支配窓シフト則).** 行 k−j のトップ支配 t_j>t_{j−1} は
k=9..60 のキット枠で j=5: k≥12、j=6: k≥14、j=7: k≥17
(反転集合 {9,10,11}, {9..13}, {9..16}、各 k で2基底間で符号
一致 = base-free 証拠)。K8505 (j=3: k≥6)・K8507 D3' (j=4:
k≥9) と合わせシフト則表は 6, 9, 12, 14, 17 (j=6 のステップは
+2 で +3 ではない)。Wronskian 型の手証明は未解決。

**E4 (no-tie・D4'' 手証明).** k^{N+k−5}·A5(k) = 7(k−5)(k−1)^{N+k−1}
に k≥9, N≥1 の整数解なし。手証明: gcd(k^{N+k−5}, (k−1)^{N+k−1})=1
なので k^{N+k−5}|7(k−5)、したがって k^{N+k−5}≤7(k−5)。しかし
N≥1, k≥9 で N+k−5≥5 なので k^{N+k−5}≥k²、k²−7(k−5) =
k²−7k+35 > 0 (判別式 49−140<0) で矛盾。機械エコー: k=9..60 ×
N=1..300 で解ゼロ。

**E5 (exit 法則・手証明).** 鎖域 (k≥12, B≥B0inc5(k)) で行 k−5
は N<N5*(k) でちょうど失敗。N5*(k)=min{N≥1: k^{N+k−5}·A5(k) >
7(k−5)(k−1)^{N+k−1}} は base-free。証明: 位置 6..k−1 は
ncP=ncS=0 で s_j=0 (bad に数えない)、nbad(N)=0 ⟺ r(N)≥max_j
t_j、鎖より =t_5 (r≥t_5>t_0 で j=0 の二重カウントは無害)、
r(N)≥t_5 ⟺ k^{N+k−5}A5(k)≥7(k−5)(k−1)^{N+k−1}、両辺の比は
ステップごとに k/(k−1)>1 倍で単調、D4'' で最初の交叉が N5*
(最小性の ≤ を < に昇格)。canonical base (a0(k)−2) では
exit==N5* が k=11..60 全50件: k=16..60 は定理実例
(canonical≥B0inc5)、k=11..15 は鎖域外の模型的事実 (k=11 は
行最大 t_0 を r(N5*) が帯全体を飛び越え、k=12..15 は t_5 が
行最大)。k=9,10 は exit=N5*+1 (r は N5* で帯内の t_5 を越え
(この時点ではまだ行最大 t_0 未満)、N5*+1 で行最大をクリア)。

**E6 (count-7 センサス).** canonical base で失敗範囲の count は
k=12..60 でちょうど7、dip は k=31 (N5*−1=69, count 4)、
k=35 (83, 3)、k=44 (116, 4)、k=51 (143, 3)、k=59 (175, 4)
の5件のみ。いずれも単一最終ステップ dip で、count 4 ⟺
r(N5*−1)∈(t_1,t_2)、count 3 ⟺ r(N5*−1)∈(t_2,t_3) を機械検証。
行 k−4 の dip {24,28} (count 2) と失敗集合も dip 深さも不同。
count-7⟺r(N5*−1)≤t_0(B) なので成立域は h5_k(B)≥0 が支配
(5次の単一交差解析は未解決、K8503 B1/K8506 B3/K8508 B4 類似)。

**E7 (セグメント+5行階段).** canonical base, k=12..60:
[N5*,N4*) の失敗集合は {k−1:3, k−2:4, k−3:5, k−4:6} —
ただし行 k−4 dip 点 N=N4*−1 の k=24,28 (出版 K8508 dip) と
k=52,58 (新規の同型現象、r(N4*−1)∈(t_2,t_3) of row k−4) では
行 k−4 が count 2 で他行は不変。5行階段 N5*≤N4*≤N3≤N2≤NEXP
が全 k=12..60 で表レベル成立。新ステップ t_{k−5,5}<t_{k−4,4}
は Δ_5(k)=3(k−4)D_5−7k(k−5)D_4 = 20k⁴+10k³+10k²+17k−24 で
k≥1 の全称手証明 (各単項式は k=1 で最小なので Δ_5(k)≥Δ_5(1)
=33>0)。したがって両 exit が存在する限り N5*≤N4* は全称。

**E8 (出版データクロスチェック).** 出版 k58/59/60 prelim の
行 k−5 exit は rows_k_minus 規約 (count が階段値7を外れる最初の
N) で N5*, N5*, N5*−1 (k=59 の規約値175は E6 の dip 点
{175:4} そのもの)、anatomy 規約 (最初の nbad=0) では3件とも
N5* (171, 176, 180)。独立経路 (出版モデル表データ vs 閉形式)。

## 限界 (過大主張なし)

- t5 の Lemma-E 手導出は未主張 (機械 fit+検証のみ)。
- B0inc5(k) の閉形式は表以外未主張 (k≥18 で k+2 は表の読み)。
- 支配窓 (j=5: k≥12 等) の base-free 手証明は未解決 (2基底符号一致のみ)。
- count-7 ドメイン閾値 B5(k) (5次 h5 の単一交差) は未解決。
- k≤11 の exit 法則は未主張 (k=9,10,11 の canonical exit は模型的事実)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。

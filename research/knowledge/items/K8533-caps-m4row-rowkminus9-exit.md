---
id: K8533
title: "en_scan 最終から9番目の行 (family row k−9) の t9 閉形式・exit 法則・canonical センサス: t_{k−9,9} = 11(k−9)(k−1)^{k−1}/(k^{k−8}·D9(k))、D9 = 11k⁸+2(k⁷+k⁶+k⁵+k⁴+k³+k²+k+1) (族法則 j=9 成分・base-free、k=10..60 を3基底で機械検証・k=10 (行1) はスロット境界 k=j+1)、増加鎖表 B0inc9(k) (t_0<…<t_9 が B≥B0inc9(k) から全称、k=21..60、単発スパイク 1086 (k=21・near-等差治癒: サフィックス鎖が 23, 143, 278, 412, 547, 682, 816, 951, 1086 で成長 = +120 後 交替 +134/+135 — j=8 の3連スパイクと対照的な単発型)、296 (k=22・厳密等差治癒 24, 44, 80, 116, 152, 188, 224, 260 = 44 以降ちょうど +36/段)、3点最小台地 41 (k=37..39)、以降単調増加して k=60 で 62、k=10..20 は記録基底 k+2..1000 の全域で鎖なし・k+2..200 で t_9<t_8 の j=9 反転窓)、no-tie D4'''''' 手証明 (各素因数 p|k で (N+k−9)v_p(k)≤v_p(11(k−9))、よって k^{N+k−9}|11(k−9)、しかし N≥1,k≥10 で k^{N+k−9}≥k²>11(k−9) (k²−11k+99>0・判別式 121−396<0 で全 k) で矛盾・K8521 一般補題の j=9 実例は (k−20)²≥0)、exit 法則 (鎖域 k≥21・B≥B0inc9(k) で行 k−9 は N<N9*(k) でちょうど失敗、N9*(k)=min{N: k^{N+k−9}·D9(k)>11(k−9)(k−1)^{N+k−1}} は base-free)、canonical base で exit==N9* が k=10..60 中 46件 (例外は散発集合 k=12,14,15,16 のみ exit=N9*+1・j=8 の連続ブロック {11..15} と対比的な新構造: +1 例外が非連続で k=13 は clean な exit==N9* の穴・失敗スロット集合 [0..4]/[0,1]/[0..3]/[0..7]・正規基底で閾値完全逆転 (降順) の band-crossing を凍結検証)、定理実例は k=27..60 (canonical≥B0inc9・オンセットは j=8 の 25 から +2)、k=10,11,13,17..23 は全帯ジャンプ型・k=24..26 は t_9-max 亜鎖型の模型的事実、count-11 センサス (canonical dip は k=38 (N9*−1=89, count 9・失敗スロット {1..9} の j0-late 型・10スロット帯写像 count c⟺r∈(t_{9−c},t_{10−c})) のみ・深さ9は全行の canonical dip の最深記録 (従来 j=8 k=36 の 8)・j=8 dip 集合 {36,48} と互いに素で dip 位置は行固有)、セグメント [N9*,N8*)={k−1:3,k−2:4,k−3:5,k−4:6,k−5:7,k−6:8,k−7:9,k−8:10} (k=12..60、例外はちょうど出版 K8528 の行 k−8 dip 点 N=N8*−1 の k=36,48 (行 k−8 が count 8/1)、新規例外なし・新 dip (k=38) は N9*−1 点でセグメント外)、9行階段 N9*≤N8*≤N7*≤N6*≤N5*≤N4*≤N3≤N2≤NEXP (k=10..60、新ステップ t_9<t_8 は Δ_9=54k⁸+18(k⁷+…+k²)+29k−80 (K8524 族形式と厳密一致) で k≥2 全称)、N9*(10)=N8*(10)=1 の等式 (K8531 の equal-table センサス帯 k≥12 の外側の新観測)・N8*−N9*=3 となる k=12,16 は出版 K8531 の j=9 double-gap 集合 {12,16} と厳密一致 (閉形式経路とエンジンセンサスの独立合意)、出版 anatomy クロスチェック (k=58,59,60 の行 k−9 exit = N9* = 167, 171, 175 の 3/3)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, count-law, segments, canonical-census]
aliases: [row k-9 exit law, N9star exit law, t9 closed form, B0inc9 chain table, canonical count-11 census, row k-9 segments, D4 sextuple-prime no-tie, scattered +1 exception set, k=21 single spike near-AP healing, deepest canonical dip depth 9]
relations:
  - type: depends_on
    target: K8528
    note: "一つ上の行 k−8 の N8*・dip 点 {36,48}・9行階段の参照元。E6 セグメント例外は出版 dip 点そのもの (行 k−8 count 8/1、帯所属も再検証)。j=8 の連続 +1 ブロック {11..15} に対する j=9 の散発集合 {12,14,15,16} (k=13 穴つき) の対比も本 item"
  - type: depends_on
    target: K8519
    note: "t9 閉形式は族法則の j=9 成分 (K8521 が c_9=11, e_9=2 を先に確認済み・本キットで3基底・k=10..60 の独立再検証)。階段ステップ t_9<t_8 の正値性は Δ_9 (K8524 一般恒等式の j=9 特例)"
  - type: depends_on
    target: K8521
    note: "一般 no-tie 補題 ((j+2)(k−j)≤(k+2)²/4<k²) の j=9 実例は (k−20)²≥0。stage-2 キット形式の先例"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) 定義・行 k−1 (μ_k)・NEXP=a0−k"
  - type: related
    target: K8515
    note: "k=58..60 prelim の anatomy 表 (H9 クロスチェックの相手、独立経路・167/171/175)"
  - type: related
    target: K8531
    note: "0945z レーンの exit-class j=7..11 適用: 本 item の N8*−N9*=3 の点 k=12,16 は同 item の j=9 double-gap 集合 {12,16} と厳密一致 (独立合意)。N9*(10)=N8*(10)=1 の等式は同 item のセンサス帯 (k≥12) の外側の新観測"
  - type: related
    target: K8526
    note: "adjacent-exit trichotomy (j=3..6 出版) の行間ギャップ構造の行内対応物。本 item のセグメント [N9*,N8*) は N9*<N8* 側"
  - type: related
    target: K8534
    note: "同一キットの family law j=12 + 支配窓 j=12 (K8529 preregistration の確認) 側"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus9-exit-20270102/scripts/rowkminus9_exit.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・X1 拡張 Newton ブリッジ96点両方向・G1 t9 法則 (k=10..60・3基底)・G2 B0inc9 表+上方向鎖 (k=21 は B=1200、k=22 は B=400、他は B=200) と k=10..20 反転 (k+2..200 全基底) および鎖不在 (k+2..1000)・G3 支配窓 j=9,10,11,12・G4 no-tie 機械エコー (k=10..60×N=1..300)・G5 canonical exit 法則 (46件 N9* + 散発集合4件 N9*+1・失敗スロット集合凍結)+count-11 センサス+帯所属・G6 セグメント+9行階段 (例外は出版2点のみ)・G7 family law j=12 (K8534 側)・H9 anatomy クロスチェック 3/3・G8 tamper 6/6、208560 チェック PASS・再実行バイト同一 (3回)・約46秒)"
  - path: research/experiments/caps-m4row-rowkminus9-exit-20270102/output/rowkminus9_exit_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc9 表 (k=21 は 1086)・per-k canonical 表・canonical dips {38:{89:9}} と +1 dips {12:{2:6}, 14:{9:3}, 15:{12:5}, 16:{15:9}}・セグメント例外 k={36,48}・支配窓オンセット {9:21, 10:23, 11:25, 12:28})"
  - path: research/experiments/caps-m4row-rowkminus9-exit-20270102/README.md
    role: certificate
    note: "手証明 (D4'''''' no-tie の全文・E2 exit 法則の組み立て・Δ_9 と Δ_12 の正値性・k=21 スパイクの near-等差治癒と k=22 の厳密等差治癒プロファイル) と機械範囲の明示的区別。未主張: B0inc9 閉形式・支配窓の base-free 手証明・count-11 ドメイン閾値 B9(k)・k=10..26 の canonical exit (模型的事実)・j≥13 の族法則"
---

## 定理連鎖 (stage-2, row k−9)

**E1 (t9 閉形式).** t_{k−9,9} = 11(k−9)(k−1)^{k−1}/(k^{k−8}·D9(k))、
D9(k) = 11k⁸+2(k⁷+k⁶+k⁵+k⁴+k³+k²+k+1)。base-free、サポート {0..9}、
P/S 両側で a について次数9、ncP[0..9]>0。k=10..60 を各3基底で
エンジンと直接比較して機械検証 (族法則 K8519 の j=9 成分の
独立再検証・k=10 (行1) はスロット境界 j+1=10 で最初の適合)。

**E2 (増加鎖・B0inc9 表).** 各 k=21..60 に最小基底 B0inc9(k) が存在し、
B≥B0inc9(k) で t_0<…<t_9 が全称 (k=21 は B=1200、k=22 は B=400、
他は B=200 まで機械検証)。表: 1086 (k=21、単発スパイク。
サフィックス鎖の成長基底は 23, 143, 278, 412, 547, 682, 816, 951,
1086 = 初段 +120 後 交替 +134/+135 の near-等差治癒 — j=7 (k=17,
+47)・j=8 (k=19, +77) の厳密等差と対照的)、296 (k=22、厳密等差:
24, 44, 80, 116, 152, 188, 224, 260 = 44 以降ちょうど +36/段)、
180, 133, 108, 93, 82, 74, 69, 64, 60, 53, 50, 47, 43, 42、
41 (k=37..39、3点最小台地 — j=8 の4点台地 (k=29..32) と対照的)、
以降単調増加 42, 43, …, 62 (k=60)。k=10..20 は記録基底
k+2..1000 の全域で鎖が存在せず (発見フェーズでは k+2..3000 まで
確認)、k+2..200 では t_9<t_8 (j=9 反転窓、支配窓 j=9: k≥21 と整合)。
B0inc9(k) の閉形式は表以外未主張。

**E3 (no-tie・D4'''''' 手証明).** k^{N+k−9}·D9(k) = 11(k−9)(k−1)^{N+k−1}
に k≥10, N≥1 の整数解なし。手証明: 素数 p|k を取り両辺の v_p を
とると p∤(k−1) より (N+k−9)v_p(k) ≤ v_p(11(k−9)) (v_p(D9)≥0)。
全 p|k について掛け合わせると k^{N+k−9}|11(k−9)、よって
k^{N+k−9}≤11(k−9)。しかし N≥1, k≥10 で N+k−9≥2 なので
k^{N+k−9}≥k²、k²−11k+99>0 (判別式 121−396<0、全 k で正) で矛盾。
K8521 一般補題の j=9 実例の第一不等式は (k−20)²≥0 (k=20 で等号)。∎

**E4 (exit 法則).** 鎖域で行 k−9 は N<N9*(k) でちょうど失敗
(N9* は base-free、サポート+ncP>0+D4'''''' no-tie+単調比較)。
canonical base で exit==N9* が k=10..60 中 46件。例外は
**散発集合 k=12,14,15,16** (exit=N9*+1): j=7 の散発 {10,11,15}・
j=8 の連続 {11..15} に続く第3の形状で、**k=13 がブロック領域内の
clean な穴** (exit==N9*) となる非連続構造。+1 例外点の
失敗スロット集合 [0..4]/[0,1]/[0..3]/[0..7]・dip count 6/3/5/9
(N=N9* における band-crossing) を凍結検証。定理実例は k=27..60
(canonical≥B0inc9)、k=10,11,13,17..23 は全帯ジャンプ型・
k=24..26 は t_9-max 亜鎖型の模型的事実 (定理実例オンセットは
j ごとに +2: j=8 で 25 → j=9 で 27)。

**E5 (count-11 センサス).** canonical dip は k=38 のみ
(N9*−1=89, count 9)。失敗スロットは {1..9} で j=0 スロットが
dip 点で失敗しない j0-late 型。深さ9は全行の canonical dip の
最深記録 (従来 j=8 k=36 の深さ8)。j=8 dip 集合 {36,48} と
互いに素 (dip 位置は行固有)。+1 例外の dip は N=N9* 自体:
{12: 6, 14: 3, 15: 5, 16: 9}。

**E6 (セグメント・9行階段).** [N9*,N8*) は k=12..60 で
{k−1:3, …, k−8:10} (例外は出版 K8528 の行 k−8 dip 点
k=36,48 のみ・新規例外なし)。9行階段 N9*≤N8*≤…≤NEXP は
k=10..60。**N9*(10)=N8*(10)=1 は K8531 の equal-table センサス帯
(k≥12) の外側の等式**。**N8*−N9*=3 の点 k=12,16 は出版 K8531 の
j=9 double-gap 集合 {12,16} と厳密一致** (閉形式経路と
エンジンセンサスの独立合意)。新ステップ t_9<t_8 は
Δ_9=54k⁸+18(k⁷+…+k²)+29k−80>0 (k≥2 全称・K8524 族形式)。

**E7 (anatomy クロスチェック).** k=58,59,60 の出版 prelim
anatomy の行 k−9 exit は N9* = 167, 171, 175 と 3/3 一致
(独立経路)。

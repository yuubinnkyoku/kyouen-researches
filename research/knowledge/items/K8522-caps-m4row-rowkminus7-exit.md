---
id: K8522
title: "en_scan 最終から7番目の行 (family row k−7) の t7 閉形式・exit 法則・canonical センサス: t_{k−7,7} = 9(k−7)(k−1)^{k−1}/(k^{k−6}·D7(k))、D7 = 9k⁶+2(k⁵+k⁴+k³+k²+k+1) (族法則 j=7 成分・base-free、k=8..60 を3基底で機械検証・k=8 (行1) は K8519 ドメインの記録拡張)、増加鎖表 B0inc7(k) (t_0<…<t_7 が B≥B0inc7(k) から全称、k=17..60、k=17 はスパイク289 (B の増加とともに上段から段階的に治癒・初段 +35 の後 各段ちょうど +47 の等差: top-2 が B=19、top-3 が 54、top-4 が 101、top-5 が 148、top-6 が 195、top-7 が 242、完成 289)、k=29 は単一最小値31、k=30..60 はすべて k+2、k=9..16 は記録基底 k+2..1000 の全域で鎖なし・k+2..200 で t_7<t_6 の j=7 反転窓)、no-tie D4'''' 手証明 (各素因数 p|k で (N+k−7)v_p(k)≤v_p(9(k−7))、よって k^{N+k−7}|9(k−7)、しかし k^{N+k−7}≥k³>9(k−7) (k³−9k+63>0, k≥9) で矛盾・K8521 一般補題の独立先鋭化)、exit 法則 (鎖域 k≥17・B≥B0inc7(k) で行 k−7 は N<N7*(k) でちょうど失敗、N7*(k)=min{N: k^{N+k−7}·D7(k)>9(k−7)(k−1)^{N+k−1}} は base-free)、canonical base で exit==N7* が k=9..60 中 49件 (例外は k=10,11,15 のみで exit=N7*+1・正規基底で閾値が完全逆転 (降順) という新構造: r は N7* で行最小の t_7 を越え、N7*+1 で行最大 t_0 をクリア、失敗スロット集合 {0,1}/{0}/{0,1} を凍結検証)、定理実例は k=22..60 (canonical≥B0inc7)、k=9..19 は全帯ジャンプ型・k=20,21 は t_7-max 亜鎖型の模型的事実、count-9 センサス (canonical dip は k=43 (N7*−1=110, count 5), 49 (133, 3), 60 (177, 1) の3件で3つの異なる深さ・8スロット帯写像 count c⟺r∈(t_{7−c},t_{8−c}) を機械検証、j=6 dip 集合 {37,40,50,59,60} と共通するのは k=60 のみで dip 位置は行固有、+1 グループの dip は N7* 自点)、セグメント [N7*,N6*)={k−1:3, k−2:4, k−3:5, k−4:6, k−5:7, k−6:8} (k=12..60、例外はちょうど出版 K8520 の行 k−6 dip 点 N=N6*−1 の k=37,40,50,59,60 (行 k−6 が count 5/2/4/1/6)、新規例外なし・新 dip (k=43,49,60) は N7*−1 点でセグメント外)、7行階段 N7*≤N6*≤N5*≤N4*≤N3≤N2≤NEXP (k=9..60、新ステップ t_7<t_6 は Δ_7=35k⁶+14(k⁵+…+k²)+23k−48 (族形式と厳密一致) で k≥2 全称)、出版 anatomy クロスチェック (k=58,59,60 の行 k−7 exit = N7* = 169, 173, 178 の 3/3)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, count-law, segments, canonical-census]
aliases: [row k-7 exit law, N7star exit law, t7 closed form, B0inc7 chain table, canonical count-9 census, row k-7 segments, D4 quadruple-prime no-tie, k=17 spike constant-step healing]
relations:
  - type: depends_on
    target: K8519
    note: "t7 閉形式は族法則の j=7 成分、階段ステップ t_7<t_6 の正値性は成分5 (Δ_7)。本キットで3基底・k=8..60 の独立再検証 (k=8/行1 はスロット拡張の記録)"
  - type: depends_on
    target: K8520
    note: "stage-2 枠組みと行 k−6 の N6*・dip 点 {37,40,50,59,60}・7行階段の参照元。E7 セグメント例外は出版 dip 点そのもの (行 k−6 count 5/2/4/1/6、帯所属も再検証)"
  - type: depends_on
    target: K8521
    note: "一般 no-tie 補題 (j=7 を既に含む) と j=10 予測の preregistration。D4'''' はその独立な先鋭化 (k³ まで持ち上げ・D_j の吸収を回避)"
  - type: depends_on
    target: K8508
    note: "行 k−4 の N4* (7行階段) と stage-2 キット形式の先例"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) 定義・行 k−1 (μ_k)・NEXP=a0−k"
  - type: related
    target: K8515
    note: "k=58..60 prelim の anatomy 表 (H9 クロスチェックの相手、独立経路・169/173/178)"
  - type: related
    target: K8525
    note: "full-reversal window law (0945z レーン出版): 行 k−7 の full-band 反転は k=8..16 で全記録基底 k+2..200。本キットの j=7 反転窓 (k=9..16 で t_7<t_6) はその k=9..16 部分と整合"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus7-exit-20270102/scripts/rowkminus7_exit.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・X1 拡張 Newton ブリッジ96点両方向・G1 t7 法則 (k=8..60・3基底)・G2 B0inc7 表+上方向鎖 (k=17 は B=1000 まで、他は B=200) と k=9..16 反転 (k+2..200 全基底) および鎖不在 (k+2..1000)・G3 支配窓 j=7,8,9,10・G4 no-tie 機械エコー (k=9..60×N=1..300)・G5 canonical exit 法則 (49件 N7* + 3件 N7*+1・失敗スロット集合凍結)+count-9 センサス+帯所属・G6 セグメント+7行階段 (例外は出版5点のみ)・G7 family law j=10 (K8523 側)・H9 anatomy クロスチェック 3/3・G8 tamper 6/6、203837 チェック PASS・再実行バイト同一・約52秒)"
  - path: research/experiments/caps-m4row-rowkminus7-exit-20270102/output/rowkminus7_exit_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc7 表 (k=17 は289)・per-k canonical 表・dips {43:{110:5}, 49:{133:3}, 60:{177:1}} と +1 dips {10:{2:3}, 11:{5:2}, 15:{16:3}}・セグメント例外 k={37,40,50,59,60})"
  - path: research/experiments/caps-m4row-rowkminus7-exit-20270102/README.md
    role: certificate
    note: "手証明 (D4'''' no-tie の全文・E2 exit 法則の組み立て・Δ_7 と Δ_10 の正値性・k=17 スパイクの等差治癒プロファイル) と機械範囲の明示的区別。未主張: B0inc7 閉形式・支配窓の base-free 手証明・count-9 ドメイン閾値 B7(k)・k=9..21 の canonical exit (模型的事実)・j≥11 の族法則"
---

## 定理連鎖 (stage-2, row k−7)

**E1 (t7 閉形式).** t_{k−7,7} = 9(k−7)(k−1)^{k−1}/(k^{k−6}·D7(k))、
D7(k) = 9k⁶+2(k⁵+k⁴+k³+k²+k+1)。base-free、サポート {0..7}、
P/S 両側で a について次数7、ncP[0..7]>0。k=8..60 を各3基底で
エンジンと直接比較して機械検証 (族法則 K8519 の j=7 成分の
独立再検証・k=8 (行1) はスロット域の記録拡張で最初の適合)。

**E2 (増加鎖・B0inc7 表).** 各 k=17..60 に最小基底 B0inc7(k)
が存在し、B≥B0inc7(k) で t_0<…<t_7 が全称 (k=17 は B=1000
まで、他は B=200 まで機械検証)。表: 289 (k=17、スパイク。
B の増加とともに上段から段階的に治癒し、top-2 サブ鎖が B=19、
以降 各段ちょうど +47 の等差: 19, 54, 101, 148, 195, 242, 289 —
j=6 スパイク (k=14, 738) よりも単純な一定コスト構造)、
143 (k=18)、100, 80, 68, 59, 53, 43, 39, 33, 32, 32、
31 (k=29、単一最小値)、以降 k=30..60 はすべて k+2 (32..62)。
k=9..16 は記録基底 k+2..1000 の全域で鎖が存在せず、
k+2..200 では t_7<t_6 (j=7 反転窓、支配窓 j=7: k≥17 と整合)。
B0inc7(k) の閉形式は表以外未主張 (discovery は B=3000 まで走査)。

**E3 (no-tie・D4'''' 手証明).** k^{N+k−7}·D7(k) = 9(k−7)(k−1)^{N+k−1}
に k≥9, N≥1 の整数解なし。手証明: 素数 p|k を取り両辺の
v_p をとると p∤(k−1) より (N+k−7)v_p(k) ≤ v_p(9(k−7))
(v_p(D7)≥0)。全 p|k について掛け合わせると
k^{N+k−7}|9(k−7)、よって k^{N+k−7}≤9(k−7)。しかし
N≥1, k≥9 で N+k−7≥3 なので k^{N+k−7}≥k³、
k³−9k+63>0 (k≥9、単調) で矛盾。∎ K8521 一般補題の独立な
先鋭化 (k² 境界を k³ に引き上げ、D_j の coprime 分割への
吸収を回避)。機械エコー: k=9..60 × N=1..300 で解ゼロ。

**E4 (exit 法則).** 鎖域 (k≥17, B≥B0inc7(k)) で行 k−7 は
N<N7*(k) でちょうど失敗。N7*(k)=min{N≥1: k^{N+k−7}·D7(k) >
9(k−7)(k−1)^{N+k−1}} は base-free。証明は K8518/K8520 E2 と
同構 (サポート {0..7} + 鎖 + r の単調性 + D4'''')。canonical
base (a0(k)−2) では exit==N7* が k=9..60 のうち49件で、
例外は k=10,11,15 のみ exit=N7*+1。構造モード:
k=22..60 は定理実例 (canonical≥B0inc7・鎖が canonical で成立)、
k=9..19 は全帯ジャンプ型模型的事実 (行最大 t_0 を r(N7*) が
飛び越え)、k=20,21 は t_7-max 亜鎖型 (行最大は t_7 だが
canonical<B0inc7・exit はそれでも N7* と一致)。
k=10,11,15 では正規基底の閾値が完全に逆転 (t_0 が最大・
t_7 が最小) しており、r は N7* で行最小の t_7 を越えて
帯の中に入り、N7*+1 で行最大 t_0 をクリアする
(band-crossing・失敗スロット集合 {0,1}/{0}/{0,1} を凍結検証)。

**E5 (count-9 センサス).** canonical base で失敗範囲の count は
k=9..60 でちょうど9、dip は最後の失敗ステップのみ:
canonical グループでは k=43 (N7*−1=110, count 5)、
k=49 (133, 3)、k=60 (177, 1) の3件・3つの異なる深さ
(帯写像 8スロット: count c⟺r∈(t_{7−c},t_{8−c})、
5⟺(t_2,t_3), 3⟺(t_4,t_5), 1⟺(t_6,t_7) を機械検証)。
j=6 の dip 集合 {37,40,50,59,60} と共通するのは k=60 のみ —
dip 位置は行固有で、k=60 は両行で dip する唯一の k。
+1 グループ (k=10,11,15) の dip は N=N7* 自点
(count 3, 2, 3 = 失敗トップスロット数+1)。

**E6 (セグメント+7行階段).** canonical base, k=12..60:
[N7*,N6*) の失敗集合は {k−1:3, k−2:4, k−3:5, k−4:6,
k−5:7, k−6:8} — ただし出版 K8520 の行 k−6 dip 点
N=N6*−1 の k=37,40,50,59,60 では行 k−6 が count 5/2/4/1/6
で他行は不変 (帯所属も再検証)。新規例外なし (新 dip
k=43,49,60 は N7*−1 点でセグメントの外)。7行階段
N7*≤N6*≤N5*≤N4*≤N3≤N2≤NEXP が全 k=9..60 で成立。
新ステップ t_{k−7,7}<t_{k−6,6} は Δ_7(k)=4(k−6)D_7−
9k(k−7)D_6 = 35k⁶+14(k⁵+…+k²)+23k−48 (staircase-gap
family と厳密一致・機械検証) で k≥2 全称手証明
(K8519 成分5)。

**E7 (出版データクロスチェック).** 出版 k58/59/60 prelim の
anatomy 規約で行 k−7 の exit は3件とも N7*
(169, 173, 178)。独立経路 (出版モデル表データ vs 閉形式)。

## 限界 (過大主張なし)

- B0inc7(k) の閉形式は表以外未主張 (k=17 の289・k=29 の31 は
  表の読み)。k=17 の等差治癒 (+47) は記録された観察で、
  その導出は未解決。
- 支配窓 (j=7..10) の base-free 手証明は未解決 (2基底符号一致のみ)。
- count-9 ドメイン閾値 B7(k) (8次 h7 の単一交差) は未解決。
- k≤21 の canonical exit は模型的事実 (鎖域外)。k=10,11,15 の
  逆転構造の発生条件も未解決。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。

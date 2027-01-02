---
id: K8528
title: "en_scan 最終から8番目の行 (family row k−8) の t8 閉形式・exit 法則・canonical センサス: t_{k−8,8} = 5(k−8)(k−1)^{k−1}/(k^{k−7}·D8(k))、D8 = 5k⁷+(k⁶+k⁵+k⁴+k³+k²+k+1) (族法則 j=8 成分・base-free、k=9..60 を3基底で機械検証・k=9 (行1) はスロット境界 k=j+1)、増加鎖表 B0inc8(k) (t_0<…<t_8 が B≥B0inc8(k) から全称、k=19..60、鎖オンセット3連 k=19,20,21 はすべてスパイク型: k=19 は546 (top-2 サブ鎖が B=21、以降 各段ちょうど +77 の等差: 21, 84, 161, 238, 315, 392, 469, 546 — j=7 の k=17 (+47) に続く2例目の等差治癒)、k=20 は210 (top-2 at 22・~+29/段)、k=21 は137 (top-2 at 23・+19/+18 交互)、k=29..32 は4点最小台地55、以降単調増加して k=60 で93、k=9..18 は記録基底 k+2..1000 の全域で鎖なし・k+2..200 で t_8<t_7 の j=8 反転窓)、no-tie D4''''' 手証明 (各素因数 p|k で (N+k−8)v_p(k)≤v_p(5(k−8))、よって k^{N+k−8}|5(k−8)、しかし N≥1,k≥9 で k^{N+k−8}≥k²>5(k−8) (k²−5k+40>0・判別式 25−160<0 で全 k) で矛盾)、exit 法則 (鎖域 k≥19・B≥B0inc8(k) で行 k−8 は N<N8*(k) でちょうど失敗、N8*(k)=min{N: k^{N+k−8}·D8(k)>5(k−8)(k−1)^{N+k−1}} は base-free)、canonical base で exit==N8* が k=9..60 中 49件 (例外は連続ブロック k=11,12,13,14,15 のみ exit=N8*+1・j=7 の散発例外 {10,11,15} と異なる新構造: +1 例外が一つの連続区間を成し、失敗スロット集合 [0..2]/[0..4]/[0..5]/[0..6]/[0..7] が k とともに単調拡大・dip count 4/6/7/8/9、正規基底で閾値完全逆転 (降順) の band-crossing を凍結検証)、定理実例は k=25..60 (canonical≥B0inc8)、k=9,10,16..21 は全帯ジャンプ型・k=22,23,24 は t_8-max 亜鎖型の模型的事実、count-10 センサス (canonical dip は k=36 (N8*−1=83, count 8), 48 (128, 1) の2件・9スロット帯写像 count c⟺r∈(t_{8−c},t_{9−c}) を機械検証、k=36 の深さ8は全行の canonical dip の最深記録 (j=6: 最大6, j=7: 最大5)、j=7 dip 集合 {43,49,60} と互いに素で dip 位置は行固有)、セグメント [N8*,N7*)={k−1:3, k−2:4, k−3:5, k−4:6, k−5:7, k−6:8, k−7:9} (k=12..60、例外はちょうど出版 K8522 の行 k−7 dip 点 N=N7*−1 の k=43,49,60 (行 k−7 が count 5/3/1)、新規例外なし・新 dip (k=36,48) は N8*−1 点でセグメント外)、8行階段 N8*≤N7*≤N6*≤N5*≤N4*≤N3≤N2≤NEXP (k=9..60、新ステップ t_8<t_7 は Δ_8=44k⁷+16(k⁶+…+k²)+26k−63 (K8524 族形式と厳密一致) で k≥2 全称)、出版 anatomy クロスチェック (k=58,59,60 の行 k−8 exit = N8* = 168, 172, 176 の 3/3)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, count-law, segments, canonical-census]
aliases: [row k-8 exit law, N8star exit law, t8 closed form, B0inc8 chain table, canonical count-10 census, row k-8 segments, D4 quintuple-prime no-tie, contiguous +1 exception block, k=19 spike constant-step healing +77]
relations:
  - type: depends_on
    target: K8519
    note: "t8 閉形式は族法則の j=8 成分 (K8525 の concordant 値 c_8=5, e_8=1 と整合)、階段ステップ t_8<t_7 の正値性は Δ_8 (K8524 一般恒等式の j=8 特例)。本キットで3基底・k=9..60 の独立再検証"
  - type: depends_on
    target: K8522
    note: "一つ上の行 k−7 の N7*・dip 点 {43,49,60}・8行階段の参照元。E6 セグメント例外は出版 dip 点そのもの (行 k−7 count 5/3/1、帯所属も再検証)。j=7 の散発例外 {10,11,15} に対する j=8 の連続ブロック {11..15} の対比も本 item"
  - type: depends_on
    target: K8521
    note: "一般 no-tie 補題 (j=8 を既に k² 境界で包含) と stage-2 キット形式の先例。D4''''' は valuation 形の独立再実装"
  - type: depends_on
    target: K8508
    note: "行 k−4 の N4* (8行階段) と stage-2 キット形式の先例"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) 定義・行 k−1 (μ_k)・NEXP=a0−k"
  - type: related
    target: K8515
    note: "k=58..60 prelim の anatomy 表 (H9 クロスチェックの相手、独立経路・168/172/176)"
  - type: related
    target: K8525
    note: "full-reversal window law (0945z レーン出版): 行 k−8 の反転窓は k=9..18 (本キットの j=8 反転窓と一致)"
  - type: related
    target: K8526
    note: "adjacent-exit trichotomy (0945z レーン出版): N8*=N7* 型と N8*<N7* 型の隣接 exit 分類。本キットのセグメント [N8*,N7*) は N8*<N7* 側の構造"
  - type: related
    target: K8527
    note: "exit class law + gap finiteness (0945z レーン出版 10:49Z、N_{j−1}*−N_j* = floor(delta_j)+1−[{A_{j−1}}>{delta_j}]): 本 item の8行階段・セグメント [N8*,N7*) (長さは1か2) と整合し、E6 のセグメント内失敗構造はこの行間ギャップ法則の行内対応物。K番号は同レーンの出版 (10:49Z) を受けて本 item は K8527→K8528 に振り直し (内容の重複なし・kit パスも非衝突)"
  - type: related
    target: K8529
    note: "同一キットの family law j=11 + 支配窓 j=11 (K8523 preregistration の確認)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus8-exit-20270102/scripts/rowkminus8_exit.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・X1 拡張 Newton ブリッジ96点両方向・G1 t8 法則 (k=9..60・3基底)・G2 B0inc8 表+上方向鎖 (k=19 は B=1000 まで、他は B=200) と k=9..18 反転 (k+2..200 全基底) および鎖不在 (k+2..1000)・G3 支配窓 j=8,9,10,11・G4 no-tie 機械エコー (k=9..60×N=1..300)・G5 canonical exit 法則 (49件 N8* + 連続ブロック5件 N8*+1・失敗スロット集合凍結)+count-10 センサス+帯所属・G6 セグメント+8行階段 (例外は出版3点のみ)・G7 family law j=11 (K8529 側)・H9 anatomy クロスチェック 3/3・G8 tamper 6/6、206406 チェック PASS・再実行バイト同一 (3回・fresh-cold 含む)・約56秒)"
  - path: research/experiments/caps-m4row-rowkminus8-exit-20270102/output/rowkminus8_exit_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc8 表 (k=19 は546)・per-k canonical 表・canonical dips {36:{83:8}, 48:{128:1}} と +1 dips {11:{2:4}, 12:{5:6}, 13:{8:7}, 14:{11:8}, 15:{14:9}}・セグメント例外 k={43,49,60})"
  - path: research/experiments/caps-m4row-rowkminus8-exit-20270102/README.md
    role: certificate
    note: "手証明 (D4''''' no-tie の全文・E2 exit 法則の組み立て・Δ_8 と Δ_11 の正値性・k=19 スパイクの等差治癒プロファイル) と機械範囲の明示的区別。未主張: B0inc8 閉形式・支配窓の base-free 手証明・count-10 ドメイン閾値 B8(k)・k=9..24 の canonical exit (模型的事実)・j≥12 の族法則"
---

## 定理連鎖 (stage-2, row k−8)

**E1 (t8 閉形式).** t_{k−8,8} = 5(k−8)(k−1)^{k−1}/(k^{k−7}·D8(k))、
D8(k) = 5k⁷+(k⁶+k⁵+k⁴+k³+k²+k+1)。base-free、サポート {0..8}、
P/S 両側で a について次数8、ncP[0..8]>0。k=9..60 を各3基底で
エンジンと直接比較して機械検証 (族法則 K8519 の j=8 成分の
独立再検証・k=9 (行1) はスロット境界 j+1=9 で最初の適合)。

**E2 (増加鎖・B0inc8 表).** 各 k=19..60 に最小基底 B0inc8(k)
が存在し、B≥B0inc8(k) で t_0<…<t_8 が全称 (k=19 は B=1000
まで、他は B=200 まで機械検証)。表: 546 (k=19、スパイク。
top-2 サブ鎖が B=21、以降 各段ちょうど +77 の等差:
21, 84, 161, 238, 315, 392, 469, 546 — j=7 の k=17 (+47/段) に
続く等差治癒の2例目)、210 (k=20、top-2 at 22・~+29/段)、
137 (k=21、top-2 at 23・+19/+18 交互)、105, 87, 76, 68, 63,
59, 57、55 (k=29..32、4点最小台地 — j=7 の単一最小値31と
異なる新形状)、以降単調増加 56, 56, 57, …, 93 (k=60)。
k=9..18 は記録基底 k+2..1000 の全域で鎖が存在せず、
k+2..200 では t_8<t_7 (j=8 反転窓、支配窓 j=8: k≥19 と整合)。
鎖オンセット3連 (k=19,20,21) がすべてスパイク型を示すのは
新観察 (j=7 では k=17 のみ)。B0inc8(k) の閉形式は表以外
未主張。

**E3 (no-tie・D4''''' 手証明).** k^{N+k−8}·D8(k) = 5(k−8)(k−1)^{N+k−1}
に k≥9, N≥1 の整数解なし。手証明: 素数 p|k を取り両辺の
v_p をとると p∤(k−1) より (N+k−8)v_p(k) ≤ v_p(5(k−8))
(v_p(D8)≥0)。全 p|k について掛け合わせると
k^{N+k−8}|5(k−8)、よって k^{N+k−8}≤5(k−8)。しかし
N≥1, k≥9 で N+k−8≥2 なので k^{N+k−8}≥k²、
k²−5k+40>0 (判別式 25−160<0、全 k で正) で矛盾。∎
機械エコー: k=9..60 × N=1..300 で解ゼロ。

**E4 (exit 法則).** 鎖域 (k≥19, B≥B0inc8(k)) で行 k−8 は
N<N8*(k) でちょうど失敗。N8*(k)=min{N≥1: k^{N+k−8}·D8(k) >
5(k−8)(k−1)^{N+k−1}} は base-free。証明は K8518/K8520/K8522
E2 と同構 (サポート {0..8} + 鎖 + r の単調性 + D4''''')。
canonical base (a0(k)−2) では exit==N8* が k=9..60 のうち
49件で、例外は k=11,12,13,14,15 のみ exit=N8*+1。新構造:
j=7 の例外 {10,11,15} は散発だったが、j=8 の例外は
一つの連続ブロックで、失敗スロット集合 [0..2], [0..4],
[0..5], [0..6], [0..7] と dip count 4,6,7,8,9 が k とともに
単調に拡大する。構造モード: k=25..60 は定理実例
(canonical≥B0inc8・鎖が canonical で成立)、k=9,10,16..21 は
全帯ジャンプ型模型的事実、k=22,23,24 は t_8-max 亜鎖型
(canonical<B0inc8・exit はそれでも N8* と一致)。
k=11..15 では正規基底の閾値が完全逆転 (t_0 が最大・t_8 が
最小) しており、r は N8* で行最小の t_8 を越えて帯の中に
入り、N8*+1 で行最大 t_0 をクリアする (band-crossing・
失敗スロット集合を凍結検証)。

**E5 (count-10 センサス).** canonical base で失敗範囲の count
は k=9..60 でちょうど10、dip は最後の失敗ステップのみ:
canonical グループでは k=36 (N8*−1=83, count 8)、k=48
(128, 1) の2件 (帯写像 9スロット: count c⟺r∈(t_{8−c},t_{9−c})、
8⟺(t_0,t_1), 1⟺(t_7,t_8) を機械検証)。k=36 の深さ8は
これまでの canonical dip の最深記録 (j=6: 最大6、j=7: 最大5)。
j=7 dip 集合 {43,49,60} と共通部分なし — dip 位置は行固有。
+1 ブロック (k=11..15) の dip は N=N8* 自点 (count 4,6,7,8,9
= 失敗トップスロット数+1)。

**E6 (セグメント+8行階段).** canonical base, k=12..60:
[N8*,N7*) の失敗集合は {k−1:3, k−2:4, k−3:5, k−4:6,
k−5:7, k−6:8, k−7:9} — ただし出版 K8522 の行 k−7 dip 点
N=N7*−1 の k=43,49,60 では行 k−7 が count 5/3/1 で他行は
不変 (帯所属も再検証)。新規例外なし (新 dip k=36,48 は
N8*−1 点でセグメントの外)。8行階段 N8*≤N7*≤N6*≤N5*≤N4*
≤N3≤N2≤NEXP が全 k=9..60 で成立。新ステップ t_{k−8,8}<
t_{k−7,7} は Δ_8(k)=9(k−7)D_8−5k(k−8)D_7 = 44k⁷+
16(k⁶+…+k²)+26k−63 (staircase-gap family (K8524) と厳密
一致・機械検証) で k≥2 全称手証明 (先頭項 44k⁷≥44·128>63)。

**E7 (出版データクロスチェック).** 出版 k58/59/60 prelim の
anatomy 規約で行 k−8 の exit は3件とも N8* (168, 172, 176)。
独立経路 (出版モデル表データ vs 閉形式)。

## 限界 (過大主張なし)

- B0inc8(k) の閉形式は表以外未主張。鎖オンセット3連スパイク
  (k=19,20,21) と等差治癒 (+77・+29・+19/+18) は記録された
  観察で、その導出は未解決 (j=7 の +47 との一般則が課題)。
- 支配窓 (j=8..11) の base-free 手証明は未解決 (2基底符号一致
  のみ)。
- count-10 ドメイン閾値 B8(k) (9次 h8 の単一交差) は未解決。
- k≤24 の canonical exit は模型的事実 (鎖域外)。k=11..15 の
  連続 +1 ブロックの発生条件 (j=7 の散発 {10,11,15} との
  関係) は未解決。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py
  は PC 到達不能のため未実行。

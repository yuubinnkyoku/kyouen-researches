---
id: K8531
title: "caps m4 隣接exit クラス法則の j=7..11 適用 + 三値性の破れの発見 + 完全 gap/equal 表: 辞書予測 ⌊δ_j⌋+1−[{A_{j−1}}>{δ_j}] が j=7..11・k=12..C(j)−1 の全 in-domain 点 (5,677点・census サイズ 483/733/1055/1458/1951、全決定を厳密整数比較で実行・浮動小数点は探索の操舵のみで括弧は再検証) で整数 exit 差 N_{j−1}*−N_j* と完全一致 (不一致ゼロ・K8527 の j=3..6 k≤200 エコーを大幅に超える当プログラム最大の厳密センサス)、完全 gap 表 (j=7: 20点 最終158、j=8: 15点 最終97、j=9: 24点 最終323、j=10: 33点 最終467、j=11: 28点 最終428・全 gap 点で Q_j≥0 を検証・last-gap-possible 222/322/448/603/790 は 0945z 一般キットの出版スキャンと独立エコー一致)、equal 表 (j=7 {323,358,428}、j=8 {467,613,627,705}、j=9 {679,754,785,788,838,957,1026,1043}、j=10 {1315,1365}、j=11 {1331,1374,1431,1460,1528,1531,1534,1563,1652,1676,1767}・全 equal k>60 で engine 検証域 k≤60 では j=7..11 の隣接 exit は決して等しくならない (exit 階段は検証域で真に真 sandwich)、**三値性の破れ (新発見)**: ダブル gap (差3) は j=8 {12,13,14}、j=9 {12,16}、j=10 {14,17}、j=11 {16,18} に実在し、クアドラプル gap (差4) は j=10 {13}、j=11 {14,15} に実在 — K8526/K8527 の『差はちょうど三値』定理 (j=3..6 で手証明済み) は j≥8 には拡張されない (マルチ gap 点はすべて 12..18 の small-k 異常帯に集中・+1 例外ブロックと同じ領域)、全マルチ gap 点は Q2_j≥0 候補集合 {12..(2j−2)} に含まれ逆に候補点の census class はすべて差≥2 (F3 系の機械エコー)、飽和点 (A_j≤0・exit が 1 に固定) は (j=10,k=12)、(j=11,k=12)、(j=11,k=13) の3点のみで法則の前提外として記録、クロス接続: census N7*/N8* (k=12..60) は出版 K8522/K8528 キットの per-k exit と 49+49 完全一致 (独立経路)・出版セグメント dip 例外点 {43,49,60}⊂j=8 gap、{37,40,50,59}⊂j=7 gap、k=60 (j=7) は one-step で K8522 の 60 例外はセグメント第1点 N7* 自点に相当、P1 アンカー: j=7..11 の5閉形式を base k+12 で k=12..60 の245行についてエンジン再アンカー (j=11 閉形式の exit-law キット内での初アンカー)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, class-law, gap-tables, census, exact-arithmetic]
aliases: [exit class law j=7..11, trichotomy break at j>=8, double gaps, quadruple gaps, complete gap tables j=7..11, equal tables j=7..11, exit saturation points, class-law census 5677 points]
relations:
  - type: extends
    target: K8527
    note: "隣接exit クラス法則 (手証明は一般 j) の j=7..11 適用を完了 (同 item の limitations が 1000z レーンに委ねた領分)。機械エコー域を j=3..6/k≤200 から j=7..11/k≤1962 に拡大"
  - type: extends
    target: K8526
    note: "同 item の隣接exit三値センサス (j=3..6) の拡張。ただし三値性そのものは j≥8 で破れることを本 item が確定 (ダブル/クアドラプル gap の実在)"
  - type: depends_on
    target: K8530
    note: "一般 Q_j 閉形式 F1・万能閾値 C(j)=(3j³−7j+10)/2・Q2 帰約 F3 (0945z レーンの手証明)。本キットの census 完結性 (k≤C(j)−1 で全 gap が出尽くす) は F2 閾値に依拠し、Q_j/Q2_j の定義==F1/F3 一致と last-gap-possible 222/322/448/603/790 を独立エコー"
  - type: depends_on
    target: K8529
    note: "j=11 閉形式 (本レーンの検証)。P1 で k=12..60 をエンジン再アンカー"
  - type: depends_on
    target: K8528
    note: "j=8 閉形式と per-k N8* (G5 クロスチェック 49/49)。j=8 マルチ gap {12,13,14} は同 item の +1 連続ブロック {11..15} と同じ small-k 異常帯"
  - type: depends_on
    target: K8522
    note: "j=7 閉形式と per-k N7* (G5 クロスチェック 49/49)。セグメント例外点の gap 分類 ({43,49,60} は j=8 gap・k=60 の j=7 は one-step)"
  - type: related
    target: K8521
    note: "一般 no-tie 補題 (j=9..11 の辞書法則の前提)。j=9 閉形式"
  - type: related
    target: K8523
    note: "j=10 閉形式"
artifacts:
  - path: research/experiments/caps-m4row-exitclass-j711-20270102/scripts/exitclass_j711.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定 + P1 5閉形式の245行エンジンアンカー (base k+12)・G1 有理恒等式 R_{j−1}/R_j=1+Δ_j/(k c_j(k−j)D_{j−1}) (j=7..11・k=12..200)・G2 クラス法則センサス (全決定が厳密整数比較・census 12..C(j)−1・辞書予測==整数差の不一致ゼロ・凍結表 byte-exact: gap/equal/multigap/saturation・δ整数ケースゼロ・マージン≥5e-4)・G3 F1 一致+C(j)+negativity+last-gap-possible スキャン一致+全 gap 点で Q_j≥0・G4 Q2 帰約+候補集合凍結+マルチ gap⊂候補+候補 class≥2・G5 出版レポート xcheck N7*/N8* 49+49+セグメント例外分類・G6 構造発見の凍結 (三値性の破れ・equal>60・飽和3点)・G7 tamper 6/6、166045 チェック PASS・再実行バイト同一 (3回・fresh-cold 含む)・約52秒)"
  - path: research/experiments/caps-m4row-exitclass-j711-20270102/output/exitclass_j711_report.json
    role: data
    note: "記録された実行 (p1_anchor 245行・g2_census per_j: classes/gaps/equals/multigap/sat/min_margin・g3 C/last_gap_possible・g4 candidates・g5 xchecks)"
  - path: research/experiments/caps-m4row-exitclass-j711-20270102/README.md
    role: certificate
    note: "手証明と機械の明示的区別 (クラス法則・F1/F2/F3・no-tie は出版済み手証明の引用で本キットは再証明しない)、完全表の全文、not claimed (k>60 は閉形式モデル拡張・j≥12・マルチ gap 予測則・11×11)"
---

## 主張の分解

**成分1 (クラス法則センサス・厳密・computed).** K8527 の辞書
N_{j−1}*−N_j* = ⌊δ_j⌋+1−[{A_{j−1}}>{δ_j}] (A_j = log R_j/L、
R_j = c_j(k−j)(k−1)^{k−1}/(k^{k−j}D_j(k))) を j=7..11・
k=12..C(j)−1 で検証: 5,677 in-domain 点で不一致ゼロ。
全決定 (exit・⌊δ⌋・{A}> {δ}・飽和) は厳密な bigint 比較で
実行 (float は探索の操舵のみで括弧は厳密再検証)。
C(j)=(3j³−7j+10)/2 は出版手証明閾値 (F2) で、census は
gap 表について完結的 (C(j) 以降 Q_j<0 より gap 不可能)。

**成分2 (三値性の破れ・有限確定・computed).** 差≥3 の
マルチ gap: j=8 {12,13,14} (差3)、j=9 {12,16} (差3)、
j=10 {13 (差4!), 14, 17}、j=11 {14 (差4), 15 (差4), 16, 18}。
K8526/K8527 の『隣接exit差は三値 {0,1,2}』(j=3..6 手証明) は
j≥8 に拡張されない。ただし破れるのは small-k 異常帯
(k=12..18) のみで、全マルチ gap 点は Q2 候補集合
{j=7:[12], j=8:[12..14], j=9:[12..16], j=10:[12..18],
j=11:[12..20]} に含まれ、逆に候補点の class はすべて
差≥2 (F3 の δ≥2 強制の機械エコー)。k>20 では差は
厳密に {0,1,2} (census による有限確定・C(j) 以降は F2 で
gap 自体が不可能)。

**成分3 (完全 gap/equal 表・データ).** gap (差2) 表:
j=7 20点 (最終158)、j=8 15点 (97)、j=9 24点 (323)、
j=10 33点 (467)、j=11 28点 (428)。equal (差0) 表:
上記 alias 参照 (全 k>60)。k≤60 では equal なし —
engine 検証域で j=7..11 の exit 階段は真に真 (.published
の ≤ 階段の強化)。last-gap-possible k = 222/322/448/603/790
は 0945z 出版スキャンと独立一致。

**成分4 (飽和点・データ).** A_j>0 の法則前提は
(j=10, k=12)、(j=11, k=12)、(j=11, k=13) の3点でのみ
失敗 (exit が min{N≥1}=1 に飽和)。記録のみで法則は主張せず。

**成分5 (クロス接続).** census N7*/N8* は出版 K8522/K8528
レポートの per-k exit と 49+49 完全一致 (独立経路: 整数定義
vs エンジン経路)。出版セグメント dip 例外点はすべて
非空セグメント上: {43,49,60}⊂j=8 gap、{37,40,50,59}⊂j=7 gap、
k=60 (j=7) は one-step で例外はセグメント第1点 N7* 自点
(セグメント長1) に相当。

## 限界 (過大主張なし)

- census の完結性は F2 閾値 (出版手証明) と閉形式の正しさに
  条件付き。k>60 の閉形式はモデル拡張 (engine 検証は k≤60)。
- クラス法則・F1/F3 は出版済み手証明の引用 (本 item は再証明
  しない)。j≥12 への外挿は主張しない (j=12 は preregister 済み
  未検証)。
- マルチ gap 点・equal 点を予測する構造則は未解決 (データのみ。
  δ_j→0 の減衰により equal が大 k 現象になることは K8527 成分4
  と整合)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。

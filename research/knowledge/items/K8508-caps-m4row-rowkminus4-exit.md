---
id: K8508
title: "en_scan 最終から4番目の行 (family row k−4) の exit 法則・canonical センサス: 増加鎖表 B0inc4(k) (t_0<t_1<t_2<t_3<t_4 が B≥B0inc4 から全称、k=9..45、上方向 B=200 まで検証、k=13,14 で最小値37)、exit 法則 (鎖域 k≥9・B≥B0inc4 で行 k−4 は N<N4*(k) でちょうど失敗、N4*(k)=min{N: k^{N+k−4}(3k^3+k^2+k+1)≥3(k−4)(k−1)^{N+k−1}} は base-free、K8507 D4' no-tie 手証明とサポート・ncP>0で手証明)、canonical base で exit==N4* が k=9..45 全37件 (k=15..45 は定理実例、k=9..14 は鎖域外の模型的事実: k=12,13,14 は t_4 が行最大、k=9,10,11 は行最大 t_0 を r(N4*) が飛び越える)、count-6 センサス (失敗はちょうど k=24 (dip {47:2}) と k=28 (dip {60:2})、いずれも N=N4*−1 の単一最終ステップ dip で count 2 = r(N4*−1)∈(t_2,t_3)、行 k−3 の失敗集合 {10,17,28} と比較して不同)、K8494 解剖 row k−4 出口との 8/8 クロスチェック (k=28..35、N4*(28)=61 は出版異常 (61,25):3 と同じ N=61)、セグメント [N4*,N3)={k−1:3, k−2:4, k−3:5, k−4:0} (k=15..45、ただし出版 k=17/28 の行 k−3 dip 点 N=27/61 では行 k−3 が3で他行不変、K8505 dip は新セグメント内に位置)、4行出口階段 N4*≤N3≤N2≤NEXP が canonical base で表レベル成立"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, count-law, segments, canonical-census]
aliases: [row k-4 exit law, N4star exit law, B0inc4 chain table, canonical count-6 census, row k-4 segments]
relations:
  - type: depends_on
    target: K8507
    note: "stage-1 チェーン (Lemma D・抽出・t4 base-free・支配 t_4>t_3⟺k≥9・4行階段・D4' no-tie 手証明) を前提。exit 法則の no-tie 成分は K8507 amendment で手証明済み"
  - type: depends_on
    target: K8505
    note: "行 k−3 の枠組み (B0inc 表・exit 法則・canonical センサスの形式) と出版 dip 点 k=17 (N=27)・k=28 (N=61) が新セグメント [N4*,N3) 内に位置することの参照元"
  - type: depends_on
    target: K8500
    note: "canonical base a0(k) 定義と行 k−1/k−2 の族 (E5 セグメント検証で使用)"
  - type: generalizes
    target: K8494
    note: "解剖の行 k−4 側の閉形式化・完了。row k−4 出口が k=28..35 で 8/8 一致 (出版表レベルデータ vs 閉形式の独立経路)。N4*(28)=61 は出版行 k−3 異常 (61,25):3 と N を共有"
  - type: related
    target: K8503
    note: "count ドメイン対比: 行 k−2 count-4 失敗 {6,9,14,18,23}・行 k−3 count-5 失敗 {10,17,28}・行 k−4 count-6 失敗 {24,28}。count-6⟺r(N4*−1)≤t_0(B) で成立域は4次式 h4_k(B)≥0 が支配 (単一交差解析は未解決の次課題)"
  - type: related
    target: K8506
    note: "B3(k) の行 k−4 類似 B4(k) (4次 h4 の単一交差) は次課題。k=24,28 の canonical base が解域外になるかが観測点"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus4-exit-20270102/scripts/rowkminus4_exit.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・G1 B0inc4 表+上方向鎖検証 (k=9..45, B=200)・G2 canonical exit 法則 31/31+count-6 センサス+dip 位置・count 2⟺r∈(t_2,t_3)・G3 小 k 模型的事実 (k=9..14、t_4 行最大か r の飛び越し機械検証)・G4 K8494 解剖 8/8・G5 セグメント (k=15..45、出版 dip 点の例外処理込み)・G6 tamper 6/6、11185 チェック PASS・再実行バイト同一・約5秒)"
  - path: research/experiments/caps-m4row-rowkminus4-exit-20270102/output/rowkminus4_exit_report.json
    role: data
    note: "記録された実行 (status PASS・B0inc4 表・per-k canonical 表・dips {24:{47:2}, 28:{60:2}})"
  - path: research/experiments/caps-m4row-rowkminus4-exit-20270102/README.md
    role: certificate
    note: "手証明 (E2 exit 法則: 鎖+サポート+no-tie+単調比較、E3 の count-6⟺r(N4*−1)≤t_0 同値) と機械範囲の明示的区別。未主張: B0inc4 閉形式・B4(k) 4次単一交差・k≤8 の exit (t_3>t_4 の別レジーム)"
---

## 定理連鎖 (stage-2)

**E1 (増加鎖・B0inc4 表).** 各 k=9..45 に最小 base B0inc4(k) が存在し、
B≥B0inc4(k) で t_0<t_1<t_2<t_3<t_4 が全称 (B=200 まで機械検証)。
表: 129 (k=9), 57, 43, 38, 37 (k=13,14 で最小), 38, ..., 106 (k=45)。
頂段 t_4>t_3 は k≥9 で base-free (K8507 D3')、下段は base 依存
(行 k−3 の B0inc と同機構)。B0inc4(k) の閉形式は未主張。

**E2 (exit 法則・手証明).** 鎖域 (k≥9, B≥B0inc4(k)) で行 k−4 は
N<N4*(k) でちょうど失敗。N4*(k)=min{N: k^{N+k−4}(3k^3+k^2+k+1)≥
3(k−4)(k−1)^{N+k−1}} は base-free。証明: 位置 5..k−1 は ncP=ncS=0 で
s_j=0 (bad に数えない)、nbad(N)=0 ⟺ r(N)≥max_j t_j、鎖より =t_4、
D4' no-tie で最初の交叉が N4*。canonical base (a0(k)−2) では
exit==N4* が k=9..45 全37件: k=15..45 は定理実例 (canonical≥B0inc4)、
k=9..14 は鎖域外の模型的事実 (k=12,13,14 は t_4 が行最大で局所説明、
k=9,10,11 は行最大が t_0 だが r(N4*) が帯全体を飛び越える —
r(N4*)>max_j t_j と r(N4*−1)<t_4 を機械検証)。行 k−3 の k=6 境界
(exit>N3) と違い、行 k−4 に canonical 失敗は k=9..45 にない。

**E3 (count-6 センサス).** canonical base で失敗範囲の count は
k=9..45 でちょうど6、失敗は k=24 (dip {N4*−1=47: 2}) と
k=28 (dip {60: 2}) のみ。いずれも単一最終ステップ dip で count 2 =
r(N4*−1)∈(t_2,t_3)。行 k−3 の失敗集合 {10,17,28} (count 2,3,3) と
比較して失敗集合も dip 深さも不同。count-6⟺r(N4*−1)≤t_0(B) なので
成立域は4次式 h4_k(B)=S_{k−4}(B)−r(N4*−1)P_{k−4}(B)≥0 が支配
(4次の単一交差解析は未解決の次課題、K8503 B1/K8506 B3 類似)。

**E4 (解剖クロスチェック).** 出版 K8494 解剖の row k−4 出口が
k=28..35 で N4* と 8/8 一致 (61,64,67,71,74,78,81,85)。独立経路
(出版エンジン表データ vs 閉形式)。N4*(28)=61 は出版行 k−3 異常
(61,25):3 と同じ N=61 を共有 (行 k−4 出口と行 k−3 dip が同ステップ)。

**E5 (セグメント).** canonical base, k=15..45: [N4*,N3) の失敗集合は
{k−1:3, k−2:4, k−3:5, k−4:0} — ただし出版行 k−3 dip 点 k=17 (N=27)
と k=28 (N=61) では行 k−3 が count 3 (K8505 D5b、新セグメント内に
位置) で他行は不変。[N3,NEXP) では行 k−4 は 0・行 k−1 は 3
(出版セグメントを新行込みで再検証)。4行出口階段
N4*≤N3≤N2≤NEXP が canonical base で表レベル成立。

## 限界 (過大主張なし)

- B0inc4(k) の閉形式は未主張 (表のみ)。
- count-6 ドメイン閾値 B4(k) (4次 h4_k の単一交差) は未解決。
- k≤8 の exit 法則は未主張 (t_3>t_4 の別レジーム、K8507 D3')。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。

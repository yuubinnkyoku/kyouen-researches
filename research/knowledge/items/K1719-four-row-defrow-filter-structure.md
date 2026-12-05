---
id: K1719
title: "4×m・q=8/q=7 の欠損行候補フィルタの行位置非対称は経路条件に完全帰着 — 外周行(row 0/3)は列 0・m−1 が無サーバーで単一経路 P_{m−2} に「3 連続禁止+端点 2 連続禁止」、内周行(row 1/2)は全列被覆で 3 本の mod-3 経路に同一条件、閉形式 A(n,k) が below-μ 全セル・m=8..16×kDef=4..7 の 36 セルのフィルタ生存数を完全再現(494 検査 0 失敗)。μ レベルの葉非対称 14/7.4/4.3 倍の主要因はフィルタ比 13.0/3.75/2.65"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-defrow-filter-structure-20261205/
topics: [geometry, maximal-safe, search-methods, counting]
aliases:
- deficient-row candidate filter reduces to path conditions
- outer rows have unservable corner columns 0 and m-1
- filter survival counts A(m-2,k) and 3-path convolution
- row-position asymmetry mechanism is C_t pair geometry
relations:
- type: resolves
  target: K1718
  note: "K1718 残課題の「行位置非対称性の幾何的原因の解析」と「フィルタ生存数の行非対称の構造解析」を解決。below-μ 追試が記録した filterSurvivors(4/18/2/64/8/0)を閉形式が全て再現し、正の対照の葉非対称比 14.0/7.4/4.3 の主要因がフィルタ段階の比 13.0/3.75/2.65 であることを特定"
- type: depends_on
  target: K1706
  note: "C_t カタログ構造(行 0/3 列対 {t+1,t+2}・行 1/2 列対 {t,t+3})は K1706 T1 と同一構造記述。本項はこれを欠損行フィルタの計数に展開"
- type: related
  target: K0317
  note: "本項の閉形式は C_t カタログに条件付きの全称主張。m≤73 ではカタログが C_t のみ(K0317 8点分類+K1721 7点非存在)のため無条件に適用可。m≥74 では第2 Pell 族がサーバー候補に加わり閉形式は C_t 成分のみとなる"
artifacts:
- path: research/experiments/four-row-defrow-filter-structure-20261205/README.md
  role: proof
  note: "補題の記述・経路帰着・閉形式・36 セル検証表・非対称機構・範囲と限界"
- path: research/experiments/four-row-defrow-filter-structure-20261205/scripts/filter_formula_verify.js
  role: verifier
  note: "閉形式 vs 独立DP vs 経路全列挙 vs 定義直接カタログフィルタの4系統検証(494検査0失敗)"
- path: research/experiments/four-row-defrow-filter-structure-20261205/scripts/row_asym_analysis.js
  role: verifier
  note: "カタログ直接フィルタの行別計数・サービス構造ダンプ"
- path: research/experiments/four-row-defrow-filter-structure-20261205/output/filter_formula_verify.json
  role: data
  note: "全検査結果(36 セル表+below-μ 6 セル再現+正の対照整合)"
status: proved
---

# 欠損行候補フィルタの行位置非対称:経路条件への帰着と閉形式計数

## 主張

1. **サービス構造補題(C_t カタログ・全称)**:円 C_t(t=0..m−4、row 0/3 列対
   {t+1,t+2}・row 1/2 列対 {t,t+3})において、外周行 d∈{0,3} のセル (d,x) は
   円 C_{x−2},C_{x−1} のみが通り**列 0 と m−1 はどのカタログ円にも乗らない**。
   内周行 d∈{1,2} のセル (d,x) は円 C_x(x≤m−4)・C_{x−3}(x≥3) が通り
   **全列が被覆される**。欠損行の空き集合 E_d が候補フィルタ
   (各空き x に |C∩E_d|={x} のサービ円)を通る必要十分条件は、各 x∈E_d が
   範囲内のサービス相手(外周=隣接 x±1・内周=距離3 の x±3)を E_d の外に持つこと。

2. **経路帰着**:外周行は単一経路 P_{m−2}(頂点 1..m−2)上の「3 連続なし・
   頂点 1/m−2 を含む 2 連続なし」条件に、内周行は mod 3 剰余類の 3 本の経路
   (長さ n_r=⌊(m−1−r)/3⌋+1)上の同一条件に、それぞれ完全帰着する。
   従って任意の極大安全配置で外周欠損行の角 2 セル (d,0),(d,m−1) は石である。

3. **閉形式**:A(n,k):=「n 頂点経路の k 元部分集合で 3 連続なし・端点を含む
   2 連続なし」の個数は k の {1,2}-合成 p=(p_1..p_j)について
   A(n,k)=Σ_p[C(n−k+1,j)−[p_1=2]C(n−k,j−1)−[p_j=2]C(n−k,j−1)
   +[p_1=2=p_j](j=1?[n=k]:C(n−k−1,j−2))]。
   外周行のフィルタ生存数は A(m−2,kDef)、内周行は
   Σ_{k0+k1+k2=kDef}A(n_0,k0)A(n_1,k1)A(n_2,k2)。

4. **検証(494 検査 0 失敗)**:閉形式・独立 DP・経路全列挙(n≤22)の 3 系統が
   A(n,k) 全域で一致し、定義直接カタログフィルタが m=8..16×kDef=4..7 の
   **36 セル全て**で閉形式予測と一致。K1718 below-μ 記録の filterSurvivors
   (m=8 |E|=8: 4・m=9 |E|=11: 18・|E|=12: 2・m=10 |E|=14: 64・|E|=15: 8・
   |E|=16: 0)を閉形式が全て再現。

5. **非対称の機構**:μ レベル(kDef=4)正の対照の葉非対称比
   (m=8: 112/8=14.0・m=9: 749/101=7.4・m=10: 2592/608=4.3)の主要因は
   フィルタ生存比(m=8: 13/1=13.0・m=9: 30/8=3.75・m=10: 69/26=2.65)で、
   すなわち「1 本の長い経路 vs 3 本の短い経路(積で緩和)」という C_t 円の
   行内セル配置(隣接対 vs 距離3対)と端被覆(外周は列 0/m−1 が無サーバー)の
   帰結。残差(完了段階で内周生存 E_d が外周の 1.6〜2.0 倍のフル行完了を持つ)
   の機構は未解析(観察として記録)。

## 範囲と限界

- 補題・閉形式は C_t カタログに条件付きの全称主張。q=8・q=7 とも m≤73 では
  カタログが C_t のみ(K0317 の 8 点完全分類+K1721 の 7 点非存在)のため
  無条件に適用できる。m≥74 では第2 Pell 族がサーバー候補に加わり、
  閉形式は C_t 成分のみの値となる(本項では m≥74 のフィルタ計数は未実施)。
- 完了段階の増幅機構は未解析。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。

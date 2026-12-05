---
id: K1721
title: "4×m 盤に 7 点円(接線円)は m≤50001 で存在しない(有限完全判定)— K0317 の 8 点完全分類と合成して q7 カタログ=C_t が m≤73 の全範囲で確定し K1706 T1 の機械検証範囲を m≤16 から拡張。ただし m≥74 では K0317 第2 Pell 族(8 点)がカタログに加わり T1 の全称読みは偽で、K1706 定理の m≥74 部分は未解決に戻る"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-defrow-filter-structure-20261205/
topics: [geometry, rectangles, verification]
aliases:
- no seven-point circles on 4xm for m<=50001
- q7 catalog is exactly C_t for all m<=73
- K1706 T1 holds for m<=73 and fails for m>=74
relations:
- type: extends
  target: K1706
  note: "K1706 T1(q7 カタログ円はすべて C_t 型)の機械検証範囲を m=7..16 から m≤73 へ拡張(8 点は K0317・7 点は本項)。同時に T1 の全称読みは m≥74 で偽(K0317 第2族は 8 点円)であることを特定し、K1706 に修正を反映"
- type: depends_on
  target: K0317
  note: "8 点円の完全分類(m≤2000001 で C8(m)=[m−3]₊+2[m−73]₊+2[m−2773]₊+…)により m≤73 の 8 点円は C_t 型のみ。本項は 7 点円の非存在を加えてカタログを閉じる。本項の w-パラメータ化探索(w≤50000・8点3型)は K0317 の第2・第3族の独立再発見(第二ホスト)であり新規主張ではない"
- type: related
  target: K1689
  note: "本項のペア全列挙カタログ検証(m=73..80)は K1689 の国勢調査(m=74..200)と整合(74≤m<2774 で C8(m)=(m−3)+2(m−73))"
artifacts:
- path: research/experiments/four-row-defrow-filter-structure-20261205/README.md
  role: proof
  note: "w-パラメータ化・接線ケース拡張・探索結果・q7 カタログ合成・範囲と限界"
- path: research/experiments/four-row-defrow-filter-structure-20261205/scripts/catalog_universal.js
  role: verifier
  note: "w-パラメータ化全探索(8点+接線・w≤50000・12.5秒)。接線解 0・8点解は C_t と (35,51,63,73) と (1331,1935,2391,2773) のみ"
- path: research/experiments/four-row-defrow-filter-structure-20261205/scripts/catalog_pair_enum.js
  role: verifier
  note: "ペア全列挙(row-0弦×row-1弦・整数零空間)によるカタログ直接検証。m=73:70(全C_t)・m=74:73(71+2)・m=75:76・m=76:79・m=80:91"
- path: research/experiments/four-row-defrow-filter-structure-20261205/output/catalog_universal.json
  role: data
  note: "全探索結果(3 解・接線 0)"
- path: research/experiments/four-row-defrow-filter-structure-20261205/output/catalog_pair_enum.json
  role: data
  note: "m=8..80 のカタログ検証結果"
status: computed
---

# 7 点円の非存在(m≤50001)と q7 カタログの m≤73 完全確定

## 主張

1. **7 点円非存在(有限完全判定)**:4×m 盤上の 7 点円は「4 行のうち 3 行に
   2 点ずつ・1 行に接線 1 点」という形に限る(円は水平線と最大 2 点で交わる)。
   8 点円の w-パラメータ化(列対の和 σ、偏差 w_y=σ−2a_y>0。Vieta により
   各行の列和は σ で一致し w_y²+4y² は y について線形)を接線ケース
   (w_y=0 を許す)まで拡張し、w_max≤50000 の全整数解を完全探索した結果、
   **接線解は 0 件**。7 点円の最小盤幅は w_max+1 だから、
   **m≤50001 の 4×m 盤に 7 点円は存在しない**(有限計算による事実)。

2. **q7 カタログの m≤73 完全確定**:q7 の違反カタログは ≥7 点の円。
   - 8 点円:K0317 の完全分類(弦長 200 万まで)により m≤73 では C_t 型のみ。
   - 7 点円:本項により m≤50001(⊇m≤73)で非存在。
   - 9 点以上:4 行×最大 2 点=8 が初等上界。
   よって **q7 カタログ=C_t(m−3 個)が m≤73 の全範囲で確定**。
   K1706 が T1 として機械検証していた範囲は m=7..16 だった。

3. **T1 の全称読みの反例と K1706 定理の範囲**:m≥74 では K0317 第2 Pell 族
   (弦 (35,51,63,73)・8 点)がカタログに加わるため、「q7 カタログ円はすべて
   C_t 型」という全称命題は偽。K1706 の定理(m≥12 で H 不変極大安全配置は
   壁のみ)の証明は T1 を全称的前提として使うため、**12≤m≤73 では証明は
   健全(本項+K0317 で T1 が確定)、m≥74 では前提が崩れ未解決に戻る**。
   この修正は K1706 本文に反映済み。m≥74 での H 不変セクターの再解析は
   残課題(第2族は各 m−73 個・行あたり 2 点のため K1689 型の IE 評価が
   適用可能な見込み)。

4. **独立再発見の開示**:本項の探索は K0317(2026-10-14/15 出版)より後の
   独立実装だが、結果(第2族 (35,51,63,73) が m=74 で初参加・第3族
   (1331,1935,2391,2773) が m=2774 で初参加)は K0317 の既知結果と完全に
   一致する。よって 8 点円に関する限り本項は新規主張ではなく第二ホスト
   交差検証である。ペア全列挙による m=73..80 のカタログ検証
   (m=73: 70 全 C_t・m=74: 73=71+2・m=75: 76・m=76: 79・m=80: 91)は
   K1689 の国勢調査(m=74..200)と整合する。7 点円非存在は K0317 が扱って
   いない範囲の新規有限事実である。

## 範囲と限界

- 7 点円非存在は w_max≤50000(m≤50001)の有限完全計算による事実で、
  全称主張ではない(一般証明は残課題。接線ケースは全 w 同一パリティを
  強制するため、w 全体を 2 で割った縮小系での非解証明が有望路線)。
- q7 カタログの m≤73 確定は K0317 の 8 点分類(弦長 200 万までの有限完全
  分類)に依存する。K0317 自身が明記する通り 2000002 列以上の新型不存在は
  主張しないが、m≤73 の議論には影響しない。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。

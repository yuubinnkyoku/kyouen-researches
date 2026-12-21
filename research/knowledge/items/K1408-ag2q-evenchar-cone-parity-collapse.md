---
id: K1408
title: "AG(2,q) s=2 偶数標数 (q=4,8) の錐決定性 — パリティ崩壊 G(S)=|S| mod 2・全12キー純粋・縮退 k 衝突 0・板全体極大 cap 全て偶数サイズ (有限) + 終端偶数サイズ⇒G=|S| mod 2 補題 (全称証明)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- even-characteristic cone determinacy for AG(2,q) s=2 at q=4 and q=8 (GF(4), GF(8))
- parity collapse: G(S)=|S| mod 2 for all cone positions when all terminal positions have even size (universal lemma)
- all 12 determinacy keys pure at q=4,8; K3 collapse remains odd-characteristic-specific (q=13 only)
- board-wide complete cap census AG(2,4)=1793 and AG(2,8)=9,136,801 with all maximal caps even-sized
relations:
- type: related
  target: K1407
  note: K1407 の決定性キー族プログラムを偶数標数へ拡張。K3 崩壊は q=13 (奇数) 固有で q=4,8 でも K3 純粋・縮退 k 衝突 0。奇数 q での G=(minM−k) mod 2 則違反 7/30/4365 (q=5/7/9) に対し q=4,8 では違反 0。
- type: related
  target: K1405
  note: sechist 閉公式 (hist[2]=C(k,2), hist[1]=k(q+1)−2C(k,2)) の全標数拡張。q=4,8 も含む全 q で直線掃引と一致 (二重計数による全称証明つき)。
- type: related
  target: K1404
  note: refined key (k,M,profile) の枠組みを偶数標数で検査し全キー純粋。
- type: related
  target: K1406
  note: AG(2,q) スペクトラム系列の偶数標数側の埋め。cone_size q4=16・q8=5564・max_g=1。
- type: related
  target: K1402
  note: AG(2,8) s=2 の板全体 cap 総数 9,136,801 が出版 K1300 センサスと正確一致 (較正アンカー)。
- type: related
  target: K1298
  note: 縮退群の G は単一Mパリティ則 (t−k) mod 2 と q=4,8 でも整合。
artifacts:
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/DECLARATION.md
  role: certificate
  note: 事前登録宣言 (publish-then-execute・宣言 ce6c6b00・HEAD pin babe9e73)
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/out/fresh_run.log
  role: certificate
  note: 宣言後 fresh 実行・verify_even.py 50 ゲート全 PASS
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/scripts/cone_keys_even.c
  role: source
  note: 出版 K1407 cone_keys13.c への偶数体四則 (GF(4)/GF(8)) と HBITS ヘッドルームのみ追加 (奇数 q 出力全 field 不変で較正)
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/scripts/py_cone_even.py
  role: source
  note: 独立第2実装 (from scratch・profile は終端超集合の直接部分集合計数)
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/scripts/boardwide_caps.py
  role: source
  note: 板全体 cap 完全列挙 (AG(2,4), AG(2,8))
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/out/cq8.json
  role: data
  note: q=8 cone 5564 位置の全12キー分類・positions_by_k_g・縮退群表
- path: research/experiments/ag2q-evenchar-cone-determinacy-20261129/out/boardwide_q8.json
  role: data
  note: AG(2,8) 板全体 cap 9,136,801・極大 {6:959616, 8:20160, 10:12544}
scope: AG(2,4) (GF(4))・AG(2,8) (GF(8)) の s=2 キャップゲーム錐 (F={0,1,q}) 全位置および板全体の有限全計算による主張。補題 (終端全偶数サイズ⇒G=|S| mod 2) は全称。「全偶数 q で極大 cap が偶数サイズ」は未証明の予想。
evidence: publish-then-execute (宣言 ce6c6b00・事前登録値と fresh 実行が完全一致・verify_even.py 50 ゲート PASS)。C engine は出版 K1407 engine に偶数体四則のみ追加し奇数 q=5,7,9 出力が出版 kit と全 field 一致で較正。py 独立第2実装が q=4,5,7,8,9 の全比較 field で C と一致。F2 三角形 (q4 {0,2,8}・q8 {0,3,24}) で錐不変。fail-closed (brute/div/missing/parity/sechist 全 0)。板全体 AG(2,8) 総数は出版 K1300 センサスと正確一致。
---

# 偶数標数の錐決定性とパリティ崩壊 (q=4,8 有限全計算 + 全称補題)

## 主張

1. **錐規模**: cone (F={0,1,q}) は q=4 で 16 位置・q=8 で 5,564 位置。
   錐内極大 cap サイズ別個数は q4 {4:1, 6:2}・q8 {6:510, 8:30, 10:40}
   (**全て偶数サイズ**)。
2. **パリティ崩壊 (有限)**: 全錐位置で **G(S)=|S| mod 2** (max_g=1・
   positions_by_k_g は各 k で単一値: q4 3:{1:1} 4:{0:7} 5:{1:6} 6:{0:2}、
   q8 3:{1:1} 4:{0:43} 5:{1:570} 6:{0:2210} 7:{1:1550} 8:{0:870} 9:{1:280} 10:{0:40})。
3. **全称補題 (証明つき)**: 位置グラフが well-founded・各着手がサイズを
   ちょうど1増やす・全終端位置が偶数サイズのとき、全位置で
   G(S)=|S| mod 2 (maxG≤1)。証明: 終端で G=0。帰納段で全子は一様値
   v=(|S|+1) mod 2 を持ち、mex{v} は v=0 なら 1・v=1 なら 0。■
   q=4,8 では有限全列挙で終端全偶数が確認済みなので補題が適用され、
   実測と完全一致。奇数 q では極大サイズに奇数が混在 (q5 {5,6}・q9 {6..10})
   ので補題は適用できず、実際 G は k 以外にも依存する
   (G=(minM−k) mod 2 則違反 q5: 7/57・q7: 30/993・q9: 4365/21353・
   q4,8: **0**)。
4. **全12キー純粋** (kM・E・F・G・H・I・J・K1・K2・K3・K4・K5 の混合
   クラス・混合位置 0・mixed_signatures 空)。K3 (子profileのみ) は
   q=4,8 でも純粋で、**K3 崩壊は引き続き q=13 (奇数標数) 固有**。
5. **縮退配置 (全子同一profile) の k 衝突 0**: q4 1群 (profile {6:1},
   nc=2, k=4, G=0, 6位置)・q8 5群 ({6:3,8:1,10:1} nc24 k4 G0×1・
   {8:1} nc2 k6 G0×300・{10:1} nc2 k8 G0×840・{10:1} nc3 k7 G1×1400・
   {10:1} nc4 k6 G0×1400)。各 (profile,nc) 群は単一 k。縮退群の G は
   K1298 単一Mパリティ (t−k) mod 2 と整合。
6. **板全体の cap 完全列挙**: AG(2,4) 1,793 cap・極大 {4:120, 6:48}・
   AG(2,8) **9,136,801 cap** (出版 K1300 センサスと正確一致=較正アンカー)・
   極大 {6:959616, 8:20160, 10:12544}。**両者とも全極大 cap が偶数サイズ**
   (有限確認。「全偶数 q で極大 cap が偶数サイズ」は未証明の予想)。
7. **sechist 閉公式の全標数拡張**: hist[2]=C(k,2)・hist[1]=k(q+1)−2C(k,2)
   が q=4..9 の直線掃引と完全一致。二重計数による全称証明
   (cap は全直線と高々2点で交わる・各点対はちょうど1本の 2-secant・
   点-直線入位 k(q+1)) つきで、K1407 の強化形 (sechist は k 単独の関数)
   を偶数標数を含む全標数に拡張。

## 注意

- q=4,8 の数値は有限全計算の確定結果。偶数 q への一般外挿
  (特に「全偶数 q で極大 cap 偶数サイズ」⇒「全偶数 q の錐で
  G=|S| mod 2」) は**予想**として記録する。次課題: 一般偶数 q での
  極大 cap サイズのパリティの証明 (設計パリティ・K1400 系との接続が候補)。
- GF(8) の符号化 (既約多項式 x³+x+1) は GF(8) 同型類の選択であり、
  ゲーム統計は AGL(2,8) 同型で不変 (F2 三角形検証でも確認)。
- 標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。

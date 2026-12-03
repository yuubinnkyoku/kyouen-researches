---
id: K1469
title: "単項式超楕円 M_d の conic 6-subset 完全国勢調査 (q≤32 EXHAUSTIVE): 補題CN (conic+nucleus 三区分)・定理CN3 (新ファミリー d=q−2・M_{q−2}=conic XY+Z²∪nucleus P(0)・全 h で hyperoval)・命題M (τ-ミラー国勢不変)・q=32 で sporadic conic 6-subset 大量発見 (d=4/8: 46128・d=6: 49569) [PROVEN (CN/CN3/M) + EXHAUSTIVE q≤32]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題CN: hyperoval が M=C∪{n} (非退化 conic C とその nucleus n) の形のとき、任意の hexagon S⊆M について (0) S∖{n}⊆C の pentagon 点は nucleus n (K1454 定理P) で n は常に 6 pentagon 点の 1 点、(i) 6 点完全一致 (at n) ⟺ n∉S (逆方向は Bézout: conic D⊇S で n∈S なら |D∩C|≥5 → D=C だが n∉C で矛盾)、(ii) n∈S なら pentagon 6 点相異なり (K1455 定理D6c) ちょうど1点が n、(iii) 崩壊 hexagon は C(q+1,6) 個。K1468 定理CT6 の証明骨格の一般化。"
- "[PROVEN・全称] 定理CN3: d=q−2=2^h−2 に対し t^{q−2}=t^{-1} (t≠0) で P(t)=(t^{-1},t,1) は XY+Z²=t^{-1}t+1=0 を満たし、N=(0,1,0)・INF=(1,0,0) も満たす ((q−1)+2=q+1 点 = conic 全点)。polar [[0,1,0],[1,0,0],[0,0,0]] の核は (0,0,1)=P(0) で P(0)∉C。ゆえに M_{q−2}=C∪{P(0)} (conic+nucleus) で**全 h において hyperoval** (古典: conic+nucleus、nucleus を通る直線は全て接線)。補題CN より d=q−2 にも K1468 型三区分が成立 (P(0) は常に pentagon 点・崩壊 ⟺ P(0)∉S・計数 C(q+1,6))。**q−2 は 2 のべきでないため K1458/K1459 の妥当性表に載っていなかった新行**。d∈{2,2^{h−1},q−2} の 3 ファミリーは座標置換 (x,y,z) の τ-軌道で互いに双対 (conic XZ+Y²/X²+YZ/XY+Z²・nucleus N/INF/P(0))。"
- "[PROVEN・全称] 命題M: τ(x,y,z)=(y,x,z) は M_{2^i}→M_{2^{h−i}} を conic に送る collineation なので、conic 6-subset 国勢調査 (k-ヒストグラム・総数) は d↦2^h/d で不変。q=32 の d=4 と d=8 で厳密一致 ({6:21824, 7:992, 8:620}・総 46128) として確認。"
- "[EXHAUSTIVE q≤32] 国勢調査: M_d の全 5-subset (5-arc・一意 conic) を fit して k=|C∩M_d|≥6 を数える (6-arc は2つの conic 上に載れないため総数=ΣC(k,6))。**CN 行** (単一 conic k=q+1・総 C(q+1,6)): q=8 d{2,4,6}=84・q=16 d{2,8,14}=12376・q=32 d{2,16,30}=1107568 (d=6@q8・d=14@q16・d=30@q32 が d=q−2 行)。**sporadic 行** (新発見・CN ファミリー外の d に大量の conic 6-subset が存在): q=32 d=4 と d=8 (τ-ミラー一致): 23436 conic (k=6:21824・7:992・8:620)・総 46128、q=32 d=6 (Segre h=5): 18321 conic (k=6:16368・7:1023・8:930)・総 49569。K1458 標本からの「sporadic なし」外挿を否定。D6c によりこれらは退化 hexagon (6 pentagon 一致) の正確な計数でもある (hexagon は 6-arc・arc 検証は全 (q,d) で完全実施)。"
- "[PROVEN (視察) + EXHAUSTIVE] conic 交点の上界: a1≠0 の conic では F(P(t)) は t の次数≤2d の多項式なので |C∩{P(t)}|≤2d・|C∩M_d|≤2d+2。(32,4)/(32,8) の k=8=2d の conic が有限点部分の上界を飽和。sporadic 家族の閉形式理論は開放 (23436/18321 conic の構造記述)。"
- "[EXHAUSTIVE (相互検証)] D6c 崩壊クロスチェック: pentagon 機構 (対角線ルート) の直接列挙で q=8 d{2,4,6}=84 各・q=16 d{2,8,14}=12376 各が国勢総数と厳密一致 (d=14 は新 CN 行・独立 conic-nucleus ルートでも 12376)。q=32 の sporadic 総数は D6c 経由で導出 (1.3M hexagon の直接 pentagon 列挙は未実施・開示)。"
relations:
- type: extends
  target: K1468
  note: K1468 定理CT6 の三区分を補題CN として一般化し、d=q−2 ファミリー (定理CN3) を追加。K1468 の残務「d∉{2,2^{h−1}} の sporadic conic 6-subset は未分類」に q≤32 の完全な回答を与え (CN 行 + sporadic 行の正確な計数)、K1458 標本からの外挿を修正。
- type: extends
  target: K1458
  note: N5b の 6-arc/det6 観察の退化行の計数理論。妥当性表 (2^i と d=6 のみ) に d=q−2 行 (全 h で hyperoval) が抜けていたことを指摘し補完。
- type: depends_on
  target: K1455
  note: 定理D6c (6-arc の pentagon 崩壊 ⟺ conic 内接) が国勢調査と退化 hexagon 計数の等価の核。
- type: depends_on
  target: K1454
  note: 定理P (5-arc の pentagon = C(S) の nucleus) により CN 行の崩壊点 = nucleus が従う。
- type: related
  target: K1459
  note: 定理V (2^i の hyperoval 条件 gcd(i,h)=1) の外側の d=q−2 が全 h で hyperoval であることを発見 (conic+nucleus 表示による証明)。q=64 で有効な 2^i が d∈{2,32} のみ (gcd(i,6)=1 は i∈{1,5}) であることと整合 (国勢も CN 行のみ)。
- type: extended_by
  target: K1472
  note: '残務「sporadic の閉形式理論」に回答: (32,4) の k=8 家族はアフィン 3-flat (定理F・155 部分空間×4 coset=620)、全 bin の軌道構造を系DIV31 で確定 (704/32/20・528/33/30 の自由 31 軌道)。d=6 (Segre) の k=8 は未分類のまま残る。上界 |C∩M_d|≤2d+2 の視察は命題V として厳密化。'
artifacts:
- path: research/experiments/ag2q-conic-6subset-census-monomial-20261130/PROOF.md
  role: proof
  note: 補題CN・定理CN3・命題M の証明、国勢表 (q≤32 全行)、上界の視察、開発バグ 4 件の開示、限界 (q=128 未実施・sporadic の閉形式は開放)
- path: research/experiments/ag2q-conic-6subset-census-monomial-20261130/probe_k1469.py
  role: verification
  note: 主実装 (対角線 pentagon 機構・第一既約多項式 log/exp 表・完全国勢)。6 checks PASS・2 走 byte 同一 (out sha256 fb96528f…)。約 62s。
- path: research/experiments/ag2q-conic-6subset-census-monomial-20261130/verify_k1469.py
  role: verification
  note: 独立実装 (実行時探索の第二原始既約多項式・carryless shift-XOR・Fermat 逆元・bottom-up pivot kernel・pentagon は純 conic-nucleus ルート)。q=32 の sporadic 数値 (46128/{6:21824,7:992,8:620}・49569/{6:16368,7:1023,8:930}) を含む全国勢を再現。4 checks ALL_OK・2 走 byte 同一 (out sha256 fb335e6c…)。約 163s。
- path: research/experiments/ag2q-conic-6subset-census-monomial-20261130/out/probe_k1469.json
  role: output
  note: probe 実行ログ (C1-C3 完全国勢・C4 arc 検証・C5 D6c クロスチェック・C6 q=64 標本)
- path: research/experiments/ag2q-conic-6subset-census-monomial-20261130/out/verify_k1469.json
  role: output
  note: verify 実行ログ (V1/V2 第二 modulus 国勢・V3 conic-nucleus ルート崩壊・V4 q=32 全国勢再現)
- path: research/log/2026-11-30-k1469-conic-6subset-census-monomial.md
  role: completion
  note: 経緯 (「sporadic なし」の誤予想が整数加算バグの修正で反例として発見に転じた経過)・検証・レジューム
scope: 'PG(2,q) 標数2・q=2^h。補題CN・定理CN3・命題M は全称 (手証明: Bézout・D6c・定理P・conic+nucleus)。国勢調査は EXHAUSTIVE q≤32 (CN 行の conic 同定・sporadic 行の正確な計数)・q=64 は標本 (有効 d∈{2,32} のみで CN 行のみ)。q=128 は未実施 (開放)。q=32 sporadic 総数の退化 hexagon 解釈は D6c 経由 (直接 pentagon 列挙は未実施)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。'
---

# K1469: M_d の conic 6-subset 国勢調査

## 主張

1. **補題CN**: M=C∪{n} (conic+nucleus) なら K1468 型三区分が成立
   (n は常に pentagon 点・崩壊 ⟺ n∉S・計数 C(q+1,6))。
2. **定理CN3 (新ファミリー)**: d=q−2 で M_{q−2}=conic XY+Z²∪nucleus
   P(0)、全 h で hyperoval。d∈{2,2^{h−1},q−2} の 3 ファミリーが
   conic+nucleus 型の τ-軌道。
3. **命題M**: 国勢は τ-ミラー d↦2^h/d で不変 (q=32 d=4/8 厳密一致)。
4. **sporadic 発見 (EXHAUSTIVE q=32)**: d=4/8 は 23436 conic
   ({6:21824,7:992,8:620})・総 46128、d=6 (Segre) は 18321 conic・
   総 49569 の conic 6-subset (=D6c により退化 hexagon)。
5. **上界**: |C∩M_d|≤2d+2 (F(P(t)) の次数≤2d)。(32,4) の k=8=2d が飽和。

## 検証

probe 6/6 (完全国勢 q=8/16/32 全有効行・arc 検証・D6c クロスチェック
84/12376 厳密一致・q=64 標本)。verify 4/4 (第二原始既約多項式・
conic-nucleus ルート・sporadic 数値含む全国勢再現)。両方 2 走 byte
同一。詳細は PROOF.md。

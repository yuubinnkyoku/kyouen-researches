---
id: K1468
title: "d=2^{h−1} の単項式超楕円 M_d の hexagon 完全分類 (char 2): 定理CT6 (崩壊三区分・INF は常に pentagon 点・崩壊数 C(q+1,6))・補題BS (big sections・d∈{2,2^{h−1}} のみ conic 大切片)・q=4 境界 [PROVEN・全称 + EXHAUSTIVE q≤16]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題BS (big sections): F(X,Y,Z)=a1X²+a2Y²+a3Z²+a4XY+a5XZ+a6YZ に対し F(P(t))=a1t^{2d}+a4t^{d+1}+a5t^d+a2t²+a6t+a3。指数関数 t^e (e=0..q−2) の GF(q) 上の一次独立性と t^{2^h}=t より: {P(t)}∪{N} が conic 上にある ⟺ d=2^{h−1} (conic X²+YZ・nucleus INF・h≥3 で一意)、{P(t)}∪{INF} が conic 上にある ⟺ d=2 (conic XZ+Y²・nucleus N)、その他の有効 d=2^i では {P(t)}∪{N} も {P(t)}∪{INF} も conic 上に載らない (kernel 0)。非退化 conic は q+1 点しかもたないため q+2 点の hyperoval 全体は如何なる conic 上にも載らない (q+2 点系の kernel は常に 0・h=3..7 の有効 d 全グリッドで機械確認)。h=2 (q=4) では基底系 kernel は2次元 {X²+YZ, XZ+Y²} で F(N)=0 が前者を F(INF)=0 が後者を選ぶ。"
- "[PROVEN・全称] 定理CT6(0): d=2^{h−1}・C: X²+YZ=0 (C∩M_d={P(t)}∪{N}・nucleus INF・C は既約 (退化 conic は nucleus を含むが INF∉C))。任意の hexagon S⊆M_d について S∖{INF}⊆C なので 5-subset S∖{INF} の pentagon 点は C の nucleus = INF。すなわち INF は M_{2^{h−1}} の任意の hexagon の 6 pentagon 点のうち常に1点を占める。"
- "[PROVEN・全称] 定理CT6(i)(iii): S が conic 内接 ⟺ INF∉S。INF∉S なら S⊆C∩M_d で全6 pentagon 点が INF に一致。逆に INF∈S で 6 点一致すれば K1455 定理D6c により S はある conic D 上 (S は 6-arc)。D≠C なら Bézout (既約2次曲線同士は代数閉包上交点≤4・line pair は各直線 C と≤2 点で≤4) に対し D∩C⊇S∖{INF} は5点で矛盾。D=C は INF∈C と矛盾。よって崩壊 hexagon はちょうど INF-free の C(q+1,6) 個 (q=8: 84・q=16: 12376・完全列挙で厳密一致)、INF 含有は C(q+1,5) 個 (126/6188 一致)。"
- "[PROVEN・全称 (D6c)+EXHAUSTIVE(det6)] 定理CT6(ii): INF∈S のとき S は如何なる conic 上にも載らず (上記 Bézout 議論)、6 pentagon 点は相異なり (D6c)、ちょうど1点が INF。pentagon 集合の 6×6 Veronese 行列式 det6≠0 と hexagon 自身の非 conic 性は q=8 (210)/q=16 (18564) 完全列挙・q≤128 標本で機械確認 (det6≠0 の全称証明は未主張・K1458 残務 (a) の det6 閉形式に直結)。構造: {5有限+INF} の pentagon 集合は {U, 5個のWi}、{4有限+INF+N} は {INF, Wi, 4個のWn} (K1464 定理PM 型)。q=8 の全 type 国勢調査: INF 含有 126 hexagon 全てが multiset {INF,W,W,W,W,W}。"
- "[PROVEN・全称] ミラー (d=2): τ(x,y,z)=(y,x,z) は collineation で τ(M_2)=M_{2^{h−1}}・τ(INF)=N・τ(XZ+Y²)=YZ+X²。pentagon 共変性により三区分がそのまま輸送され、M_2 (PG(2,2^h)) では N が常に 6 pentagon 点の1点で、6 点一致 (at N) ⟺ N∉S、崩壊数は同じく C(q+1,6) (q=8/16 で d=2 完全列挙により確認)。h=2 では d=2=2^{h−1} で両者の主張が同一 hyperoval 上に両立 ({P}∪{N}⊂X²+YZ と {P}∪{INF}⊂XZ+Y²)。"
- "[PROVEN・全称+EXHAUSTIVE] q=4 境界: M_2 は q+2=6 点なので hexagon は全体の1つのみ。pentagon 集合は {INF, N, 4個のWn型} で全点相異なり (conic は q+1=5 点しかもたず hexagon は非内接 → D6c)。崩壊数 C(5,6)=0 と整合。"
relations:
- type: extends
  target: K1464
  note: 定理CT (d=2^{h−1} の {P(t)}∪{N} 内 hexagon の一致) を M_d の全 6-subset 型 ({6有限}, {5有限+N}, {5有限+INF}, {4有限+INF+N}) に拡張し完全分類。K1464 残務「定理CT の残り hexagon 型」を閉鎖。INF が常に pentagon 点である新観察。
- type: depends_on
  target: K1455
  note: 定理D6c (6-arc の 2 pentagon 点一致 ⟺ conic 内接) が (i) の対偶と (ii) の相異なり性の証明に不可欠。
- type: depends_on
  target: K1454
  note: 定理P (5-arc の pentagon 点 = C(S) の nucleus) により conic 切片 {P(t)}∪{N} 内 5-subset の pentagon = INF が従う (観察(0))。
- type: related
  target: K1458
  note: K1458 N5b の pentagon_coincident 退化行の完全な特徴づけ (d=2^{h−1} では INF∈S 以外の全 hexagon が崩壊)。INF 含有 hexagon の det6≠0 は EXHAUSTIVE q≤16 の機械確認に留まり、全称証明は K1458 残務 (a) (det6 閉形式) に接続。
- type: related
  target: K1459
  note: 補題BS は K1459 定理V の hyperoval 条件 (gcd(i,h)=1) の中で d∈{2,2^{h−1}} のみが conic 大切片をもつことを係数比較で確定。他の有効 d の {P(t)} 部は如何なる非零 conic 上にも載らない。
- type: extended_by
  target: K1469
  note: '補題CN として三区分の証明骨格が conic+nucleus 型一般に一般化され、新ファミリー d=q−2 (conic XY+Z²∪nucleus P(0)・全 h で hyperoval) が追加。残務「d∉{2,2^{h−1}} の sporadic conic 6-subset」に q≤32 完全国勢で回答 (q=32 d=4/8: 46128・d=6: 49569 が存在)。'
artifacts:
- path: research/experiments/ag2q-conic-trace-hexagon-classification-20261130/PROOF.md
  role: proof
  note: 補題BS・定理CT6・q=4 境界の証明、検証摘要、開発バグ 3 件の開示、限界 (det6≠0 の全称証明は未主張)
- path: research/experiments/ag2q-conic-trace-hexagon-classification-20261130/probe_k1468.py
  role: verification
  note: '主実装 (幾何 pentagon 機構: 対角点→δ線→共有点、第一既約多項式 log/exp 表)。8 checks PASS・2 走 byte 同一 (out sha256 7cb2c612…)。約 7s。'
- path: research/experiments/ag2q-conic-trace-hexagon-classification-20261130/verify_k1468.py
  role: verification
  note: 独立実装 (carryless shift-XOR 演算・Fermat 逆元・実行時探索の第二原始既約多項式 (GF(4) は x²+x+1 のみ・開示)・pentagon は純粋に conic-nucleus 機構 (Veronese RREF + polar kernel) で対角線不使用・bottom-up pivot 行列式)。4 checks ALL_OK・2 走 byte 同一 (out sha256 7c160e29…)。約 21s。
- path: research/experiments/ag2q-conic-trace-hexagon-classification-20261130/out/probe_k1468.json
  role: output
  note: probe 実行ログ (S1 conic 切片 h=3..7 両 d、S2 補題BS 全グリッド、N0 q=4 境界、N1 q=8 d=4 完全 210 + type 国勢調査、N2 q=16 d=8 完全 18564、N3 mirror q=8/16 d=2 完全、N4 q≤128 層化標本、N5 切片 5-subset 完全)
- path: research/experiments/ag2q-conic-trace-hexagon-classification-20261130/out/verify_k1468.json
  role: output
  note: verify 実行ログ (V1 第二 modulus conic+BS、V2 q=4/8/16 両 d 完全 (d=8, d=2)、V3 切片崩壊、V4 q=32 標本)
- path: research/log/2026-11-30-k1468-conic-trace-hexagon-classification.md
  role: completion
  note: 経緯・検証・レジューム
scope: 'PG(2,q) 標数2・q=2^h。分類主張 (定理CT6・補題BS・q=4 境界・ミラー) は全称 (手証明: Bézout・D6c・定理P・係数比較)。det6≠0 (INF 含有 hexagon) は EXHAUSTIVE q=8/16 + 標本 q≤128 の機械確認のみで全称主張しない。数値層は q≤128 (hexagon 完全列挙は q=8/16 のみ)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。'
---

# K1468: d=2^{h−1} の hexagon 完全分類 (崩壊三区分)

## 主張

M_{2^{h−1}} の全 6-subset 型の pentagon 崩壊が完全に決定:

- **観察(0)**: 任意の hexagon で INF が常に 6 pentagon 点のうちの1点
  (S∖{INF} ⊆ C: X²+YZ の nucleus が INF)。
- **三区分**: 6 点一致 (at INF) ⟺ INF ∉ S ⟺ conic 内接。崩壊数は
  C(q+1,6) (q=8: 84, q=16: 12376 完全列挙一致)。
- **INF 含有**: 非内接 (Bézout) → pentagon 6 点相異なり (D6c)・
  ちょうど1点が INF。{U, 5Wi} / {INF, Wi, 4Wn} 構造。
- **補題BS**: {P(t)}∪{N} (resp. {P(t)}∪{INF}) が conic 上に載るのは
  d=2^{h−1} (X²+YZ) と d=2 (XZ+Y²) のみ。他の有効 d では {P(t)} 部
  すら載らない。hyperoval 全体 (q+2 点) は如何なる conic 上にも載らない。
- **ミラー**: d=2 では N/INF 役割交換で同じ三区分 (崩壊 at N ⟺ N ∉ S)。
- **q=4 境界**: 唯一の hexagon (全体) の pentagon 集合 {INF, N, 4Wn}、
  全点相異なり。

## 検証

probe 8/8 (完全列挙 q=8 d=4 (210)・q=16 d=8 (18564)・mirror d=2 も
q=8/16 完全・補題BS は h=3..7 有効 d 全グリッド・q≤128 標本)。
verify 4/4 (第二原始既約多項式・純 conic-nucleus 機構・q=4/8/16 両 d
完全)。両方 2 走 byte 同一。詳細は PROOF.md。

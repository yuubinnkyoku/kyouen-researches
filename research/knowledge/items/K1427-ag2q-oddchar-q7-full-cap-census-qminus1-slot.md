---
id: K1427
title: "AG(2,7) 全cap census (総数1,102,224・完全capスペクトラム{6,7,8}・m(7)=6全数確認) + サイズq−1 slot二分法: 非conic capは完全 (定理A・奇数q全称)・不完全⟺円錐切断の真部分集合 (定理B・奇数q≥7)・q=7サイズ6の4族分割 (E6/P6/S6/NC)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- full cap census of AG(2,7): 1,102,224 caps sizes 0..8 with joint (u,complete) histograms; complete-cap spectrum {6:271656, 7:2352, 8:6174}; m(7)=6 exhaustively confirmed
- Theorem A (odd q): a size q-1 cap contained in no conic is complete (Segre q-arc in conic)
- Theorem B (odd q>=7): incomplete size-(q-1) caps are exactly proper subsets of conic cuts (parabola cut minus 1, external cut minus 2); complete = secant cuts (u=2) plus non-conic caps
- q=7 size-6 slot partition into 4 families with exact (u,complete) correspondence: E6 172872 (u0 incomplete), P6 16464 (u1 incomplete), S6 8232 (u2 complete), NC 263424 (u0 complete, new dominant family)
- q=5 boundary: all 6500 size-4 caps are conic-contained, none complete
- 'Theorem C (odd q>=7): closed-form counts of conic-contained size-(q-1) caps: E=(q+1)q^4(q-1)^2/4, P=(q+1)q^3(q-1), S=(q+1)q^3(q-1)/2; incomplete total = (q+1)q^3(q-1)(q^2-q+4)/4 (q=7: 189336 exhaustive match)'
relations:
- type: depends_on
  target: K1422
  note: 定理B は K1422 定理4 (secant切断の完全⟺q≥2t+2) と Segre q-arc⊂conic 定理 (K1422/K1595 と同一引用) を用いる。サイズ7 joint {u0:49392, u1完全:2352}・dfs7_caps.txt 集合一致で較正。
- type: extends
  target: K1595
  note: K1595 の残課題「サイズq−1 slot の構造と計数・AG(2,7) 全サイズ census」を完了。AG(2,5) スペクトラム {5,6} の q=7 拡張 {6,7,8}。perT 交差 (q5 3,100 / q7 16,758) は較正として一致。
- type: related
  target: K1418
  note: m(7)=6 の全数裏付け (サイズ5以下に完全capなし・サイズ6に271,656個)。放物線定理・D=q−1 観測と整合。
artifacts:
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/PROOF.md
  role: proof
  note: 定理A/B・census表・4族分割・検証・限界
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/out/census_q7.json
  role: data
  note: 全サイズ count・u-hist・joint (u,完全)・完全数
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/out/classify_q7.json
  role: data
  note: 4族分割・円錐census較正・サイズ7/8較正・q=5補強
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/out/verify_q7_out.json
  role: data
  note: 独立検証 V1..V5 ALL_OK
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/ADDENDUM-counting.md
  role: proof
  note: 定理C (奇数q≥7 conic包含サイズq−1 cap の閉形式計数) と系・q=7全数一致表
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/out/secant_cuts_size6.txt
  role: data
  note: secant切断8,232個全リスト
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/out/complete_caps_size7.txt
  role: data
  note: 完全サイズ7 cap 2,352個 (=放物線切断)
- path: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/out/complete_caps_size8.txt
  role: data
  note: 完全サイズ8 cap 6,174個 (=external切断)
scope: census・4族分割は AG(2,7) の有限全数。定理Aは奇数q全称、定理Bは奇数q≥7全称。非conic完全(q−1)-capのuは一般未決定 (q=7では常に0)。
evidence: JS/Python 二重独立実装 (V1..V5 ALL_OK)・K1422 dfs7_caps.txt 集合一致・K1595 perT較正・fresh_run byte再現・fetch-back 16/16 byte-exact。
---

# AG(2,7) 全cap census とサイズq−1 slot の二分法

## 主張

1. **[EXHAUSTIVE] AG(2,7) の全cap** (サイズ0..8・総数 1,102,224・各capの (u,完全) を記録)。
   完全capスペクトラムは {6: 271,656, 7: 2,352, 8: 6,174} で、**m(7)=6** (サイズ5以下に完全なし)。
2. **定理A [PROVEN・奇数q全称]**: AG(2,q) のサイズ q−1 の cap S がいかなる円錐曲線にも
   含まれないならば S は完全。証明: S が不完全なら追加可能点 X があり S∪{X} は PG(2,q) の
   q-arc。Segre (q odd: q-arc ⊂ 円錐曲線) で S ⊆ C となり矛盾。
3. **定理B [PROVEN・奇数q≥7全称]**: サイズ q−1 cap が不完全 ⟺ ある円錐曲線 C のアフィン部分の
   真部分集合 (放物線切断−1点 または external切断−2点)。完全 ⟸ = secant切断 (u=2・K1422定理4) 
   または非conic (定理A)。
4. **[EXHAUSTIVE] q=7 サイズ6 slot**: 460,992個が4族に分割され、族と (u,完全) が全数で厳密対応:
   E6 (external切断の6点部分集合) 172,872個・u=0・すべて不完全 /
   P6 (放物線切断の6点部分集合) 16,464個・u=1・すべて不完全 /
   S6 (secant切断) 8,232個・u=2・すべて完全 /
   NC (非conic) 263,424個・u=0・**すべて完全**。完全サイズ6 cap = S6+NC = 271,656。
5. **[EXHAUSTIVE] q=5 境界**: AG(2,5) の全 6,500 個のサイズ4 cap はすべて円錐曲線に含まれる
   (非conic 4-cap は存在しない)。定理Aの前提は q=5 で空となり、q=5 と q≥7 の挙動の差
   (サイズq−1に完全capがあるか) は「非conic (q−1)-cap の有無」に完全に帰着する。

## 帰結

- m(7)=6 の正体: secant切断 8,232 + 非conic 6-cap 263,424 (後者が主体・新族)。
- 定理C [PROVEN・奇数q≥7]: conic包含サイズq−1 cap の計数は閉形式
  (E=(q+1)q⁴(q−1)²/4・P=(q+1)q³(q−1)・S=(q+1)q³(q−1)/2・
  不完全総数=(q+1)q³(q−1)(q²−q+4)/4・conic包含総数=(q+1)q³(q−1)(q²−q+6)/4)。
  q=7 で全数一致 (189,336 / 197,568)。非conic (NC) 個数の一般公式は開放。
- K1595 の残課題 (サイズq−1 slot の構造と計数・AG(2,7) census) は完了。
- 奇数 q≥7 で m(q) ≤ q−1 (secant切断が完全cap)。

## 検証

二重独立実装: census_q7.js/classify6_q7.js (Node・BigInt mask DFS・2次形式走査) が生成、
verify_q7.py (Python・frozenset直線・covered set・逆順正規化の独立円錐census) が V1..V5 ALL_OK:
独立DFS census の全数一致・出版リスト全行再検査・secant集合一致・q5全数・横断整合。
fresh_run FRESH-RUN OK (全出力byte再現)・fetch-back 16/16 byte-exact。
較正: K1422 (サイズ7集合・joint)、K1595 (perT・q5 u-hist)。開発バグ2件 (int32 mask OOM・
q5 perT予測値の誤記憶) は公開前修正・開示。

## 限界・開放

- 4族の計数は q=7 の有限値 (NC の一般計数は開放)。
- 非conic完全 (q−1)-cap の u は一般未決定 (q=7 では常に 0)。
- 11×11 (=AG(2,11), q=11 奇数) への接続: 定理A/B は盤面幾何に直接適用可能
  (サイズ10 cap で非conic なら完全)。ゲーム上の主張は一切しない。
  標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・
  verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。

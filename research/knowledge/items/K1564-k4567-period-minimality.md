---
id: K1564
title: "k=4..7 素数準多項式の類別記号導出と最小周期の厳密確定（N^PGL: 3/60/60/105・N^PSL=G_split: 24/120/120/420・全約数 witness 付き類間比較）+ k=8/9 の独立実装による K1562 再現（168/336/504/1008・distinct 16/24/24・24/32/32 完全一致）+ 補題M（merge profile・全 k ≥ 4 で証明・上界 M*_pgl）+ K1563 の C24 定数の類解析経由再導出（2 pipeline 交叉検証）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification]
aliases: [w88b, k4567-period-minimality]
relations:
  - type: extends
    target: K1560
    note: "K1560 定理A（一般 k の Burnside/twisted-Burnside 単一和閉形式）を記号構成の engine として k=4..7 に適用。類別の指示関数が各剰余類で定数になることから類別有理係数多項式 Q_r を BigInt 恒等演算で構成（分子の q³−q による剰余が次数 ≤2・Dirichlet により無限個の素数で消えることを示し剰余 0 を機械 assert）。modulus の全約数について類間比較で最小周期を確定。"
  - type: related
    target: K1562
    note: "k=8/9 は本項の独立実装（w88b.js）で再現: 周期 168/336・504/1008、distinct 多項式 16/24/24・24/32/32、witness 付き全約数 block、323,652 評価の全素数照合がすべて K1562 と一致。数学的 engine は同一（K1560 定理A）だが記号構成・Frac 演算・witness 探索は別実装。"
  - type: related
    target: K1563
    note: "k=4 で記号経路（類解析 Burnside）が K1563 の指標和経路の C24 定数 c={1:23,5:−5,7:17,11:−11,13:11,17:7,19:5,23:1} を 8 類完全再現。G_split(4) 周期 24 の最小性も witness 法で再確定。2 つの独立 pipeline の交叉検証。"
  - type: related
    target: K1555
    note: "k=7: N_7^PSL の類別多項式は mod 420 の 96 互素類で 16 distinct、最小周期 420（witness 付き）。K1555 の閉形式（q≡1 mod 4 全分裂など）と整合。"
  - type: related
    target: K1556
    note: "k=5: N^PGL 最小周期 60・N^PSL=G_split 120（witness 付き）。K1556 のトリコトミー構造の準多項式側の補完。"
  - type: related
    target: K1557
    note: "k=6: N^PGL 最小周期 60・N^PSL=G_split 120（witness 付き）。d=6 項の merge（φ(6)/2=1・j=1 で split/ns が多項式として一致し素数 q>3 は必ず q≡±1 mod 6）により 6 は周期に寄与しない。"
  - type: extended_by
    target: K1565
    note: "k ≥ 10 等号予想が k=10..13 で解決（10/12/13 は等号・11 は parity 半減 990→495・半減は本項の k=7 備考の一般補題化）。k=10..13 の項別商 38 本・GSPLIT/NPSL 最小周期 720/1980/1320/3432・崩壊数・定理B k=11/13 の記号交叉検証も確定し、k=4..13 のラダーが完成。"
  - type: extended_by
    target: K1566
    note: "k ≥ 10 等号予想の残り 3 行（k=14..16）も解決（14: 1092・16: 1680 は等号・15 は parity 半減 2730→1365・K1565 半減補題の予言の的中）。予想表 k=10..16 が全行確定し、k=4..16 のラダーが完成。定理B k=15（w87g 掃引の範囲外）の記号交叉検証（4|p−1 の 576 類ちょうど）も確定。k ≥ 17 は本項補題M の上界のみ全称で最小性は予想のまま。"
  - type: extended_by
    target: K1568
    note: "k ≥ 10 等号予想の k=17..20 行も解決（17: 4080・18: 2448・20: 3420 は等号・19 は parity 半減 5814→2907 で第4 parity 事例）。予想表 k=10..20 が全行確定し、k=4..20 のラダーが完成。k ≥ 21 は予想のまま。"
  - type: extended_by
    target: K1569
    note: "k ≥ 10 等号予想の k=21..24 行も解決（21: 7980・22: 4620・24: 6072 は等号・23 は parity 半減 10626→5313 で第5 parity 事例）。予想表 k=10..24 が全行確定し、k=4..24 のラダーが完成。k ≥ 25 は予想のまま。"
  - type: extended_by
    target: K1570
    note: "k ≥ 10 等号予想の k=25..28 行も解決（25: 13800・26: 7800・28: 9828 は等号・27 は parity 半減 17550→8775 で第6 parity 事例・初の奇素数冪 k）。予想表 k=10..28 が全行確定し、k=4..28 のラダーが完成。k ≥ 29 は予想のまま。"
  - type: extended_by
    target: K1571
    note: "k ≥ 10 等号予想の k=29..32 行も解決（29: 21924・30: 12180・32: 14880 は等号・31 は parity 半減 26970→13485 で第7 parity 事例・素数 k では4例目）。予想表 k=10..32 が全行確定し、k=4..32 のラダーが完成。k ≥ 33 は予想のまま。"
  - type: extended_by
    target: K1572
    note: "k ≥ 10 等号予想の k=33..35 行も解決（33: 32736・34: 17952 は等号・35 は parity 半減 39270→19635 で第8 parity 事例・奇半素数では k=15 に次ぐ第2事例）。予想表 k=10..35 が全行確定し、k=4..35 のラダーが完成。k=36 は L=235620 で重く、k ≥ 36 は予想のまま。"
artifacts:
  - path: research/experiments/w88b-k4567-period-20261203/proof.md
    role: proof
    note: "§0 設定（K1560 定理A・素数では parabolic 消滅）・§1 類別多項式性補題 L（Dirichlet による剰余消滅・整除 assert）・§2 定理P′（最小周期表・witness 法の証明・k=7 NPGL の parity vacuity 解析）・§3 補題M（merge profile・全 k ≥ 4 で証明: d=2 無条件・d∈{3,4,6} の merge は k=d のときのみ・φ(d)≥4 は類依存・上界 M*_pgl・k≥10 の予測表）・§4 検証 5 系統・§5 限界。"
  - path: research/experiments/w88b-k4567-period-20261203/w88b.js
    role: verifier
    note: "6 モード（self/periods/witnesses/validate/dump/tables）。BigInt Frac 多項式演算・類別構成・全約数 witness 探索・全素数照合。k=4 の self モードが C24 制御（実装バグ cntNs 符号を検出）。"
  - path: research/experiments/w88b-k4567-period-20261203/outputs/witnesses-full.txt
    role: data
    note: "全 (k,関数,約数T) の witness 全記録。非 vacuous 真の約数 293 個すべて block・k=7 NPGL T=105 は parity vacuous と明示。"
  - path: research/experiments/w88b-k4567-period-20261203/outputs/validate-200000.txt
    role: data
    note: "4<q≤2×10⁵ 全素数 × k∈{4..9} × 3量 = 323,652 評価、w87 closedCounts と不一致 0。"
  - path: research/experiments/w88b-k4567-period-20261203/outputs/class-polys-k4-k9.json
    role: data
    note: "全類多項式の機械可読ダンプ（k=4..9・6量・全互素類）。"
  - path: research/experiments/w88b-k4567-period-20261203/outputs/census-k4567.txt
    role: data
    note: "census 鎖: k=4..7 × q∈{11,13,17,19} 16体、全列挙軌道数 = 閉形式 = 記号多項式。"
  - path: research/experiments/w88b-k4567-period-20261203/outputs/census-crosscheck.txt
    role: data
    note: "census 鎖: k=8/9 × q∈{11,13} 4体。"
  - path: research/log/2026-12-03-w88b-k4567-period.md
    role: log
scope: "素数 q > k ≥ 4 に限る。PGL(2,q)/PSL(2,q) の P¹(F_q) k点部分集合軌道数・分裂軌道数の、素数上の準多項式としての類別多項式・最小周期・distinct 数。素数冪 q=p^f は含まない。"
evidence: "全称主張（q>k 素数）は記号導出: 類別有理係数多項式を BigInt 恒等演算で構成し、q³−q による整除（剰余 0 assert）と最小周期（modulus 全約数の類間比較・非 vacuous 293 個すべて witness 対で block）を直接証明。実装検証 5 系統: k=4 C24 制御（K1563 定数完全再現）・323,652 全素数評価が w87 独立整数実装と一致・census 全列挙 20 体（k=4..9）3 経路一致・witness 全記録・整除 assert。k=8/9 は K1562 の別実装による再現。"
---

# k=4..7 類別準多項式の記号導出と最小周期(+ k=8/9 独立再現)

## 命題

素数 q > k、k ∈ {4,...,7} とする。K1560 定理A から、
M_pgl = lcm{d ≤ k : d の split/ns 項が存在}、M_psl = 2·M_pgl の互素類 r ごとに
有理係数多項式 Q_r が確定し、すべての素数 q ≡ r (mod M), q > k で
f(q) = Q_r(q) が厳密に成立する(f ∈ {N^PGL, N^PSL, G_split})。
modulus の全約数についての類間比較により、**最小周期**は:

1. **N^PGL**: k=4 で **3**(12 類→2 distinct)、k=5,6 で **60**(16 類→8 distinct)、
   k=7 で **105**(48 類→8 distinct; parity 備考あり)。
2. **N^PSL = G_split**(両者とも): k=4 で **24**、k=5,6 で **120**、k=7 で **420**。
   distinct 多項式は 8/12/12/16 個。
3. **k=7 NPGL の備考**: 105 = 210/2 は「素数はすべて奇」による parity 同一視で
   成立する真の周期(比較対となる互素類対が存在せず vacuous)。
   210 の偶約数はすべて実 witness で block。意味的な主張は
   「NPGL(7,q) は q mod 105 でちょうど決まる」。
4. **k=8/9 の再現(K1562 一致)**: NPGL 168/504、N^PSL=G_split 336/1008、
   distinct 16/24/24・24/32/32、全約数 witness block。
5. **交叉検証**: k=4 で記号経路が K1563 の C24 定数・N^PSL 形を完全再現
   (類解析 Burnside と Jacobi/指標和の 2 pipeline 交叉検証)。
6. **補題 M(merge profile、全 k ≥ 4 で証明)**: d 項の類依存性は
   μ(d) = 1(d=2・項なし・(d ∈ {3,4,6} かつ k = d))、μ(d) = d(それ以外)。
   d ∈ {3,4,6} の merge は k = d のときかつそのときに限る
   (j ≥ 2 では q = d+1 の 1 点評価で A_d = 0 ≠ B_d が確定)。
   系: NPGL(k,·) の正確周期は M*_pgl(k) = lcm{μ(d)} の約数(全 k ≥ 4)。
   k=4..9 では正確周期 = M*_pgl(3, 60, 60, 210→素数上105, 168, 504)が
   witness 付きで確定。k ≥ 10 は上界のみ確定(10: 360, 11: 990, 12: 660,
   13: 1716, 14: 1092, 15: 2730, 16: 1680。等号は予想)。

## 現在の根拠と限界

- 記号導出(K1560 定理A + 類別指示関数の定数性 + Dirichlet による剰余消滅)
  が全称主張の根拠。剰余消滅の議論: 分子 = Q_r·(q³−q) + R_r(deg ≤ 2)、
  R_r(q)/(q³−q) ∈ (1/D)Z かつ |R_r(q)/(q³−q)| < 1/D(大きな q)ゆえ
  類 r の無限個の素数で R_r(q)=0、多項式として R_r ≡ 0。
- 検証 5 系統すべて ALL OK(C24 制御・323,652 全素数評価・census 20 体・
  witness 293 件全記録・整除 assert)。
- 限界: 素数のみ(素数冪は K1560 と同様に残課題)。最小周期は modulus の
  約数族の中での規約。補題 M と上界 M*_pgl は全 k ≥ 4 で証明済みだが、
  **k=10..13 での等号は K1565 で確定済み**(10: 360・12: 660・13: 1716 は等号・11 は本項 k=7 備考と同じ parity 半減で 990→495。K1565 が半減を一般補題に格上げ)。**k=14..16 も K1566 で確定済み**(14: 1092・16: 1680 は等号・15 は半減で 1365・K1565 半減補題の予言の的中)。**k=17..20 も K1568 で確定済み**(17: 4080・18: 2448 は等号・19 は半減で 2907〔第4 parity 事例〕・20: 3420)。**k=21..24 も K1569 で確定済み**(21: 7980・22: 4620 は等号・23 は半減で 5313〔第5 parity 事例〕・24: 6072)。**k=25..28 も K1570 で確定済み**(25: 13800・26: 7800・28: 9828 は等号・27 は半減で 8775〔第6 parity 事例・初の奇素数冪 k〕)。**k=29..32 も K1571 で確定済み**(29: 21924・30: 12180・32: 14880 は等号・31 は半減で 13485〔第7 parity 事例・素数 k では4例目〕)。**k=33..35 も K1572 で確定済み**(33: 32736・34: 17952 は等号・35 は半減で 19635〔第8 parity 事例・奇半素数では第2事例〕)。k ≥ 36 は予想のまま。
- 標準盤 11×11・19 roots・closure class は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py は sandbox に repo 作業コピーがなく未実行(慣例的開示)。

---
id: K1562
title: "k=8/k=9 素数準多項式の記号導出（類別有理係数多項式・指示関数閉形式・全 19 本の項別商）と最小周期の厳密確定（N_8^PGL: 168・G_split(8)/N_8^PSL: 336・N_9^PGL: 504・G_split(9)/N_9^PSL: 1008・witness 付き類間比較）・distinct 多項式 16/24/24・24/32/32・完全分裂規準の記号交叉検証（K1560 §4 残課題の解決）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification]
aliases: [w89, k89-quasipolynomial, minimal-periods]
relations:
  - type: extends
    target: K1560
    note: "K1560 §4 が機械抽出（数値フィット）として残した類別係数を記号導出に格上げし、限界欄の『周期の最小性は類間多項式比較（w85 定理Q ルート）による厳密証明が今後課題』を解決。最小周期 168/336（k=8）・504/1008（k=9）が全約数比較+witness で厳密確定。補題E（k=8 は G_split = N_PGL の類ゼロ）と定理B（k=9 は 16|p−1 の 36 類ちょうど）の記号版交叉検証つき。"
  - type: related
    target: K1561
    note: "w88 で開発した BigInt 有理係数多項式エンジン（Part B）を verbatim 再利用。k=6（K1559 系D）では 32 類→8 多項式の崩壊と c12 閉形式だったものが、k=8/9 では 96 類→16/24 多項式・288 類→24/32 多項式の崩壊と指示関数閉形式（全 19 本の項別商）として一般化。"
  - type: related
    target: K1541
    note: "Burnside 側の類目録・要素計数（split d=2 は q(q+1)/2・d≥3 は φ(d)/2·q(q+1) 等）を記号項の構成に引用。"
  - type: related
    target: K1542
    note: "PSL 側・G_split の枠組みを引用。twisted Burnside（K1559 補題TB）で ε = 2[2d|p∓1]−1 の記号倍として実装。"
  - type: related
    target: K1543
    note: "完全分裂 ⟺ G_split = N_PGL の判定に per-orbit 分裂則（定理1）の系を使用（記号交叉検証の解釈側）。"
artifacts:
  - path: research/experiments/w89-k89-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（素数 p ≥ 11・parabolic なし・ε 則）・§1 記号構成と指示関数閉形式（k=8/k=9 の全 19 本の項別商の表・d=3 補完性の機構）・§2 定理P（最小周期の厳密証明: M の全約数についての類間記号多項式比較・T*/ℓ ごとの witness・規約の明示）・§3 崩壊（distinct 多項式数・上位係数普遍帯・補題E/定理B の記号交叉検証）・§4 検証 4 系統・§5 限界。"
  - path: research/experiments/w89-k89-quasipolynomial-20261203/w89.js
    role: verifier
    note: "2 モード。derive: 類別記号多項式表・周期解析（全約数・witness 付き）・distinct 多項式全列挙・完全分裂確認・整除性 assert（k=8: 448 項・k=9: 936 項）。verify: 11 ≤ p < 200000 の全 17980 素数 × k ∈ {8,9} × 3 量 = 107,880 の記号 vs w87 整数実装一致・K1560 出版代表値 7 個・周期再主張。Part A = w87.js closedCounts の verbatim 転写・Part B = w88.js エンジンの verbatim 転写。"
  - path: research/experiments/w89-k89-quasipolynomial-20261203/outputs/w89_derive.txt
    role: data
    note: "derive 出力（367ms）: 6 量の周期と witness・distinct 多項式 152 本の全列挙（代表類+類数つき）・項別商・補完性・完全分裂（k=8: 0 類・k=9: 36 類）。"
  - path: research/experiments/w89-k89-quasipolynomial-20261203/outputs/w89_verify.txt
    role: data
    note: "verify 出力（816ms）: 出版代表値 7 個の両系統一致・107,880 評価 ALL OK・周期再主張 OK。"
  - path: research/log/2026-12-03-w89-k89-quasipolynomial.md
    role: log
scope: "素数 p ≥ 11 に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) 8/9 点部分集合軌道数・分裂軌道数の素数上の準多項式としての構造（類別多項式・周期・崩壊・閉形式）。素数冪 q = p^f への拡張は含まない"
evidence: "全称主張（p ≥ 11 素数）は記号導出: 類別の有理係数多項式を BigInt 恒等演算で構成し、整除性（全活性項が p³−p の有理倍・剰余 0 assert）と周期（modulus の全約数について類間多項式比較・最小性は T*/ℓ ごとに多項式が異なる類対を明示）を直接証明。実装検証: 107,880 評価（17980 素数 × k ∈ {8,9} × 3 量）が w87.js 独立整数実装（verbatim 転写）と全一致・K1560 出版代表値 7 個再現・整数性 assert。類目録・Fix_k・ε 則は K1541/K1542/K1543/w80 L1/K1560 の出版済み全称定理の引用"
---

# k=8/k=9 素数準多項式の記号導出と最小周期の厳密化

## 命題

p ≥ 11 素数、k ∈ {8, 9}、M = 336（k=8）/ 1008（k=9）とする。

1. **指示関数閉形式（記号導出・全称）**: 各量は
   N = U(p) + Σ_{d} [d\|p−1]·A_d(p) + Σ_{d} [d\|p+1]·B_d(p)
   （G_split は各項を ε = 2[2d\|p∓1]−1 倍）の形の類非依存部 U と
   19 本の項別商（proof.md §1 の表、例: k=8 split d=3 = (p−4)/18・
   k=9 split d=3 = (p²−11p+28)/162）で完全に書ける。
   活性類項すべて（k=8: 448・k=9: 936）が p³−p の有理倍。
2. **定理 P（最小周期・厳密）**: 互素類（96/288 個）ごとの記号
   多項式の M の全約数についての比較により
   **N_8^PGL: 168・G_split(8), N_8^PSL: 336・
   N_9^PGL: 504・G_split(9), N_9^PSL: 1008** が最小周期と
   して確定（T*/ℓ ごとに witness 付き。規約: modulus の約数族）。
3. **崩壊**: distinct な類多項式は N_8^PGL 16 種（96 類中）・
   G_split(8) 24 種・N_8^PSL 24 種・N_9^PGL 24 種（288 類中）・
   G_split(9) 32 種・N_9^PSL 32 種。上位係数の普遍帯は
   N_8^PGL: x⁵..x²・G_split(8)/N_8^PSL: x⁵..x³・
   N_9^PGL: x⁶..x²・G_split(9)/N_9^PSL: x⁶..x⁴
   （K1560 §4 の機械抽出の記号版確認）。
4. **完全分裂の交叉検証（記号版）**: k=8 で G_split = N_PGL と
   なる類は 0 個（K1560 補題E）・k=9 では 16\|p−1 の 36 類
   ちょうど（K1560 定理B）。

## 現在の根拠と限界

- 記号導出（BigInt 有理係数多項式の恒等演算）が主張の根拠。
  実装検証は 4 系統: 整除性 assert・107,880 評価の記号 vs w87
  整数実装一致・出版代表値 7 個・周期再主張。
- 限界: 素数 p ≥ 11 のみ（素数冪 q = p^f は K1560 の限界として
  残る）。周期の最小性は modulus の約数族の中での規約。
  類目録・Fix_k・ε 則は出版済み全称定理の引用で、w89 の独立性は
  実装レベル（記号 vs 整数の 2 系統）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。

---
id: K1566
title: "k=14..16 素数準多項式の記号導出（類別有理係数多項式・全 34 本の項別商・b-スケーリング則の継続）と最小周期の厳密確定（N_14^PGL: 1092・N_15^PGL: 1365・N_16^PGL: 1680・G_split/N^PSL: 2184/5460/3360・witness 付き類間比較）・parity 半減補題の予言的中（k=15・L(15)=2730≡2 (mod 4) ⟹ 1365・予言→確認の初例）・K1564 補題M の k ≥ 10 等号予想表の完了（k=10..16 全行確定）・定理B k=15 の新規機械検証領域（4|p−1 の 576 類ちょうど）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification]
aliases: [w91, k1416-quasipolynomial, parity-halving-confirmed]
relations:
  - type: resolves
    target: K1564
    note: "K1564 補題M が予想として残した「k ≥ 10 で正確周期 = M*_pgl(k)」予想表の残り 3 行（14: 1092・15: 2730・16: 1680）を確定: 14/16 は等号、15 は parity 半減補題（K1565）の予言どおり 2730→1365。これで予想表 k=10..16 の全行が確定し、半減は L(k) ≡ 2 (mod 4) の k=11/15 のみ。k=4..7（K1564）+ 8/9（K1562）+ 10..13（K1565）+ 14..16（本項）で k=4..16 のラダーが完成（k ≥ 17 は補題M の上界のみ全称で最小性は予想のまま）。"
  - type: extends
    target: K1565
    note: "w90/K1565 の機械（Part A = w87.js closedCounts verbatim・Part B = w88.js BigInt 有理多項式エンジン・Part C = 全約数比較 + fiber 内全ペア witness）を k=14..16 に拡張（PHI 表を d=16 まで拡張）。中でも k=15 は L(15) = 2730 ≡ 2 (mod 4) で、K1565 parity 半減補題が予言した最小周期 1365 が導出で的中（予言→確認が成立した初例。k=7 は K1564 が現象を個別観察した例・k=11 は K1565 が導出後に半減と同定した例）。k=d merge の項別商一致（split d=k = ns d=k）も 14: 3/14・15: 4/15・16: 1/4 で継続確認（b-スケーリング則の直接帰結）。"
  - type: extends
    target: K1560
    note: "定理B（完全分裂 ⟺ G_split = N_PGL ⟺ 2^(v2(k−1)+1) | q−1）の k=15 適用が新規の機械検証領域として確定: k=15 は w87g 掃引（k=3..13・全素数冪 q ≤ 10⁶）の範囲外だった。記号版は G_split = N_PGL が 4|p−1 の 576 類ちょうど（互素類 1152 の半分）・整数版は 17978 素数すべてで gsplit = nPGL ⟺ 4|p−1。k=14/16 は該当類ゼロ（補題E の記号版・整数版ともに確認）。"
  - type: related
    target: K1561
    note: "w88 で開発した BigInt 有理係数多項式エンジン（Part B）を verbatim 再利用。k=14..16 では NPGL 24/24/48・GSPLIT=NPSL 36/48/64 の崩壊（全 392 本の distinct 多項式を derive 出力に全列挙）。"
  - type: related
    target: K1541
    note: "Burnside 側の類目録・要素計数・universal Fix_k 分割式（ad+b=k, b∈{0,1,2}）を記号項の構成に引用。k=14..16 の分割表を整備（L(14)=1092・L(15)=2730・L(16)=1680）。"
  - type: related
    target: K1542
    note: "PSL 側・G_split の枠組みを引用。twisted Burnside（K1559 補題TB）で ε = 2[2d|p∓1]−1 の記号倍として実装。"
  - type: related
    target: K1543
    note: "完全分裂 ⟺ G_split = N_PGL の判定に per-orbit 分裂則（定理1）の系を使用（記号交叉検証の解釈側）。"
artifacts:
  - path: research/experiments/w91-k1416-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（k=14..16 分割表・modulus 2184/5460/3360・互素類 576/1152/768・L(15)=2730≡2(4) の parity 該当）・§1 項別商 34 本の閉形式表・b-スケーリング則の継続例（k=16 split d=3,5 = 2× k=15・k=15 split d=7 = 2× k=14 など）・d=8 項の非 merge（d=8 ∉ {3,4,6} は常に非 merge・K1564 補題M と整合）・§2 定理P（最小周期の全約数比較+witness・k=15 の 1365 は parity 予言の的中）と K1564 予想表の完了・§3 崩壊（distinct 392 本の根拠・普遍帯）と定理B k=15（576 類ちょうど）・補題E k=14/16・§4 検証 3 系統・§5 限界。"
  - path: research/experiments/w91-k1416-quasipolynomial-20261203/w91.js
    role: verifier
    note: "2 モード。derive: 類別記号多項式表・項別商・周期解析（全約数・witness 付き・fiber 内全ペア比較）・distinct 多項式全列挙・完全分裂確認（定理B/補題E の記号版）・整除性 assert（活性項 2592/3648/3808）。verify: 17 ≤ p < 200000 の全 17978 素数 × k ∈ {14,15,16} × 3 量 = 161,802 の記号 vs w87 整数実装一致・完全分裂規準の整数判定・周期再主張。Part A = w87.js closedCounts の verbatim 転写（PHI 表のみ d=16 まで拡張）・Part B = w88.js エンジンの verbatim 転写・Part C = w90 Part C の k=14..16 版。"
  - path: research/experiments/w91-k1416-quasipolynomial-20261203/outputs/w91_derive.txt
    role: data
    note: "derive 出力（1.4s）: 3 k の項別商 34 本・9 量の周期と witness（k=15 npgl は T=455,273,195,105 が不成立で 1365 が最小）・distinct 多項式 392 本の全列挙（代表類+類数つき）・完全分裂（k=15: 576 類・k=14/16: 0 類）。"
  - path: research/experiments/w91-k1416-quasipolynomial-20261203/outputs/w91_verify.txt
    role: data
    note: "verify 出力（4.4s）: 161,802 評価 ALL OK・周期再主張 OK（NPGL(15)=1365 の parity-halving prediction CONFIRMED を含む）。"
  - path: research/log/2026-12-03-w91-k1416-quasipolynomial.md
    role: log
scope: "素数 p ≥ 17（k=14,15,16 すべてで p > k）に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) 14/15/16 点部分集合軌道数・分裂軌道数の素数上の準多項式としての構造（類別多項式・周期・崩壊・閉形式）。素数冪 q = p^f への拡張は含まない"
evidence: "全称主張（p > k 素数）は記号導出: 類別の有理係数多項式を BigInt 恒等演算で構成し、整除性（全活性項 2592/3648/3808 が p³−p の有理倍・剰余 0 assert）と周期（modulus 2184/5460/3360 の全約数について類間多項式比較・最小性は T*/ℓ ごとに fiber 内全ペアで多項式が異なる witness を明示）を直接証明。k=15 の 1365 は K1565 parity 半減補題（全称証明済み）の予言と導出結果の一致で交叉裏付け。実装検証: 161,802 評価（17978 素数 × k ∈ {14,15,16} × 3 量）が w87.js 独立整数実装（verbatim 転写・PHI 表のみ拡張）と全一致・完全分裂規準の整数判定とも一致・周期再主張。k=14..16 は K1560 の出版代表値がないため（出版は k ≤ 13）この独立 2 系統の一致が唯一の外部アンカー。類目録・Fix_k・ε 則は K1541/K1542/K1543/w80 L1/K1560 の出版済み全称定理の引用"
---

# k=14..16 素数準多項式の記号導出と K1564 予想表の完了

## 命題

p > k 素数、k ∈ {14, 15, 16}、L(k) = lcm（分割表の d 全体）、
M(k) = 2L(k) とする（L = 1092/2730/1680・M = 2184/5460/3360）。

1. **指示関数閉形式（記号導出・全称）**: 各量は
   N = U_k(p) + Σ_{d} [d\|p−1]·A_d(p) + Σ_{d} [d\|p+1]·B_d(p)
   （G_split は各項を ε = 2[2d\|p∓1]−1 倍）の形で、類非依存部 U_k と
   全 34 本の項別商（proof.md §1・derive 出力。k=14: 11 本・
   k=15: 10 本・k=16: 13 本）で完全に書ける。
   活性類項すべて（2592/3648/3808）が p³−p の有理倍。
   同じ (d,a) を持つ項別商は C(2,b) 比（b-スケーリング則）で
   k 間の 2 倍/半分関係を統一説明（k=16 split d=3 (5,1) = 2×
   k=15 split d=3 (5,0) など）。split d=k と ns d=k の商は
   3/14・4/15・1/4 で一致（k=d merge の継続確認）。
   d=8 項（k=16）は 1/64·p − 9/64 と 1/64·p − 7/64 で非 merge
   （d=8 ∉ {3,4,6} は常に非 merge・K1564 補題M と整合）。
2. **定理 P（最小周期・厳密）**: 互素類（576/1152/768 個）ごとの
   記号多項式の M(k) の全約数についての比較により
   **N_14^PGL: 1092・N_15^PGL: 1365・N_16^PGL: 1680・
   G_split(14..16) = N^PSL(14..16): 2184/5460/3360** が最小周期と
   して確定（T*/ℓ ごとに fiber 内全ペア witness 付き。規約: modulus の
   約数族）。**k=15 の 1365 は K1565 parity 半減補題
   （L(k) ≡ 2 (mod 4) ⟹ 素数上の約数周期 L(k)/2）の予言どおり**
   （L(15) = 2730 ≡ 2 (4)。予言→確認が成立した初例）。
   k=14/16 は K1564 補題M の上界 M*_pgl と等号。
   **以上で K1564 補題M の k ≥ 10 等号予想表（k=10..16）が全行確定**
   （10: 360・11: 495（半減）・12: 660・13: 1716・14: 1092・
   15: 1365（半減）・16: 1680。半減は L(k) ≡ 2 (4) の k=11/15 のみ）。
3. **崩壊**: distinct な類多項式は N^PGL 24/24/48 種・
   G_split = N^PSL 36/48/64 種（全 392 本を derive 出力に代表類+類数
   つきで全列挙）。上位係数の普遍帯は N^PGL: x¹¹..x⁴・x¹²..x⁴・
   x¹³..x⁵、G_split/N^PSL: x¹¹..x⁶・x¹²..x⁷・x¹³..x⁷。
4. **定理B の k=15 適用（新規の機械検証領域）**: k=15 は
   w87g 掃引（k=3..13）の範囲外。記号版: G_split = N_PGL となる類は
   **4\|p−1 の 576 類ちょうど**（互素類 1152 の半分）。
   整数版: 17978 素数すべてで gsplit = nPGL ⟺ 4\|p−1。
   k=14/16 は該当類ゼロ（K1560 補題E の記号版・整数版ともに確認）。

## 現在の根拠と限界

- 記号導出（BigInt 有理係数多項式の恒等演算）が主張の根拠。
  k=15 の半減 1365 は K1565 parity 半減補題（全称証明済み）の予言と
  導出の一致で交叉裏付け。実装検証は 3 系統: 整除性 assert・
  161,802 評価の記号 vs w87 整数実装一致（k=14..16 は K1560 出版
  代表値がないため、この独立 2 系統の一致が唯一の外部アンカー）・
  周期再主張。
- 限界: 素数のみ（素数冪 q = p^f は K1560/K1562/K1565 と同様に残る）。
  周期の最小性は modulus の約数族の中での規約。上界 M*_pgl は
  K1564 補題M で全称証明済みだが、最小性は k ∈ {14,15,16} の有限記号
  計算による確定（k ≥ 17 は予想のまま）。類目録・Fix_k・ε 則は
  出版済み全称定理の引用で、w91 の独立性は実装レベル
  （記号 vs 整数の 2 系統）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。

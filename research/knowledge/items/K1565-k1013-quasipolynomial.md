---
id: K1565
title: "k=10..13 素数準多項式の記号導出（類別有理係数多項式・全 38 本の項別商・b-スケーリング則）と最小周期の厳密確定（N_10^PGL: 360・N_11^PGL: 495・N_12^PGL: 660・N_13^PGL: 1716・G_split/N^PSL: 720/1980/1320/3432・witness 付き類間比較）・parity 半減補題（L(k) ≡ 2 (mod 4) なら素数上の約数周期 L(k)/2・k=7/11 が該当）・K1564 補題M の k ≥ 10 等号予想の解決・定理B k=11/13 予言の記号交叉検証（各240類）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification]
aliases: [w90, k1013-quasipolynomial, minimal-periods, lemma-S]
relations:
  - type: resolves
    target: K1564
    note: "K1564 補題M が予想として残した「k ≥ 10 で正確周期 = M*_pgl(k)」を k=10..13 で確定: 10: 360・12: 660・13: 1716 は等号、11 は K1564 自身の k=7 parity 備考（210→105）と同じ半減で 990→495。この parity 半減を一般補題（L(k) ≡ 2 (mod 4) ⟹ 素数上の約数周期 L(k)/2・k ≤ 13 では k=7/11 のみ該当）に格上げ。k=4..7（K1564）+ 8/9（K1562）+ 10..13（本項）でラダー完了。なお本項の表は split d=k と ns d=k の項別商が k=10,11,12,13 すべてで一致することも示し（b-スケーリング則の直接帰結）、K1564 の merge 観察（d ∈ {3,4,6}・k=d）を商の一致という別側面で拡張確認。"
  - type: extends
    target: K1562
    note: "k=8/9 → k=10..13 のラダー拡張（w89 log §6 次候補 #2 の完了）。同一手法（互素類ごとの記号多項式を M(k) の全約数について比較し、T*/ℓ ごとに fiber 内全ペア witness を明示）。k=8/9 の NPGL 周期 168/504 が L(8)/L(9)（分割表の d の lcm）と遡及的に同定され、K1564 補題M の上界 M*_pgl と一致。"
  - type: extends
    target: K1560
    note: "定理B の新規予言だった k=11（⟺ 4|q−1）と k=13（⟺ 8|q−1）が記号類別多項式で交叉検証され、G_split = N_PGL となる類がそれぞれ 4|r−1・8|r−1 の 240 類ちょうどと確定。偶数 k=10/12 は該当類ゼロ（補題E の記号版）。"
  - type: related
    target: K1561
    note: "w88 で開発した BigInt 有理係数多項式エンジン（Part B）を verbatim 再利用。k=6（32類→8多項式）・k=8/9（16/24・24/32 多項式）に続き、k=10..13 では 27/12/16/16（NPGL）・36/24/32/24（GSPLIT/NPSL）の崩壊。"
  - type: related
    target: K1541
    note: "Burnside 側の類目録・要素計数・universal Fix_k 分割式（ad+b=k, b∈{0,1,2}）を記号項の構成に引用。k=10..13 の分割表を整備。"
  - type: related
    target: K1542
    note: "PSL 側・G_split の枠組みを引用。twisted Burnside（K1559 補題TB）で ε = 2[2d|p∓1]−1 の記号倍として実装。"
  - type: related
    target: K1543
    note: "完全分裂 ⟺ G_split = N_PGL の判定に per-orbit 分裂則（定理1）の系を使用（記号交叉検証の解釈側）。"
artifacts:
  - path: research/experiments/w90-k1013-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（k=10..13 分割表・modulus 720/1980/1320/3432・互素類 192/480/320/960）・§1 記号構成と項別商 38 本の閉形式表・b-スケーリング則（同じ (d,a) は C(2,b) 比）・§2 parity 半減補題（全称証明: 上界 L(k) は K1564 補題M と独立に同一導出・L≡2(4) なら素数上の約数周期 L/2）と定理P（最小周期の全約数比較+witness）・§3 崩壊（distinct 303 本の根拠・普遍帯・定理B/補題E の記号交叉検証）・§4 検証 4 系統・§5 限界。"
  - path: research/experiments/w90-k1013-quasipolynomial-20261203/w90.js
    role: verifier
    note: "2 モード。derive: 類別記号多項式表・項別商・周期解析（全約数・witness 付き・fiber 内全ペア比較）・distinct 多項式全列挙・完全分裂確認・整除性 assert（活性項 848/1136/1952/2896）。verify: 11 ≤ p < 200000 の全 17980 素数 × k ∈ {10..13} × 3 量 = 215,748 の記号 vs w87 整数実装一致・K1560 出版代表値 2 点・完全分裂規準の整数判定・周期再主張。Part A = w87.js closedCounts の verbatim 転写（PHI 表のみ d=13 まで拡張）・Part B = w88.js エンジンの verbatim 転写。"
  - path: research/experiments/w90-k1013-quasipolynomial-20261203/outputs/w90_derive.txt
    role: data
    note: "derive 出力（643ms）: 4 k の項別商 38 本・12 量の周期と witness・distinct 多項式 303 本の全列挙（代表類+類数つき）・完全分裂（k=10/12: 0 類・k=11/13: 各 240 類）。"
  - path: research/experiments/w90-k1013-quasipolynomial-20261203/outputs/w90_verify.txt
    role: data
    note: "verify 出力（2.7s）: 出版代表値 2 点の両系統一致・215,748 評価 ALL OK・周期再主張 OK。"
  - path: research/log/2026-12-03-w90-k1013-quasipolynomial.md
    role: log
scope: "素数 p ≥ 11（k=10）・p ≥ 13（k=11,12）・p ≥ 17（k=13）に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) 10..13 点部分集合軌道数・分裂軌道数の素数上の準多項式としての構造（類別多項式・周期・崩壊・閉形式）。素数冪 q = p^f への拡張は含まない"
evidence: "全称主張（p > k 素数）は記号導出: 類別の有理係数多項式を BigInt 恒等演算で構成し、整除性（全活性項が p³−p の有理倍・剰余 0 assert）と周期（modulus の全約数について類間多項式比較・最小性は T*/ℓ ごとに fiber 内全ペアで多項式が異なる witness を明示）を直接証明。parity 半減補題は指示条件の合同構造からの全称証明（上界は K1564 補題M と独立に同一導出）。実装検証: 215,748 評価（17980 素数 × k ∈ {10..13} × 3 量）が w87.js 独立整数実装（verbatim 転写）と全一致・K1560 出版代表値 2 点再現・完全分裂規準の整数判定とも一致・整数性 assert。類目録・Fix_k・ε 則は K1541/K1542/K1543/w80 L1/K1560 の出版済み全称定理の引用"
---

# k=10..13 素数準多項式の記号導出と最小周期の厳密化

## 命題

p > k 素数、k ∈ {10, 11, 12, 13}、L(k) = lcm（分割表の d 全体）、
M(k) = 2L(k) とする（L = 360/990/660/1716・M = 720/1980/1320/3432）。

1. **指示関数閉形式（記号導出・全称）**: 各量は
   N = U_k(p) + Σ_{d} [d\|p−1]·A_d(p) + Σ_{d} [d\|p+1]·B_d(p)
   （G_split は各項を ε = 2[2d\|p∓1]−1 倍）の形で、類非依存部 U_k と
   全 38 本の項別商（proof.md §1 の表）で完全に書ける。
   活性類項すべて（848/1136/1952/2896）が p³−p の有理倍。
   同じ (d,a) を持つ項別商は C(2,b) 比（b-スケーリング則）で
   k 間の 2 倍/半分関係を統一説明。
2. **parity 半減補題（全称・新規の一般化）**: L(k) = lcm（分割表の d）
   とすると、N_k^PGL の正確周期は L(k) の約数で上界が取れる
   （この上界は K1564 補題M の系 M*_pgl と一致する独立再導出）。
   さらに **L(k) ≡ 2 (mod 4) なら素数上の約数周期は L(k)/2 まで下がる**
   （L/2 が奇数なので、互素類の mod-(L/2) fiber と mod-L fiber が一致し、
   p の奇素性から p mod L(k)/2 が p mod L(k) を決める）。k ≤ 13 で該当は
   k=7（K1564 の parity 備考 210→105 と同一視）と k=11（990→495）。
   K1564 が k=7 で個別に観察した現象の一般形。G_split・N^PSL は
   p mod M(k) = 2L(k) のみで決まる。w89 の NPGL(8)=168・NPGL(9)=504 は
   L(8)/L(9) と遡及的に同定。
3. **定理 P（最小周期・厳密）**: 互素類（192/480/320/960 個）ごとの
   記号多項式の M(k) の全約数についての比較により
   **N_10^PGL: 360・N_11^PGL: 495・N_12^PGL: 660・N_13^PGL: 1716・
   G_split(10..13) = N^PSL(10..13): 720/1980/1320/3432** が最小周期と
   して確定（T*/ℓ ごとに fiber 内全ペア witness 付き。規約: modulus の
   約数族）。NPGL 側は K1564 補題M の上界 M*_pgl（parity 補題適用後）にちょうど一致し、同補題の k ≥ 10 等号予想を解決。
4. **崩壊**: distinct な類多項式は N^PGL 27/12/16/16 種・
   G_split = N^PSL 36/24/32/24 種（k=11 の N^PGL は 480 類が
   12 多項式に崩壊）。上位係数の普遍帯は N^PGL: x⁷..x³・x⁸..x³・
   x⁹..x³・x¹⁰..x⁴、G_split/N^PSL: x⁷..x⁴・x⁸..x⁵・x⁹..x⁵・x¹⁰..x⁶。
5. **完全分裂の交叉検証（記号版）**: k=11 で G_split = N_PGL となる類は
   4\|p−1 の 240 類ちょうど・k=13 では 8\|p−1 の 240 類ちょうど
   （K1560 定理B の予言の記号確定）。k=10/12 は該当類ゼロ
   （K1560 補題E）。

## 現在の根拠と限界

- 記号導出（BigInt 有理係数多項式の恒等演算）が主張の根拠。
  parity 半減補題は指示条件の合同構造からの全称証明（上界部分は
  K1564 補題M と独立に同一導出）。実装検証は 4 系統:
  整除性 assert・215,748 評価の記号 vs w87 整数実装一致・出版代表値
  2 点・周期再主張。
- 限界: 素数のみ（素数冪 q = p^f は K1560/K1562 の限界として残る）。
  周期の最小性は modulus の約数族の中での規約。上界 L̃(k) の最小性は
  k ∈ {8..13} の有限記号計算による確定であり一般 k への主張ではない
  （k=4..7 は K1564・k=8/9 は K1562 の結果の引用。一般 k では
  K1564 補題M の上界のみ全称）。類目録・Fix_k・ε 則は出版済み全称定理
  の引用で、w90 の独立性は実装レベル（記号 vs 整数の 2 系統）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。

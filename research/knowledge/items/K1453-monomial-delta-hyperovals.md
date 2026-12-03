---
id: K1453
title: "単項式超楕円 M_d の対角線 δ(S): 定理A′ (全カテゴリ閉形式)、定理V′ (任意4-arc で S∩δ(S)=∅)、定理B (ミラー M_{2^i}=τ(M_{2^{h−i}}))、定理P2 (擬並進 par2 全単射)、q≤128 全数列挙 [PROVEN+EXHAUSTIVE]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 定理A′: par4 δ(S)=(Σ_w w^{2d}·Π(rest_w), Σ_w w^{2d}·Br1(rest_w), Σ_w w^{2d}·Br2(rest_w)) (Π=(x+y)(x+z)(y+z), Br1=Σx²(y^d+z^d), Br2=Σx²(y^{d+1}+z^{d+1}), w は4変数を走り rest_w は残り3変数)。par3+N δ ∝ (Σ_ord xy^{2d}, Σ_ord x^d y^{2d}, Σ_ord x^{d+1}y^{2d})、par3+INF δ ∝ (Σ_ord xy², Σ_ord x²y^d, Σ_ord x²y^{d+1})、par2 δ ∝ (a+b, a^d+b^d, a^{d+1}+b^{d+1})。d=2 で K1452 定理A に正確に帰着。par4 は記号エンジン (d=2,4,6,8) + GF(16)⁴ 全点評価 (d=4,6, per-var 次数 2d+2≤14<16 で厳密)、par3 は GF(32)³ (d=4,6)・GF(64)³ (d=8)、par2 は GF(32)²/GF(128)² (d=4..32) で独立検証。"
- "[PROVEN・全称] 定理V′: char 2 の PG(2,2^h) で任意の 4-arc S (円錐曲線仮定不要) について S∩δ(S)=∅。証明: A∈δ とすると δ=AB かつ δ=AC (対角点 X=AB∩CD≠A, Y=AC∩BD≠A が両方 δ 上) → AB=AC → A,B,C 共線で arc に反する。K1452 補題V の鋭敏化。"
- "[PROVEN・全称] 定理B: τ(x,y,z)=(y,x,z) (INF↔N を交換する射影変換) に対し M_{2^i}=τ(M_{2^{h−i}}) が点集合として厳密に成立 (u=t^{2^i} 再パラメタ化、t^{2^h}=t)。系: δ(τS)=τ(δ(S)) により全像統計が INFsec↔Nsec・par3+N↔par3+INF 付きで移転。i≡−1 mod h (d=2^{h−1}) では M_2 正則統計のミラー (q=128, d=64: par4 像 = Z0 85344 + INFsec 128 本 各 82677=(q−1)(q−2)(q−4)/24 を機械確認)。"
- "[確立・全数列挙] 定理P2: 擬並進超楕円 (d=2^i, gcd(i,h)=1) の par2 δ は無順序対 {a,b} から external[h奇]/2-secant[h偶] 全体への全単射 (各直線ちょうど1回)。w 置換 p(a+sw)=s^d(w^{2^i}+w+1)、L(w)=w^{2^i}+w の核={0,1} (gcd(i,h)=1 の固定体が GF(2))。(3,4),(4,8),(5,4),(5,8),(7,4),(7,8),(7,16) で完全列挙。"
- "[EXHAUSTIVE・q≤128] 像統計: q=32 d=4/8 は per-class 一様 (par3 各 chord 10、par4 ext 各 40・chord 各 30・Z0 1240、INFsec/Nsec 0)。q=128 d=4/8/16/32: par3INF/N は ext 各 28 ∪ chord 各 14 (h=5 の純 chord と違い混合。h 依存の新現象)、par4 は ext=chord 各 644 (等しい!・h=5 では 40≠30)、INFsec 各 889 (h=5 では 0)、Z0 85344、Nsec/INFsec は mirror で入替。Segre d=6 は q=32・128 とも per-line 非一様 (K1451/K1452 の一様性が破れる初例)。全 config で S_hit=0・delta_zero=0・hyperoval validity True (16 config)。"
- "[OPEN 7件] Segre 非一様 per-line 計数の軌道依存特徴付け、par3 像計数の (h,d,class) 閉形式、par4 ext=chord の成立条件、INFsec 出現の (h,d) 判定、Segre par2 非単射のファイバー構造、Segre par3+INF の q=128 全有限勾配直線への全射の一般性、一様計数 10/40/30・14/28・644・889 の閉形式。"
relations:
- type: extends
  target: K1452
  note: 正則弧の δ 閉形式・補題V を単項式超楕円 M_d (d>2) に拡張し、補題V を円錐曲線仮定なしの定理V′ に鋭敏化。d=2 で K1452 定理A が正確に復元されることを検証。
- type: extends
  target: K1451
  note: δ 像・per-line 計数の枠組みを monomial 系に拡張。q=32 d=4/8 の per-class 一様性を確認する一方、Segre d=6 で一様性が破れる初例を確定 (K1451 の一様性は translation 型に特有)。
- type: related
  target: K1450
  note: 観察E の par2 external 内訳 1+(q−2)/3 に対応する par2 全単射 (定理P2) が擬並進系で確立。
- type: related
  target: K1445
  note: 対角点共線性の par4 構成的証明が monomial 系 (d>2) でも閉形式 (定理A′) 経由で従う。
- type: related
  target: K1464
  note: 定理A′ の δ 閉形式が pentagon 写像 (K1464 定理PM) の構成部品として合成され、定理B ミラーが pentagon レベルへ昇格 (Wp^(d)↔Wi^(d') 輸送)。i≡−1 (d=2^{h−1}) 行は {P(t)}∪{N} が conic X²+YZ (nucleus INF) 上という K1464 定理CT で構造化。
artifacts:
- path: research/experiments/ag2q-monomial-delta-20261130/PROOF.md
  role: proof
  note: 定理A′/V′/B/P2 の証明、全数列挙表 (q=8/16/32/128 × d=2..64)、開放問題7件、開発バグ開示5件
- path: research/experiments/ag2q-monomial-delta-20261130/probe_monomial_delta.py
  role: verification
  note: 記号エンジン (GF(2)[a,b,c,e]) + 全数列挙 88チェック。out/probe_monomial_delta.json。2走 byte 同一。
- path: research/experiments/ag2q-monomial-delta-20261130/verify_monomial_delta.py
  role: verification
  note: 独立検証器 (2番目既約多項式探索・ガウス消去対角点・δ=X×Zp・GF(16)⁴/GF(32)³/GF(64)³/GF(128)² 全点評価) 58チェック。out/verify_monomial_delta.json。2走 byte 同一。
---

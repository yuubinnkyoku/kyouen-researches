# K1497 — 古典 3 族の相互合流の全称分類とセンサスサイズ閉式の全称化

- **kind**: theorem (全称) + computation (有限コア h ≤ 61・2 実装)
- **status**: proved（定理 X・系 C2 は全称; h ≤ 61 部は有限完全列挙が証明コア）
- **date**: 2026-12-01
- **aliases**: cross-family merge classification; U(h)=18 universal; census size closed form 3phi(h)+15; omega=2^g reduction; 4g≡1 mod h; gap descent lemma
- **depends_on**: K1485, K1494, K1495, K1496
- **artifacts**: research/experiments/ag2q-cross-family-merge-proof-20261201/ (PROOF.md・verify_a.js・verify_b.js・run_all.sh・out/)
- **relations**: K1495 次課題 1（cross-family 合流の全称化）を完全解決; K1496 残務 1 を解決; K1495 次課題 3 の「|census| 閉じた式」予想を確定（奇数 h・全称）

## 定理 X（全称・すべての奇数 h ≥ 5）

- **orbit(A) ∩ orbit(B) ≠ ∅ ⟺ h ∈ {5, 9}**（witness: h=5 A/(A−1)≡B, h=9 (A−1)/A≡B）
- **orbit(B) ∩ orbit(6) ≠ ∅ ⟺ h = 7**（witness: B/(B−1) ≡ 6 mod 127）
- **orbit(A) ∩ orbit(6) = ∅**

（A = σ+γ, B = 3σ+4, σ=2^s, γ=2^g, s=(h+1)/2。軌道は六変換 T6 閉包。）

## 系 C2（全称）

古典族の既知構成寄与: **U(5)=2, U(7)=8, U(9)=12, U(h)=18 (奇数 h ≥ 11)**。
K1494 の N(h)=3+6(φ(h)/2−1) と合わせ
**|census(h)| = N(h)+U(h) = 3φ(h)+15 (h ≥ 11 奇数)**（既知構成軌道合併の指数数。
h ≤ 28 で census=全 hyperoval となる点は Glynn 1982 Th 2.14 の引用）。

## 手法（本項の新規道具）

1. **ω-還元**: ω := 2^g とおくと **4g ≡ 1 (mod h)**（g = (h+1)/4 or (3h+1)/4）、
   gcd(g,h)=1、mod n で σ=ω², γ=ω, 2=ω⁴, 4=ω⁸。種・条件がすべて
   次数 ≤ 16・|係数| ≤ 2・重み ≤ 9 の Z[ω] 多項式になる。
2. **L0 普遍可許性**（全称証明）: gcd(X(1−X), n)=1 for X∈{A,B,C}
   （1+ω≡0 / ω²+ω≡1 / 3+2ω²≡0 / 3ω²+3≡0 → いずれも ω⁴≡2 と矛盾）。
3. **L1 ギャップ降下**（h ≥ 61・全称）: 位置公式 jg ≡ ⌊j/4⌋+(j mod 4)g (mod h) で
   V = Σ_r D_r 2^{E_r}（クラスタ基点 E_r = rg mod h、隙間 ≥ 15）、
   |V| ≤ 9·2^{(3h+19)/4} < n → m=0、降下で V=0 ⟺ D≡0。
   18 条件すべて D ≠ 0（明示表）→ h ≥ 61 で合流不成立。
4. h ≤ 61: 2 実装の有限完全列挙（out/ が証明コア・数値完全一致・各 2 走 byte 同一）。

## 検証

- verify_a（egcd 逆元 BFS）/ verify_b（逆元不使用 PGL(2,Z_n) 分数・行列由来条件・
  g は 4g≡1 から独立導出）。h=5..61 の分類・サイズ則・条件=軌道真値一致・
  h ≤ 15 センサス一致 (11/23/27/45/51/39)・h=63..93 標本（全条件不成立）・
  定数監査 (D≠0・隙間・サイズ評価を h=61..201 で確認)。ALL_OK・KIT_OK。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1474/K1489/K1496 と同じ開示）。

## 残務

1. 偶数 h の予想 E（U=0）の全称化（ω-手法は g の定義が奇数 h 依存で直接転用不可）。
2. h=17 センサス直接計算（予測 63 = 3·16+15・長期レーン）。
3. beyond-classical: 未知構成の存在が残る唯一の未知（既知合併サイズは閉式化完了）。

## 標準 11×11（verdict 不消費）

本作業は単項 hyperoval レーンのみ。標準 11×11 空盤（19 roots・二石 root {60,27}・
第三手 {100,108}・全 closure class）は全時点 UNKNOWN。

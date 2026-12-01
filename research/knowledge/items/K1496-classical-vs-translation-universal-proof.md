# K1496 — 古典族 × translation 非交差の全称証明・closure サイズ分類・K1495 予測表 erratum

- **kind**: theorem (T1–T5・系 C1・erratum) + computation (h = 5..61)
- **status**: proved (T1–T5・C1) / computed (cross-family・U(h)・サイズ表)
- **date**: 2026-12-01
- **aliases**: classical vs translation disjointness; sparse 2-power multiple method; closure size classification; N(h) prediction erratum
- **depends_on**: K1485, K1494, K1495
- **artifacts**: research/experiments/ag2q-classical-vs-translation-proof-20261201/ (PROOF.md・README.md・verify_a.js・verify_b.js・run_all.sh・out 4 file)
- **relations**: K1495 次課題 1 の「seg/sg/34 の translation 非交差」を全称証明で解決; K1495 主結果 2 の予測表に erratum; K1495 主表 (h ≤ 31) を h ≤ 61 に拡張 (computed); K1494 の N(h) 公式を h = 5..61 で軌道計算により独立確認
- **scope**: 奇数 h ≥ 5, n = 2^h−1, σ = 2^{(h+1)/2}, γ = 2^{γ'}, 2γ' ≡ (h+1)/2 (mod h)。六変換軌道 (Theorem 2.13, K1485 枠組)。

## 定理 (PROVEN・全称・初等)

翻訳補題: orbit(X) ∩ Trans(h) ≠ ∅ ⟹ ∃ t ∈ T6, k ∈ [0,h): t(X) ≡ 2^k
（T6 は群ゆえ逆変換で戻せる。Trans(h) = ∪_{gcd(i,h)=1} orbit(2^i)）。
よって各古典 seed について 6 条件 X ≡ t(2^k) を全 k について排除すればよい。

- **T1**: すべての奇数 h ≥ 5 で orbit(6) ∩ {2^k : 0 ≤ k < h} = ∅。
  したがって orbit(6) ∩ Trans(h) = ∅（Segre 指数は translation になりすませない）。
- **T2**: 奇数 h ≥ 7 で orbit(σ+γ) ∩ {2^k} = ∅。h = 5 の例外はちょうど
  1−A ≡ 2^s（= 8 mod 31）と A ≡ (2^2−1)/2^2 の 2 条件で同一軌道
  （軌道内 2 冪要素 {8, 4}）。
- **T3**: 奇数 h ≥ 7 で orbit(3σ+4) ∩ {2^k} = ∅。h = 5 の例外は B ≡ 1−2^2
  のみ（軌道内 2 冪要素 {4, 8}）。
- **T4** (K1495 定理 2 と併せ): |orbit(σ+γ)| = 6（h ≠ 7 奇数 h ≥ 5）、2 (h = 7)。
  新規に x²≡1, 2x≡1, x≡2 の不成立を全称証明。
- **T5**: |orbit(3σ+4)| = 6（すべての奇数 h ≥ 5）。固定点 4 方程式の全称排除。
- **系 C1**: 奇数 h ≥ 7 で古典 3 軌道は Trans(h) と交わらない。h = 5 では
  T2/T3 例外より **orbit(A) = orbit(B) = orbit(2^2) ⊂ Trans(5)** が従い、
  **U(5) = |orbit(6)| = 2** が全称確定（K1495 主結果 2 の U(5)=2 と
  「sg/34 は translation 内」を全称証明で確定）。

## 方法 (v2 場合分け・K1495 が予告した枠組の実装)

すべての一致条件は sparsed sum V = Σ ε_i 2^{e_i} + c ≡ 0 (mod n)
（ε_i ∈ {±1}, e_i ∈ [0,h), |c| ≤ 8）に帰着（σ² ≡ 2, 2γ ≡ σ (mod n) が
積を 2 冪和に落とす）。そこで (1) |V| の評価で m（V = m·n）を絞る、
(2) n の奇性による偶奇制約と 2 進降下（指数が 0 に達した時点で s, g, k の
線形関係が釘付けされる）、(3) 二進重み・2-adic 評価・サイズ不等式で
残った整数等式を閉じる。基本関係 F4–F7（s = h−2 ⟺ h=5、g = h−1 ⟺ h=5、
g = s±1 ⟺ h ∈ {3,5}、g = h−2 ⟺ h=9）が例外 h = 5, 9 を構造的に説明する。

## 検証 (2 実装・h = 5,7,…,61・BigInt・決定論的)

- verify_a.js (egcd 逆元による軌道 BFS) / verify_b.js (独立: 逆元を使わない
  PGL(2, Z_n) 分数表現、等値は交叉積)。両者 ALL_OK・各 2 走 byte 同一・
  両実装の数値表完全一致。
- 検査項目: T1–T5 の全主張（例外 h=5/7/9 の要素も厳密一致）、cross-family
  合流 (h=5: A=B, h=7: B=seg, h=9: A=B)、h ≥ 11 で pairwise disjoint、
  |Trans(h)| = N(h) = 3+6(φ(h)/2−1)（軌道計算による独立確認・K1494 と全 h 一致）、
  U(h) = 2/8/12/18、h ≤ 15 の既知センサス 11/23/27/45/51/39 と全件一致、
  軌道要素の admissibility（gcd(x(x−1), n) = 1）。
- 限界: 機械検証は有限 (h ≤ 61)。定理部は手証明で全称。「census = 既知構成のみ」
  は外部結果 (Glynn 1982 Th 2.14, h ≤ 28) であり、h ≥ 17 の `union_known` 列は
  センサス値ではなく既知構成族の和集合サイズ。

## K1495 予測表 erratum（算術スリップ）

K1495 主結果 2 の予測「h=17 は 63+18 = 81（h=19: 69, h=21: 87, h=25: 123,
h=27: 135, h=31: 105）」のうち N(17)=63 は K1494 の定理 N(h) = 3+6(φ(h)/2−1)
（φ(17)=16 ⟹ N(17)=45）と矛盾する算術スリップ。正しい予測（本 kit の
機械表 h=5..61 で一貫）:

| h | N(h) | U(h) | 予測 union | K1495 記載 |
|---|---|---|---|---|
| 17 | 45 | 18 | 63 | 81 ✗ |
| 19 | 51 | 18 | 69 | 69 ✓ |
| 21 | 33 | 18 | 51 | 87 ✗ |
| 25 | 57 | 18 | 75 | 123 ✗ |
| 27 | 51 | 18 | 69 | 135 ✗ |
| 31 | 87 | 18 | 105 | 105 ✓ |

（U(h)=18 (h ≥ 11) 自体は cross-disjointness の計算確認に依存する点は従来通り。）

## 残務・次課題

1. **cross-family 合流の全称証明**（h=7: orbit(B)=orbit(6)、h=9: orbit(A)=orbit(B)、
   h ≥ 11: pairwise disjoint）。t1(X) ≡ t2(Y) の双線形条件は高々 12 項の
   sparsed sum に帰着し、本 kit と同じ m-倍数判定で攻められる見込み。
   これが閉じれば |census(h)| = N(h)+U(h)（U = 2/8/12/18 の h 分類付き）が
   census=既知構成 (h ≤ 28) の下で全称定理になる。
2. h ≥ 17 の実際のセンサス検証は長期レーン（K1491 のチャンク手法）。
   h=17 の正しい予測値は 63（81 ではない）。

## 開発メモ

- T2 の t=(x−1)/x ケースは初版で m=0 の偶奇扱いを誤り（m=0 は偶奇制約外），
  機械検証 (h=5 の例外要素 {4,8}) で検出して訂正した。手証明の各ケースは
  機械表と突合済み。
- check.py / build.py は repo 全体が sandbox に無く未実行（K1474/K1489 先例と
  同じ開示）。

## 標準 11×11 (verdict 不消費)

本作業は単項 hyperoval レーンのみ。標準 11×11 空盤 (19 roots・二石 root {60,27}・
第三手 {100,108}・全 closure class) は全時点 UNKNOWN。

## 更新 (2026-12-01, K1497 にて)

- 残務 1「cross-family 合流の全称証明」は **K1497 で解決** (resolved_by: K1497)。定理 X: orbit(A)~orbit(B) ⟺ h∈{5,9}、orbit(B)~orbit(6) ⟺ h=7、orbit(A)∩orbit(6)=∅ (全奇数 h≥5)。系 C2: U(h)=18 (h≥11)・|census|=3φ(h)+15 が全称定理化され、本項の U(h) 表・cross-family 計算確認 (h≤61) は全称裏付けを得た。

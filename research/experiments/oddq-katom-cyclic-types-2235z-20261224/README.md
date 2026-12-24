# oddq-katom-cyclic-types (2235z fastlane, 2026-12-24)

直和型・偶重量型の K_atom がすべて cyclic 符号と置換同型であることの
構成的検証。(E_n)^k ≅「生成多項式 x^k+1」の cyclic 符号という補題
(剰余類ブロック relabel) を、実際の影例外の K_atom に適用。

## 補題 (proved・構成的)

C = (E_n)^k (k 個のサイズ n ブロック上の偶重量符号の直和) は
ブロック b・ブロック内位置 p を座標 t = k·p + b (mod nk) で relabel
すると **cyclic** になる:

- シフト t ↦ t+1 は b < k−1 でブロック b をブロック b+1 (同 p) に、
  b = k−1 でブロック k−1 をブロック 0 (p ↦ p+1) に写す —
  **ブロックを集合として置換する**。E_n は全座標置換で不変なので
  C はシフト不変 = cyclic。
- 双対は剰余類指示ベクトル (h(x) = Σ_p x^{kp} の shift) が張る。
  (x^k+1)·h(x) = x^{nk}+1 より C の生成多項式は **x^k + 1**
  (k 偶のとき repeated-root cyclic 符号)。

## 検証 (computed・有限・全語)

| q | 型 | m | ブロック | 生成多項式 | 結果 |
|---|----|---|---------|-----------|------|
| 269 | (E_5)^3 | 15 | 3×5 (weight-2 グラフ成分から自動検出) | x³+1 | shift不変 ✓ ==cyclic ✓ 双対=ブロック指示 ✓ |
| 491 | (E_3)^2 | 6 | 2×3 | x²+1 | 同 ✓✓✓ |
| 59 | (E_3)^2 | 6 | 2×3 | x²+1 | 同 ✓✓✓ |
| 233 | E_9 | 9 | — | x+1 | ==偶重量符号 ✓ ==cyclic ✓ |
| 521 | E_9 | 9 | — | x+1 | 同 ✓✓ |
| 167 | E_7 | 7 | — | x+1 | 同 ✓✓ |
| 109 | E_5 | 5 | — | x+1 | 同 ✓✓ |
| 11 | E_3 | 3 | — | x+1 | 同 ✓✓ |

- 直和型のブロックは K_atom の weight-2 語のサポートを辺とする
  グラフの連結成分として自動検出 (外部情報不使用)。
- E_m 型は全 C(m,2) 組の weight-2 語を含むことで偶重量符号と
  判定 ([m,m−1,2] の一意性・native 座標で relabel 不要)。

## 統一 (computed・31 例外)

K3216 (q=373 = QR_17^⊥・17-cycle relabel で cyclic) と K3220
(q=89 = Melas 偶重量 cyclic) を合わせると、**影例外 31 個の K_atom
はすべて明示的な古典的生成多項式を持つ cyclic 符号と置換同型**:

- E_3/E_5/E_7/E_9 (25 個) → x+1 (偶重量符号)
- (E_3)^2 (5 個) → x²+1
- (E_5)^3 (q=269) → x³+1
- q=89 → (x+1)(x⁴+x+1)(x⁴+x³+1) (Melas 偶重量)
- q=373 → QR_17 双対の生成多項式

観察 (conjectured): 今後の影例外でも K_atom は cyclic 同型になる
はずという予測的可能。3 つの機構 (偶重量 / 剰余類直和 / CRT 積 or
QR) が既知のすべてをカバー。

## ファイル

- scripts/katom_cyclic_types.py — 本体 (K_atom 構成 → ブロック
  自動検出 → 剰余類 relabel → shift 不変性 → cyclic 符号との
  word-by-word 比較 → 双対のブロック指示直交性)
- outputs/katom_cyclic_types.json — 全結果
- outputs/katom_cyclic_types.log — 実行ログ

依存は MANIFEST-dependencies.txt 参照。

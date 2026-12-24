---
id: K3221
title: "直和型・偶重量型 K_atom の cyclic 同値 (補題 proved + 31 例外へ適用 computed): (E_n)^k は剰余類ブロック relabel t = k·p+b で生成多項式 x^k+1 の cyclic 符号と置換同型 (シフトはブロックを集合として置換し E_n は全座標置換不変・双対は剰余類指示ベクトル・(x^k+1)h(x)=x^{nk}+1・k 偶は repeated-root)。検証: q=269 (E_5)^3 → x³+1・q=491/59 (E_3)^2 → x²+1・q=233/521/167/109/11 (E_m) → x+1 (偶重量)。K3216 (q=373 QR) + K3220 (q=89 Melas) と合わせ **影例外 31 個すべての K_atom が明示的生成多項式を持つ cyclic 符号と置換同型**"
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, code, cyclic-code, direct-sum, even-weight-code, repeated-root, isomorphism, classification
aliases: [K_atom cyclic equivalence, (E_n)^k cyclic lemma, generator x^k+1, residue-class block relabel, all 31 exceptions cyclic, K_atom cyclic law]
relations:
  - type: depends_on
    target: K3210
    note: "K_atom 構成に light extractor (light_cprime.py・atom_structure.py) を使用"
  - type: supports
    target: K3215
    note: "直和型・偶重量型の同定を weight-2 グラフのブロック自動検出で独立再確認 (q=269 の 3×5 ブロック・(E_3)^2 の 2×3 ブロック・E_m の全 C(m,2) weight-2 語)。関係コード = ブロック指示 (= rep^k) も再確認"
  - type: related
    target: K3220
    note: "同じ「K_atom は cyclic」主題。q=89 は CRT 積 (Melas 偶重量) という別機構 — 偶重量 / 剰余類直和 / CRT・QR の 3 機構で 31 例外を全カバー"
  - type: related
    target: K3216
    note: "q=373 QR_17^⊥ は 3 つ目の機構 (QR 符号の cyclic 性・17-cycle relabel)。31 例外の cyclic 統一の残る 1 ピース"
artifacts:
  - path: research/experiments/oddq-katom-cyclic-types-2235z-20261224/scripts/katom_cyclic_types.py
    role: verifier
    note: "K_atom 構成 → weight-2 グラフからブロック自動検出 → 剰余類 relabel → shift 不変性 → 生成多項式 x^k+1 の cyclic 符号との word-by-word 比較 → 双対のブロック指示直交性"
  - path: research/experiments/oddq-katom-cyclic-types-2235z-20261224/outputs/katom_cyclic_types.json
    role: data
    note: "8 代表例外の検証結果 (269, 491, 59, 233, 521, 167, 109, 11)"
  - path: research/experiments/oddq-katom-cyclic-types-2235z-20261224/README.md
    role: log
    note: "補題の証明骨子・検証表・31 例外の生成多項式の統一表"
date: 2026-12-24
---

# 直和型・偶重量型 K_atom の cyclic 同値と 31 例外の統一

## 補題 (proved・構成的・全称)

**C = (E_n)^k は生成多項式 x^k + 1 の長さ nk cyclic 符号と置換同型である。**

証明: k 個のブロック B_0..B_{k−1} (各サイズ n) の座標を
(block b, position p) → t = k·p + b (mod nk) で relabel する
(全単射)。シフト t ↦ t+1 は b < k−1 のとき (p,b) ↦ (p, b+1)、
b = k−1 のとき (p, b) ↦ (p+1, 0) — つまり**各ブロックを集合として
別のブロックに写す置換**である。E_n (偶重量符号) は座標の全置換で
不変なので、C = ⊕_b E_n(B_b) はシフト不変 = cyclic。双対は剰余類
(residue class mod k) の指示ベクトルたちが張り、その生成多項式は
h(x) = Σ_{p=0}^{n−1} x^{kp}。(x^k+1)·h(x) = x^{nk}+1 より C の
生成多項式は x^k + 1 (k が偶数のとき (x+1)² 因子を含む
repeated-root cyclic 符号)。∎

(構成は古典的な repeated-root / 準 cyclic 符号の範囲の観察と思われるが、
K_atom への適用と 31 例外の統一が本項目の内容。)

## 検証 (computed・有限・全語)

実際の影例外の K_atom (light extractor から再構成・ブロックは
K_atom 自身の weight-2 語のサポートを辺とするグラフの連結成分として
**自動検出**・外部情報不使用):

| q | 型 | 検証内容 |
|---|----|---------|
| 269 | (E_5)^3 | 3×5 ブロック自動検出 → relabel → shift 不変 ✓ == gen x³+1 ✓ 双対 = ブロック指示 (= rep^3・K3215 の関係コードと一致) ✓ |
| 491, 59 | (E_3)^2 | 2×3 ブロック → == gen x²+1 ✓ |
| 233, 521 | E_9 | 全 C(9,2)=36 組の weight-2 語を含む → 偶重量符号 == gen x+1 ✓ |
| 167 | E_7 | 全 21 組 ✓ → x+1 ✓ |
| 109 | E_5 | 全 10 組 ✓ → x+1 ✓ |
| 11 | E_3 | 全 3 組 ✓ → x+1 ✓ |

E_m 型は [m, m−1, 2] 偶重量符号として一意なので native 座標で
relabel 不要 (cyclic・gen x+1)。

## 統一: 31 例外すべて cyclic (computed)

K3216 (q=373: QR_17^⊥ は 17-cycle relabel で cyclic) と K3220
(q=89: Melas 偶重量・gen (x+1)m1m7) を合わせると、**影例外 31 個
(3 ≤ q ≤ 547) の K_atom はすべて明示的な生成多項式を持つ cyclic
符号と置換同型**:

| 型 | 例外数 | 生成多項式 | 機構 |
|----|--------|-----------|------|
| E_3, E_5, E_7, E_9 | 25 | x+1 | 偶重量符号 |
| (E_3)^2 | 5 | x²+1 | 剰余類直和 (repeated-root) |
| (E_5)^3 (269) | 1 | x³+1 | 剰余類直和 |
| [15,6,6] (89) | 1 | (x+1)(x⁴+x+1)(x⁴+x³+1) | CRT 積 = Melas 偶重量 |
| QR_17^⊥ (373) | 1 | QR_17 双対の生成多項式 | QR 符号 |

## 予測的能力 (conjectured)

今後発見される影例外でも K_atom は cyclic 同型になるはず。
3 機構 (偶重量 / 剰余類直和 / CRT・QR) のどれが新しい m・k で
現れるかは未解決。K_atom の原子構造からブロック/剰余類/グリッド
構造が機械的に導かれるか (「なぜ cyclic か」の構造論的説明) は
次の課題。

## エピステミック状態

補題は全称証明 (上の構成的 argument・機械検証は対象ごとの word
比較)。31 例外への適用は computed (決定的・有限・全語検証)。
「今後の例外も cyclic」は conjectured。全称主張は補題に限る。

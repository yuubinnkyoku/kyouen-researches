# D(k) の数論的構造定理と QR 必要条件（0410z 高速レーン・K2233）

2026-12-13 高速レーン 0410z セッション（scheduled task・パソコン到達不可）。

## 1. 主結果（記号証明 + 機械検証）

budget-1 モーメント掃引（K2226/K2231）の核心合同式
2A·S² ≡ −N (mod D) に出てくる3つの整数

- D = k²−5k+8（4D = (2k−5)²+7、すなわち **D = N((2k−5+√−7)/2)**
  （Q(√−7) の元のノルム））
- A = [k(k−3)/2]² − (k−2)
- N = 2n(n+1)(2n+1)/3（W₃ = n(n+1)(2n+1)/3 の2倍）

の構造を3つの定理に定式化した（証明は記号展開・機械検証は下記スクリプト）。

**Theorem A（D の素因数制限）**: D(k) の奇素因数 p ≠ 7 はすべて
(−7|p) = 1 を満たす（判別式 −7 の分裂素数）。7 | D ⟺ k ≡ 6 (mod 7)、
かつそのとき常に **v₇(D) = 1**（x = 2k−5 = 7m とおくと
4D = x²+7 = 7(7m²+1) で 7m²+1 ≡ 1 (mod 7)）。

**Theorem B（A と D の合同関係）**: **4A ≡ −8(2k−5) (mod D)**
（k² ≡ 5k−8 (mod D) のもとで k³ ≡ 17k−40・k⁴ ≡ 45k−136 なので
(k²−3k)² ≡ −12k+32 (mod D)、4A = (k²−3k)²−4(k−2) ≡ −16k+40）。
系: **gcd(2A, D) の奇部分は {1, 7} に限る**
（奇素数 p が 2A と D の両方を割るなら p | (2k−5) かつ
p | 4D−(2k−5)² = 7）。K2231 の観察「g = 2^a·7^b」の定理化。

**Theorem C（生存盤の QR 必要条件）**: b1 境界盤 (k, n_b(k)) が
モーメント条件を生き残る（∃S: D | N+2A·S²）なら、D の各奇素因数
p ∉ {7}, p ∤ N に対して **(N·(2k−5) | p) = 1** が必要。
（Theorem B より 2A ≡ −4(2k−5) (mod p) なので、合同式の可解性は
Legendre 記号 (−N·2A | p) = (−N·(−4)(2k−5) | p) = (N(2k−5)|p) に還元。）

## 2. 機械検証（`scripts/`）

`verify_identities.py`（出力 `output/identities.log`・ALL PASS）:

- I3: v₇(D)=1・gcd(2A,D) の奇部分 ∈ {1,7}・7|D ⟺ k≡6 (mod 7)
  を k=4..299,999 で検証。
- I4: D の奇素因数 p≠7 がすべて (−7|p)=1 を k=4..19,999 で検証
  （D ~ 4×10¹⁰ まで試除）。
- I5: 全3点組モーメント恒等式（Σ_all sum(τ)² = (k−2)(k−3)/2·Σt²+(k−2)S²
  等）をランダム2000集合で検証。
- I6: b2 代数（w²−Ξ = e₁²+w²−2(k−2)S²+2W₃、j=Q の同値）を
  ランダム2000ケースで検証（K2234 の基盤の交叉確認）。

`qr_theorem.py`（出力 `output/qr_theorem.log`）:

- 出版18生存盤（k=4..4,616,155）すべてが Theorem C を PASS
  （必要条件として健全＝偽陰性なし）。
- **QR 条件単独の kill 力**: k≤10⁴ の7498 b1盤のうち
  **5106盤 (68%) を QR 単独でkill**（残り2392盤が QR-pass。
  既知生存12盤はすべて QR-pass 内・整合）。
  QR-pass だが実際はkillの盤が2380個あることから、QR は強いが
  独立ではない第一段フィルタ。

## 3. エピステミクス

- Theorem A/B/C は記号証明（mod p / mod D の多項式合同）で、
  I3–I6 はその数値交叉確認。全称主張は証明に依拠し、有限検証は
  健全性確認として位置づける。
- Theorem C は**必要条件**（生存盤は PASS しなければならない）で、
  PASS しても生存は保証しない。QR-pass リストは存在主張ではない。
- 11×11 空盤には影響しない（放物線盤の計数下界の道具）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 4. ファイル

```
README.md                    本書
scripts/verify_identities.py  定理A/Bの数値交叉確認（I3-I6）
scripts/qr_theorem.py         Theorem C の18盤検証とQR-only kill力の測定
output/identities.log         ALL PASS
output/qr_theorem.log         18盤 PASS・5106/7498 kill・QR-passリスト
MANIFEST-sha256               sha256 一覧（自己を除外）
```

再実行: `python3 scripts/verify_identities.py` /
`python3 scripts/qr_theorem.py`（いずれも単一ファイル・依存なし）。

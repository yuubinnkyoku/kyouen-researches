---
id: K3134
title: "C'_even の一様ランク証明書: det(E_q) ≠ 0 を q ∈ {3,...,37} の全奇素数で厳密計算(有理数ガウス消去)し、全偶数 S(真の S と h 偶数の全ペア)を一括 kill。E_S はフル行列 E の列部分行列なので det(E) ≠ 0 ⟹ 全列部分集合が独立 ⟹ 全偶数 S で rank(E_S) = |S|。K3114 の影例外 6 個(q=11,17)は例外なく吸収し、検証範囲を q ≤ 31 から q = 37 へ拡大。Gram G = E^T E も全 q ≤ 37 で正定値(厳密コレスキー)"
kind: proposition
status: computed
topics: [geometry, algebra, verification]
aliases:
- uniform rank certificate for C'_even: E (h x h, all rows x all pairs, +-1 entries) has det(E) != 0 for every odd prime q in {3,5,7,11,13,17,19,23,29,31,37} (exact rational Gaussian elimination); since every E_S is a column submatrix of E, all column subsets are independent and rank(E_S) = |S| for every S, so no even-size S admits a +-1 solution of E_S z = 0 (K3133 Theorem ER) and C'_even holds for all q <= 37
- det values: q=3: -2, 5: 4, 7: -8, 11: 128, 13: 192, 17: -1024, 19: -4608, 23: 100352, 29: -2048000, 31: 308314112, 37: 85469691904; v_2(det E) >= h-1 (classical bound for +-1 matrices), odd parts -1, 1, -1, 1, 3, -1, -9, 49, -125, 97^2, 571^2
- Gram matrix structure (GA1): G = E^T E has diagonal h and off-diagonal h - 2*(Hamming distance of the two columns); G positive definite by exact Cholesky (GA2) for all q <= 37; off-diagonals are small (|G[P][Q]| <= 5 at q = 37, h = 19), suggesting a character-sum / Jacobi-sum route to the universal statement (U1)
- absorbs K3114's six shadow exceptions (q=11: [0,1,6,7],[0,2,6,8],[1,2,7,8]; q=17: [0,1,2,5,6,14],[0,1,3,4,6,15],[2,3,4,5,14,15]): the shadow is only a mod-2 image, these S are killed by the rank of the exact system
evidence: 厳密計算(有理数、cprime_gram.py GA2/GA3、q ≤ 37)。R2(cprime_reduce.py)は q ≤ 19 の全 S で rank(E_S) = |S| を列挙で直接確認(偶数 2,559 集合 + 奇数、欠損 0)。E の構成は模型データ抽出(cprime_data.py)に基づく。
relations:
- type: depends_on
  target: K3133
  note: "Theorem ER(正確同値)により kill ⟺ E_S z = 0 の ±1 解不在、rank(E_S) = |S| で十分"
- type: proves
  target: K3078
  note: "C'(z-kill) の偶数サイズ S(真の S と h 偶数の全ペア)を q ≤ 37 で証明(有限範囲、一括ランク証明書)"
- type: extends
  target: K3114
  note: "影証明書の例外 6 個を例外なく吸収し、認証範囲を q ≤ 31 から 37 へ拡大"
artifacts:
- path: research/experiments/oddq-cprime-rank-0300z-20261224/scripts/cprime_gram.py
  role: verifier
  note: "GA1(G 構造)・GA2(正定値性、厳密分数コレスキー)・GA3(det E 厳密)・GA4(固有値)"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/gram.json
  role: output
  note: "q ≤ 31 の結果 + q ≤ 13 の G 行列ダンプ"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/gram_q37.json
  role: output
  note: "q = 37 の結果"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/reduce_r1r2.json
  role: output
  note: "R2: q ≤ 19 全 S のランク列挙(欠損 0)"
---

# C'_even の一様ランク証明書(det E ≠ 0、q ≤ 37)

## 主張(status: computed、q ≤ 37)

q ∈ {3,...,37} の各々で det(E_q) ≠ 0(厳密計算)。K3133 の
Theorem ER により、全偶数 S(真の S と h 偶数の全ペア)の
kill が一括で従う。

## 意義

- C'_even が q ≤ 37 で閉じた。K3114 の例外 6 個を含む全偶数 S が
  例外なしの単一の行列式で認証される。
- 残る全称課題は (U1) det(E_q) ≠ 0(全奇素数 q)のみ。
  G の非対角成分が小さい(|G| ≤ 5 at q=37)ことから、
  G の成分 = 行にわたる冪剰特徴和(K3136 の HB 経由)として
  Jacobi 和評価する路線が有望。

## 根拠

- cprime_gram.py GA2/GA3(有理数厳密計算)、R2(列挙照合)。
- E の成分は模型データ(cprime_data.py 抽出、q ≤ 37)から構成。

## 限界・今後

- 有限範囲 q ≤ 37。全称証明は U1 が open。
- det の奇数部(−1, 1, −1, 1, 3, −1, −9, 49, −125, 97², 571²)に
  明示公式は見つかっていない。

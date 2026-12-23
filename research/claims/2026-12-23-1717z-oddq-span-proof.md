# Claim: (Span) の全称証明と q=23 点側 census (1717z, 2026-12-23, 高速レーン)

Status: CLOSED (K3071 として出版、K3067 の open problem を解決。
キット: research/experiments/oddq-span-1717z-20261223/、log:
research/log/2026-12-23-oddq-span-1717z.md)

1537z セッション (K3067/K3068) が残した open problem「(Span)」
(rank(G) = h = (q+1)/2 の全称証明) に着手した。

## 項目

1. **(Span) の全称証明** [完了]: 非拡散等方線に正規化基底から
   t(L) = Tr(n^{1+q} − 4N_uN_v^q)/2 ∈ GF(q) を導入 (σ・M 不変)。
   各 quadric ペア P の接線値 t_P = −(m²/2)(s_P + μ/s_P) と
   符号 ε_P = χ_q(2)s_P^{(q+1)/2} で profile が
   profile(i) − 1 = ε_P·χ_q(t − t_P) と書ける (Thm 2.3)。
   点 pencil では t は 2 次式で、頂点 ν_p = (τ_K²/2)Tr(τ²N(u)^{q−1})
   = −t_P(ζ^{label}) が label 周期 q+1 を持ち、判別式の平方性の
   パリティ因子 (−1)^{label} により点ごとの寄与の総和が恒等的に
   相消 (Thm 4.1)。よって各 t₀ の非拡散線はちょうど q²+1 本 =
   1 M-対で M-対 ↔ GF(q) は全単射。Jacobi 和と合わせて
   G = 4(qI_h − εε^T) が厳密に決まり (Thm 5.2)、rank G = h、
   det G = 4^h q^{h−1}(q−1)/2。よって (Span) は全奇素数 q で
   証明 (Thm 5.3)。K3067 Cor 16.2 (valid y = t 族・3^h・全 S 対称)
   は無条件化され、点側 census 閉形式の残条件は予想 C' のみ。
2. **機械検証** [完了]: t_span.py V1-V6 を q = 3,5,7,11,13,17,19,23
   で ALL PASS (全非拡散線の t ヒストグラム、文字公式の全 rep×
   全 pair 照合、Gram 成分照合、頂点公式とパリティ相消和の直接
   検証、判別式恒等式)。
3. **q = 23 点側 census** [完了・新規セル]: 崩壊系 (K3067 Thm A)
   による無条件計算 (y-MITM 3^12 両半 + mixed ペア集合ごとの
   符号 MITM)。有効 y の per-m 計数が t 族計数と完全一致
   (= Cor 16.2 の q=23 での無条件検証)、全 4095 個の mixed
   ペア集合が 0 符号パターン (C' の q=23 検証)、
   census = C(12, m/2) と全 m で完全一致、z-rank = 12 (full)。

## 結果 (CLOSED)

(Span) proved (全奇素数 q) + 厳密 Gram G = 4(qI − εε^T) +
q=23 点側 census セル (computed、閉形式と一致)。点側 census
完全性は「C' のみ」に還元された状態で q = 23 まで全検証済み。

## 並走

n11 battery レーン (10502/10583/7869/9498/9496/9609 の ck/takeover
群)、丸レーン (丸 324-326、K3069/K3070 使用済みを出版直前の
commit 走査で確認)、ktpi・e41 レーンに不接触。出版前に main を
再 fetch し、K3071 の空番を commit メッセージ走査・code search・
items 一覧の 3 方向で確認した。

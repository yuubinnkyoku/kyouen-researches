# Addendum: T*-IRR / NO-TIE (s=8 ep+ 交差 t* の無理数性)

- 対象: R12-UNIV (K2694) の交差 apex2×cross の t* = cot φ*
- 検証器: tstar8p.js、出力 outputs/r12-tstar8p.json (allOK true)

## §1 定式化

h(φ) := cross − apex2 = (g8−f2) − (f4+g4)。t = cot φ = A/B とおき
P_h(t) := (1+t²)^5·h(φ)|_{t=cot φ}。M = N^5 = (A²+B²)^5 = B^10(1+t²)^5 より

  P_h(A/B)·B^10 = M·h = cross_int − apex2_int (ゲーム整数差)

が恒等式 (§2 で 15 spot exact 照合)。cross_int = N·RP8 − N⁴·IMRE2、
apex2_int = 2N³·Im(z⁴) (proof.md §2 の整数形)。

## §2 P_h の因数分解 [PROVED]

記号展開 (z^k = (A+Bi)^k の binom、N = A²+B²) で

  P_h(t) = 2t^10 − 2t^9 − 24t^8 − 72t^7 + 44t^6 − 12t^5 + 40t^4 + 56t^3 − 30t^2 − 2t
         = 2t(t−1)·q8(t)
  q8(t) = t⁸ − 12t⁶ − 48t⁵ − 26t⁴ − 32t³ − 12t² + 16t + 1

係数比較 exact (tstar8p.js factOK)。15 s=8 ep+ spot (B≤40) で
P_h(A/B)·B^10 === cross_int − apex2_int を BigInt で照合、15/15 一致。

t = 0 (φ = π/2)、t = 1 (φ = π/4) は 8φ ≡ 0 (mod π/2) の原子再縮退による
自明な交差 (窓外)。窓内の交差は q8 の根として分離される。

## §3 T*-IRR [PROVED]

q8 は原始多項式で lead 係数 1 ⟹ 有理根は ±1 のみ (有理根定理)。
q8(1) = 1−12−48−26−32−12+16+1 = −112 ≠ 0、q8(−1) = 1−12+48−26+32−12−16+1 = 16 ≠ 0
⟹ **q8 は有理根を持たない**。

交差 t* ∈ (24/5, 29/6): spot (24,5) (gcd 1, sOf 8, Re(z⁸)<0) で h_int = −1,717,015,103,088 < 0、
spot (29,6) (同述語) で h_int = +510,333,440,534 > 0 (BigInt)。h の中間値定理的交叉
(h 全窓単調減少、proof.md §4) と合わせ t* ∈ (24/5, 29/6) ⊂ (4.70, 5.03)。
t* ∉ {0, 1} かつ P_h(t*) = 0 ⟹ q8(t*) = 0 ⟹ **t* は無理数** ∎

float 二分参考値: t* ≈ 4.831888995200549 (φ* ≈ 0.204372)。

## §4 NO-TIE [PROVED]

有理 spot A/B (既約) で cross = apex2 ⟺ P_h(A/B)·B^10 = 0 ⟺ A/B ∈ {0, 1}
(P_h の有理根は t ∈ {0, 1} — c0 = 0 と t=1 の係数和 0、残りは q8 根なし)。
窓 t ∈ [cot(π/15), cot(π/16)] = [4.7046..., 5.0273...] は 0, 1 を含まない
⟹ **s=8 ep+ の有理 spot では常に cross ≠ apex2**、R12-UNIV の 11 値は
全有理 spot で distinct (順位 7/8 の tie は存在しない) ∎

## §5 帰結

- K2693 (s=8 ep−) の rank 二分法 (t1, t3 無理数 ⟹ 相位判定が全有理 spot で total)
  の ep+ 側対応物: ep+ はそもそも相位 1 つ (rank 12 一様) なので、T*-IRR は
  rank 記述ではなく NO-TIE (値の distinct 性) に効く。
- 2t(t−1)q8 の構造は s=6 ep+ (K2691) の交差多項式と同型 (自明根 t ∈ {0,±1} 系の
  分離 + 窓内根の無理性)。s=10 でも交差多項式の因数分解と有理根定理が
  同一の手順で適用できる。

## §6 慣例開示

- 記号導出・照合・有理根評価はすべて BigInt exact (tstar8p.js)。
- float 値 (t* 参考値) は厳密な括り込み区間 (24/5, 29/6) の補助情報。

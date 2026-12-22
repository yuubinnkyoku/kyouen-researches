status: CLOSED (2026-12-22, fast lane 2106z セッション・lambda40 xcheck)
kind: verification
kit: research/experiments/lambda40-xcheck-comp-2106z-20261222/
（xcheck_comp40.py = K2848 機械壁への独立アルゴリズム検証。Kit の
反復微分ルート（pderiv^r + peval）に対し、合成経路（Taylor shift:
LET[p](B0+u) の係数 d_k を (b+u)-環上の Horner 係数演算で直接構成
・pderiv/peval 不使用・LETDER[p][k] = d_k·k!·(−1)^k/ALPHA^k）で全導関数
表を再計算。共有入力は e40 キット（K2844）公刊の LET[p]・B0・ALPHA
（prec130 exec）のみ。run1/run2 byte-exact・MANIFEST-sha256 5 ピン・
e40fortieth.py 同梱（lambda40 キットと同一 blob）でキット自己完結）。
prior: K2848（lambda40）の機械壁（拡張列 20 本 + Λ₄₀）の強化。
claim: research/claims/2026-12-22-2106z-lambda40-xcheck-claim.md
（出版時に最新 main で K2849 空番を再確認済み・search_commits で
K2849 照合 0 件（出版開始時点）・出版中のヒットは自レーンの
コミットのみ）。

## 結果

**K2848 機械壁の独立アルゴリズム検証 — 全 3 検査 PASS**:

1. **Kit 全導関数表 361/361 列**（LETDER[p][r]・r = 1..min(p, 40−p)・
   p = 1..40）が合成経路で ≥120 文字再現（最悪 127 文字 @ (p,r) = (19,7)
   = prec130 演算床どおり）。
2. **n=41 級拡張列 20/20 本**（(p, 41−p)・p = 21..40）が pderiv 拡張
   経路と ≥120 文字一致（最悪 127 @ ER⁽⁴⁾・EU′ は 131・EB⁽²⁰⁾ は 130）。
3. **Λ₄₀ が合成経路ベースの導関数表 + 独自 dmultisets 実装で再計算され、
   公刊 prec130 文字列と 130 文字（全長）一致**。

K2848 の 20 列定量予言（e41 キットへの最初のゲート）は、prec62 クロス
チェック（K2848・同一アルゴリズム・異精度・58 文字一致）と合わせて
**精度独立 + アルゴリズム独立の二重検証済み**になった。

## 範囲の明示（過大主張しない）

- 共有入力 LET[p]・B0・ALPHA の独立性は主張しない（定数は e40 キット
  のもの）。
- 数値独立検証（d₄₀ = −e41・e41 閉形式との照合）は引き続き e41 キット
  課題（K2845 ピン −564416036114.92 は弱）。

## 次課題

e41 キット（NMAX=41・重い・別セッション級）: ①20 列定量予言の再現
（最初のゲート・本検証で予言の健全性は前倒し確認済み）→ ②e41 閉形式
昇格 → ③d₄₀ = −e41 で Λ₄₀ 数値独立検証。dbg_dform41 はその後
（dform-e40-final.txt が回帰ピン）。

---
id: K3135
title: "Theorem OF: odd-full(h 奇数 ⟺ q ≡ 1 mod 4、S = 全ペア)の行方程式系は負の mod-4 ロック z_a z_b = −u_{τ_j} の下で接線和が厳密に 0 に潰れ、対角成分 0 の ±1 行列 F へ正確に同値(必要十分、全奇素数 q ≡ 1 mod 4 で proved)。det(F_q) ≠ 0 を q ∈ {5,13,17,29,37} で厳密計算し kill を認証。あわせて K3114 キットノート §5.3「h 奇数の全ペアは Theorem OK で閉じ済み」は誤帰属(OK の仮定は S ≠ 全ペア)であることを訂正"
kind: proposition
status: proved
topics: [geometry, algebra]
aliases:
- Theorem OF (odd-full exact reduction): for q = 1 mod 4 (h odd), S = all pairs: every row is a T-row with h-1 even secant terms, so the row equation forces the tangent sum = 0, i.e. the NEGATIVE lock z_a z_b = -u_{tau_j}; under the lock the tangent contribution vanishes EXACTLY (Delta_a z_a + Delta_b(-u z_a) = Delta_a z_a (1 - Delta_b^2) = 0), so solvability is equivalent to F z = 0 over the free per-pair signs, where F[j][tau_j] = 0 (hollow diagonal) and F[j][P] = delta_{P,j} c(P,j) with c = 1 if c_P(j) = i_P else -u_P
- certificate: det(F) != 0 (exact rational computation) for q in {5, 13, 17, 29, 37}: values 2, -2, 1444 = 2^2*19^2, 8201250 = 2*3^8*5^4, 3593566374 = 2*3*24473^2; hence the odd-full system is killed for all q = 1 mod 4 up to 37
- correction: K3114 kit notes/mod4-shadow.md section 5.3 states the h-odd full set is closed by Theorem OK - this is a misattribution (OK requires S != all pairs, no P* outside S exists); the odd-full case was open until Theorem OF + det(F) != 0 closed it for q <= 37 (empirically it was covered by the DFS killed_all = True, q <= 31)
- machine verification (cprime_full.py): OF1a (row equation solvable implies negative lock, full 2^{2h} enumeration per row, q = 5,13,17, zero violations), OF1b (under all locks row equation iff F row = 0, same enumeration, zero violations), OF3 (no +-1 solution of the original system nor of F z = 0, full enumeration q = 5,13,17 for the original and q <= 29 for F)
evidence: 証明はキット notes/cprime-rank-proof.md §3(整数論証のみ、q に依らない)。det(F) は有理数厳密計算(q ∈ {5,13,17,29,37})。OF1a/OF1b は独立実装による全列挙照合。
relations:
- type: depends_on
  target: K3108
  note: "Lemma R・記号設定を引き継ぐ。Theorem OK は |S| 奇数かつ真の S のみをカバーし、odd-full は本項目が初めて閉じた"
- type: proves
  target: K3078
  note: "C'(z-kill) の最後未解決ケース(odd-full)を q ≤ 37 で証明。K3108(奇数・真の S、全称)+ K3134(偶数、q≤37)+ 本項で C' は全 S・全 q ≤ 37 で証明済み"
- type: related
  target: K3114
  note: "§5.3 の誤帰属の訂正(全ペア・h 奇数は Theorem OK の適用外)"
artifacts:
- path: research/experiments/oddq-cprime-rank-0300z-20261224/notes/cprime-rank-proof.md
  role: proof
  note: "Theorem OF の導出(§3)、誤帰属訂正、OF1/OF2/OF3 検証設計"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/scripts/cprime_full.py
  role: verifier
  note: "OF1a/OF1b(同値性全列挙)・OF2(det F 厳密)・OF3(全数探索)"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/full_odd.json
  role: output
  note: "q = 5,13,17,29 の結果"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/full_odd_q37.json
  role: output
  note: "q = 37 の結果"
---

# Theorem OF: odd-full の正確な帰着と訂正

## 命題(status: proved、全奇素数 q ≡ 1 mod 4)

1. **帰着(Theorem OF)**: odd-full の行方程式系は、負の
   mod-4 ロックの下、対角 0 の ±1 行列 F へ正確に同値(全称)。
2. **証明書(有限)**: det(F_q) ≠ 0 を q ∈ {5,13,17,29,37} で
   厳密計算(全て非ゼロ)⟹ odd-full は q ≤ 37 で kill。

## 訂正

K3114 キット notes/mod4-shadow.md §5.3「h 奇数の全ペアは
奇数サイズなので Theorem OK で閉じ済み」は誤帰属。
Theorem OK の仮定は |S| 奇数かつ **S ≠ 全ペア** であり、
S = 全ペア には適用できない(P* ∉ S が存在しない)。

## 意義

- K3108(奇数・真の S、全称)+ K3134(偶数、q ≤ 37)+
  本項(odd-full、q ≤ 37)により、**C'(z-kill) は全 S・
  全 q ≤ 37 で証明済み**。全称証明は 2 つの行列式非消滅
  (U1: det(E) ≠ 0 ∀q、U2: det(F) ≠ 0 ∀q ≡ 1 mod 4)に
  正確帰着した。

## 根拠

- 証明: キット notes/cprime-rank-proof.md §3。
- 検証: cprime_full.py OF1a/OF1b(q=5,13,17 全列挙、違反 0)、
  OF3(元系・F 系とも ±1 解なし)、OF2(det F 厳密)。

## 限界・今後

- det(F) の全称非消滅 (U2) は open(有限検証 q ≤ 37)。
  F は対角 0 の ±1 行列で、E と同様に冪剰特徴和の構造解析が
  次の路線。

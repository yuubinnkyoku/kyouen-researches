# Claim: ktpi 真候補集合フルレンジスイープ j=41..1300 — 0333z 2026-12-23

Status: CLOSED (complete; all outputs and docs published)

高速レーン 0333z セッション。K2857 次回レジューム項目 (1) を完了した。

## 主張

公刊 hi スイープ (C=16, 対角族 (2m+1)k//8 ± 3 打ち切り) の全範囲
j=41..1300 (1260 メンバー) を、K2857 が特定した真の候補集合
(C=20, 対角族 round((2m+1)ρ/4) ± 3, 0250z キット
diag_sweep_dual.py mode "true" 不改変) で全域再掃きした結果:

1. **全 1260 メンバー NOFAIL・FAIL-cand 0** [COMPUTED]。
   verdict は公刊 hi と全メンバーで同一 (diff 0)。tt_pair も全メンバー
   同一 (C=20 軸族拡張は minTT を変えない)。K2857 の打ち切り
   アーティファクト発見後に証拠基盤が欠陥候補集合に載っていた
   「厳密スイープ j≤1300 全 NOFAIL」は、真の候補集合の下で再成立。
   (no-resumption 全 j≥41 は引き続き [CONJECTURE]・verdicts 不消費・
   11×11 空盤 UNKNOWN 不変)
2. **勝者窓の全域構造マップ** [COMPUTED]: shadow 746 / diag-shared 514
   (diag 勝ちは全て span-1)。24 連続 run = 各プラトーサイクル 4 hump
   帯。各サイクル最初の diag 勝ち = j 266, 492, 718, 944, 1170
   (226n+40, n=1..5) を全域で再確認。
3. **b_n(true) bracket** 5 個すべてが √2/8 を含む (0250z の break
   領域 bracket と完全一致・両端は n とともに単調増加)。
4. **W 公式** W = 2N^k sin(π/4+|ᾱ|)sin(span·φ) が 514 diag 勝ち窓
   すべてで relW ≤ 1.777e-15 (0250z 検証 41 レコードの 12.5 倍)。
5. **D-winner 0** (公刊「no window is a D-winner」状態と同一)。
6. **決定性**: j=41, 452, 1170 の 2 回実行が byte-identical。

## エビデンス

- 実験: research/experiments/ktpi-true-sweep-full-0333z-20261223/
  (9 チャンク slim 1260 レコード + true_full_analysis.py による
  検証出力 A〜E + 決定性 6 レコード + MANIFEST-sha256)
- K item: K2858 (kind computation, status computed, extends K2857/K2675)
- Log: research/log/2026-12-23-true-sweep-full-0333z.md
- Stake: research/claims/2026-12-23-0333z-ktpi-true-sweep-fullrange-stake.md

## 計算と主張の区別

- 全数値は [COMPUTED] (有限完全列挙 j=41..1300・決定性検証済み)。
- 構造解釈 (4 hump 帯・226n+40・bracket の √2/8 含有) は
  [COMPUTED] 観測 + K2857 [PROVED] 理論との整合確認であり、
  新しい全称定理の主張は含まない。
- no-resumption 全 j≥41 は [CONJECTURE] のまま。

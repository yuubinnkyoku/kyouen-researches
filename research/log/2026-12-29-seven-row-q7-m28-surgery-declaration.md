# 2026-12-29 seven-row q7 7x28 witness surgery — single-owner declaration (fast lane, 0530z instance)

## 宣言

(7,7) 前線 7x28 に対して、witness surgery (高速レーン) を開始する。
単一オーナー制。この宣言より後の同レーン作業はこの宣言の所有権に従う。
所有者が publish なく消失した場合は RELEASED (m26 takeover と同じ規則)。

## 既知の状況 (最新 main 確認済み)

- M_{7,7} ∈ [28,708]: 7x27 は SAT (41石 witness, rows [6,6,6,5,6,6,6],
  class {3} krow=3:5 minpos=0, dual-verified,
  `research/experiments/seven-row-q7-m27-class-split-20261128/output/w77_27.json`,
  completion d22d0587)。前線は 7x28。
- 7x28 には既存の SAT-side 宣言が3つある (2026-11-28:
  class-split / classes012 / deep-deficiency)。いずれも CNF-kissat レーンで
  本レーン (surgery) とは手法が disjoint。それらの所有権は侵害しない。
- 2026-11-15 の surgery は m=27 (m=26 seed から) のみで、m=28 (m=27 seed から)
  は未着手。m=27 witness は m=26 witness と sd=34 (>= 17手) 離れており、
  m=27 seed の近傍は新しい空間。

## 手法 (このセッションで確立済みの (7,8) m26 kit と同一機械)

- `surgery.js` / `phase2c.js` / `ab.js` + pinned `sat.js`
  (sha256 fcc0cfd8… — q7 m27 kit の pin と byte-identical、
  (7,8) m26 kit の pin とも同一ファイル)。
- seed: m=27 witness の 7x28 への全8配置 (4反射 x dx∈{0,1})。
  盤対称でちょうど2クラス: A = {id@0, H@1, V@0, HV@1} (未ブロック (27,3)),
  B = {id@1, H@0, V@1, HV@0} (未ブロック (0,3))。
  全配置 safe・未ブロックセルはちょうど1個 (欠損行 y=3 の空き列側) —
  7x28 class-split 宣言の開示と一致を確認済み (今回の census で再生成)。
- 較正: native 7x27 census が dual-verified witness と bit-exact 一致
  (safe, maximal, unblocked [], 22 blockers, rows [6,6,6,5,6,6,6])。
- 計画: (1) 1-move (2編集) surgery 両クラス完全探索、(2) 2-move (4編集)
  連続安全 surgery 両クラス完全探索 (fast decider + A/B 検証 + pinned
  verifyConfig 最終決定、MISMATCH guard)。
- 前回 (7,8) m26 と同じく、jump pair (両手単独 unsafe / jointly safe) は
  対象外、3手以上は未着手。

## 非主張

- 編集距離バウンドのみ。7x28 の witness 不在は主張しない
  (M_{7,7} ∈ [28,708] は不変)。
- 11x11 空盤は常に UNKNOWN。verdicts 不消費。WIN/LOSS 判定は chain owner
  専権。conflict counts は bookkeeping。

## 宣言時 HEAD

55b3a13b (本セッションの (7,8) m26 surgery part 2 完了コミット)。

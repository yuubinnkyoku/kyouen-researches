# 2026-12-20 2035z claim: famD/famC 永久性の全称決定 (fast lane s11)

## Status: OPEN → CLOSED

K2743 (FAMDRIFT) の寿命表で「永久型の候補」とされた famD ep−（k=7..30
全出現）と famC ep+（k=11..30 全出現）について、通過型 vs 永久型の判定を
完結させる。事前主張（手証明 + 機関認証で確定予定）:

- (A) famD は ep− 窓にちょうど 1 根を持つ（全偶数 s = 2k−2 ≥ 12、k ≥ 7）。
  D′(θ) = s·g(sθ) + 2f(2θ) + (s+2)f((s+2)θ) ≥ s−2 > 0 で厳密増加、
  端点符号 D(θ_lo) < 0 < D(θ_hi) = 2−2cos(π/s)。
- (B) famD は ep+ 窓に根なし（D⁺ 厳密増加・左端 2−2cos(π/s) > 0）。
- (C) famC は ep− 窓に根なし（dD⁻/dε < 0 が全区間で厳密・右端
  D⁻(εmax) ≥ 3a²(1−7a/36−337a²/1152) > 0、a = π/(2s+1)）。
- (D) famC は ep+ 窓に根を持つのは s ≥ 20（k ≥ 11）のみ。右端値
  1+cos(b/2)−sin(b/2)−2cos(5b/2)（b = π/(2s−1)）が s=18 で +4.27e-3、
  s=20 で −6.58e-4 と符号反転（カミソリ級）。デビュー k=11 が閉形式から
  定量的に予言される。
- (E) 根の漸近: ε*·s² → π²/2（famD）・π²（famC）。
  機械括弧 famD (π²/(2s²)(1−π/s), π²/(2s²)) s ≤ 400・
  famC (π²/s², π²/s²(1+3π/s)) 20 ≤ s ≤ 400。

検証: BigInt 区間演算（方向付き丸め・scale 2^160・剰余つき π/sin/cos）で
端点 s ≤ 1000・括弧 s ≤ 400・famC ep− 導関数 8 分割全区間・
単調性原料 s ≤ 100・roots s ≤ 120・enum は K2743 寿命表と完全一致。
決定性 2 回 byte 一致。

K 番号: **K2746**（K2745 は 2000z s54-prescan が使用予定のため譲り、
push 直前に空きを再確認）。成果物:
- research/experiments/famdc-permanent-2035z-20261220/（PROOF.md, permd.js,
  README.md, MANIFEST-sha256.txt, outputs/×3）
- research/knowledge/items/K2746-famdc-permanent.md
- research/log/2026-12-20-famdc-permanent-2035z.md

11×11 空盤等の game-level 主張は本件と無関係。verdicts 不消費。

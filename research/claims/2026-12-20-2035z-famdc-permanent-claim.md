# 2026-12-20 2035z claim: famD/famC 永久性の全称決定 (fast lane s11)

## Status: OPEN → CLOSED

K2743 (FAMDRIFT) の寿命表で「永久型の候補」とされた famD ep−（k=7..30
全出現）と famC ep+（k=11..30 全出現）について、通過型 vs 永久型の判定を
完結させた。主張（手証明 + 機械認証で確定）:

- (A) famD は ep− 窓にちょうど 1 根を持つ（全偶数 s = 2k−2 ≥ 12、k ≥ 7）。
  D′(θ) = s·g(sθ) + 2f(2θ) + (s+2)f((s+2)θ) ≥ s−2 > 0 で厳密増加、
  端点符号 D(θ_lo) < 0 < D(θ_hi) = 2−2cos(π/s)。
- (B) famD は ep+ 窓に根なし（D⁺ 厳密増加・左端 2−2cos(π/s) > 0）。
- (C) famC は ep− 窓に根なし（dD⁻/dε < 0 が全区間で厳密・右端
  D⁻(εmax) ≥ 3a²(1−7a/36−337a²/1152) > 0、a = π/(2s+1)）。
- (D) famC は ep+ 窓に根を持つのは s ≥ 20（k ≥ 11）のみ。右端値
  1+cos(b/2)−sin(b/2)−2cos(5b/2)（b = π/(2s−1)）が s=18 で +4.2724e-3、
  s=20 で −6.5825e-4 と符号反転（カミソリ級・マージン 6.6e-4）。
  デビュー k=11 が閉形式から定量的に予言される。
- (E) 根の漸近: ε*·s² → π²/2（famD）・π²（famC）。
  機械括弧 famD (π²/(2s²)(1−π/s), π²/(2s²)) s ≤ 400・
  famC (π²/s², π²/s²(1+3π/s)) 20 ≤ s ≤ 400。

検証: BigInt 区間演算（方向付き丸め・scale 2^160・剰余つき π/sin/cos）で
certify allOK: true（16,118 checks・0 failures・端点 s ≤ 1000・括弧 s ≤ 400・
famC ep− 導関数 8 分割全区間 + s ≤ 100 直接 64 分割交叉確認・決定性 2 回
byte 一致）・roots 2 分法厳密包含 s ≤ 120・enum float 交叉確認で K2743
寿命表と完全一致（famD ep− k=7..30・famC ep+ k=11..30・他窓は空）。

## CLOSED: 成果の確定記録

- K item: research/knowledge/items/K2746-famdc-permanent.md
  （kind: theorem, status: proved, extends K2743/K2719, depends_on K2701）。
  K2745 は 2000z s54-prescan が使用予定のため K2746 を使用（push 直前に
  空き再確認済み）。
- kit: research/experiments/famdc-permanent-2035z-20261220/
  （PROOF.md = 手証明・permd.js = 検証器・README.md・MANIFEST-sha256.txt・
  outputs/×3）。fetch-back 検証: 全 10 ファイル git blob SHA 一致。
- log: research/log/2026-12-20-famdc-permanent-2035z.md
  （区間相関膨張 2 件の修正経緯・fmtIv 小数部バグの切り分けを含む）。
- エピステミック状態: (A)〜(E) は手証明（全称）+ 独立機械認証（有限範囲）。
  game-level 主張（11×11 空盤等）には言及しない。verdicts 不消費。
  check.py/build.py 未実施（repo checkout なし・慣例開示）。
- 次課題（未 stake）: famB 通過型（ep− 寿命 k=10..13 で消滅）の全称証明・
  F_j ladder 参入間隔（約 4〜5k）の閉形式。

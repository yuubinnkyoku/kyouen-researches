# tlgap-0110z-20261221 — T_lo > T_hi 全称証明（PHASE-GAP 分解）

Session: 0110z 2026-12-21 (fast lane s11)。K2753 次課題1。
K2753 の PHASE-EXACT で定義された2閾値 T_lo, T_hi（r 非依存）について
T_lo > T_hi を全有効 (j,k)（k ≥ 3・0 ≤ j ≤ k−3・実メンバー存在域
k ≥ 2j+5 を含む）で全称証明する。

## 主成果

- **定理 T-GAP [PROVED・全称]**: T_lo − T_hi > (19093/5250)·δ > 0、
  δ = π/((4k−4)(4k−3))。証明は初等三角（積和公式）+ 有理定数不等式のみ。
- **PHASE-GAP 分解**: D = 2[c1·sin(kδ) + c2·sin(mδ) − c3·sin(δ)]、
  m = k−j−2、c1, c2 ∈ [√2/2, 1]、c3 ∈ (0, √2/2)。全寄与が δ の定数倍に
  落ちるため k+m ≥ 4 の粗い評価で全域正。
- **中間の m-form**: T_lo = cos(π/4−2u)+sin(π/4−(3/2)u)+sin(π/4−2mu)・
  T_hi = cos(π/4−2t)+sin(π/4−2t)+sin(π/4−2mt)（t−(3/4)u = kδ は正確な有理恒等式）。
- **系 [ASYMPTOTIC]**: D/δ → √2k + 2m·cos(π/4−(m/k)(π/2)) − √2。
  j=0 で √2π/(8k)（K2753 漸近と一致）・j=k−3 で √2π/(16k)（全域最小）・
  j~k/2 の plateau（比 1.138）の正体は c2 → 1。

## ファイル

- `PROOF.md`: 手証明（m-置換 → 2項形式 → 3括弧の和積 → 角度域多項式 →
  定数鎖）。全ステップに機械検証指示。
- `tlgap.js`: 認証スクリプト。モード [0] identity-float・[1] identity-exact
  （2^160 固定小数点 BigInt 区間・方向付き丸め）・[2] chain-exact
  （全定数・P1..P4 多項式・per-(k,j) 厳密鎖 48,045 点）・[3] census-float・
  [4] asymptotic。決定的（Date/random/env 不使用）。
- `outputs/tlgap-results.txt`: 最終実行出力（ALL OK・2 回実行 byte 一致）。

## 実行方法

```sh
node tlgap.js          # 全モード（約 22 秒）
node tlgap.js 2        # chain-exact のみ
```

## 結果概要（最終実行）

- mode[0]: max |h/√2−(cos−T)| = 1.110e-15・max |T−m-form| = 8.882e-16・
  max |D_direct−D_decomp| = 1.081e-15（k=3..300 全 j 44,551 ペア + 大 k）。
- mode[1]: 10 spot の厳密区間一致（幅 ≤ 4.71e-29 < 1e-20）。
- mode[2]: 全定数 OK・P1..P4 OK（k=3..2000 全数検査込み）・
  per-(k,j) 48,045 点の厳密鎖 slack > 0（min 6.946e-5 at (1997,2000)）。
- mode[3]: census 違反 0（negatives=0・bound violations=0）。
  min D = 4.635e-4 at (0,1200)（j ≤ 64 帯の census 内）。
- mode[4]: 漸近比 → 1.000000..1.000001（k=10⁴..10⁶）。

## エピステミック状態

- 定理 T-GAP は [PROVED・全称]。恒等式は [PROVED]（純代数）。
  漸近系は [ASYMPTOTIC]。
- K item: `research/knowledge/items/K2754-tlogt-universal.md`（proposition/proved）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

# 2026-12-22 F_q 有理直線数も gcd(d,360) 型不変量 (新ゴール round 66)

前ラウンド: `research/log/2026-12-22-cubic-e8-sampling-vacuous.md` (K3014)。

## やったこと

- **`gcd_line_invariants.py`** (新規): F_q 有理直線数
  L_d(c) = Σ_{ℓ|d} ℓ·c_ℓ(c) = c₁(target_d(c)) が gcd(d,360) のみに依存することを示し、
  67 fields (62 tower + 5 missing)・2412 rows の保存済み n_lines と全照合 → 不一致 0。
  24 型の直線数ヒストグラムを確定。ヒストグラムの「27」の数は K3006 の n27 と全 24 型一致。
- 途中で formula を target class の cycle type から計算する誤りを一度やり、188 不一致 →
  base class の cycle type + ℓ|g に修正して 0 不一致 (正しい fixed-point formula)。
- **K3015** 追加。K3003/K3006/K3008 に追記。

## 結果

- 直線数も gcd 型不変量: 例 g=1 {0:14,1:11,2:2,3:5,5:2,9:1,15:1}, g=2 {0:12,1:2,2:4,3:6,7:3,9:7,27:2},
  g=360 {27:36}。
- 理由: 27 直線置換のサイクル長 | クラス位数 | 360 → ℓ|d ⇔ ℓ|gcd(d,360)。

## 検証

- ゲート GCDLINE/* 2、テスト GcdLineInvariantsTests 2、全ゲート再実行。lead 計算 (subagent なし)。

## ファイル

- 新規: `gcd_line_invariants.py`, `output/gcd_line_invariants.json`, `output/gcd_line_invariants.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K3006, K3008
- 知識: `K3015`

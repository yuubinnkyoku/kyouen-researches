# 2026-12-22 K3013 の E8 サンプリングは vacuous — 撤回 (新ゴール round 65)

前ラウンド: `research/log/2026-12-22-cubic-rationality-correction-e8.md` (K3013)。

## やったこと

- K3013 の W(E8) サンプリング (char poly 比較) が原理的に無意味であることを発見:
  有限群の有理表現では gcd(m,|g|)=1 の m について char poly(g^m)=char poly(g) が常に成立
  (固有値は 1 の冪根で Galois 安定; ζ→ζ^m は Galois 自己同型)。
- **`e8_invariant_vacuity.py`** (新規): 実例として A5 (非 rational, K3009) の 5 点置換表現で
  60 元・gcd(m,|g|)=1 の 152 組の char poly を比較 → 不一致 0。
  よって char poly テストは非 rational 群も通す (vacuous)。
  output/e8_invariant_vacuity.json (checks 4 all True)。
- **K3014** 追加 (kind verification, status verified; relation refutes K3013)。
  K3013 に撤回の追記。**E8 は未判定のまま・証拠なし**。

## 結果

- K3013 の E8 サンプリング: 撤回 (vacuous)。
- W(E8) rationality: 未判定 (証拠なし)。
- 全数計算による K3010–K3012 の結果は有効。

## 検証

- ゲート E8VAC/* 2、テスト E8VacuityTests 2 個、全ゲート再実行。lead 計算 (subagent なし)。

## ファイル

- 新規: `e8_invariant_vacuity.py`, `output/e8_invariant_vacuity.json`, `output/e8_invariant_vacuity.log`
- 更新: `run.py`, `test_sixer.py`, K3013
- 知識: `K3014`

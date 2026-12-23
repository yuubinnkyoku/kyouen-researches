# 2026-12-22 非 rational な W(H4) での gcd 型性の失敗の定量化 (新ゴール round 68)

前ラウンド: `research/log/2026-12-22-cubic-class-function-gcd.md` (K3016)。

## やったこと

- **`h4_gcd_failure.py`** (新規, 2.4 s): W(H4) を再構成 (120 根, 14400 元, 34 類) し、
  34 類代表の class map signature を d=1..120 で計算。
  - distinct signature **18 種** (τ(60)=12 より多い)。
  - sig(d)=sig(gcd(d,60)) の失敗 d = **48 個**; 最小明示反例 **d=1 vs d=7** (gcd=1)。
  - 対照: rational W(E6) は d=1..360 で 24 型 = τ(360) (K3003)。
  - output/h4_gcd_failure.json (checks 5 all True)。
- **K3017** 追加。K3003/K3009/K3011/K3008 に追記。

## 結果

- 非 rational W(H4): gcd 型性が実際に破れる (18 sigs vs 12; d=1 vs 7)。
- これは K3009 の同値「gcd 型性 ⇔ rational」の非 rational 側の具体的現れ。

## 検証

- ゲート H4FAIL/* 2、テスト H4GcdFailureTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `h4_gcd_failure.py`, `output/h4_gcd_failure.json`, `output/h4_gcd_failure.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K3008, K3009, K3011
- 知識: `K3017`

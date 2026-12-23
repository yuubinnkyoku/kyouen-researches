# 2026-12-22 gcd 型 signature 統計 (small groups + W(H3)) (新ゴール round 69)

前ラウンド: `research/log/2026-12-22-cubic-h4-gcd-failure.md` (K3017)。

## やったこと

- **`gcd_signature_statistics.py`** (新規, 0.36 s): K3009 の small groups 23 群 + W(H3) の
  計 24 群で、d=1..exp(G) の class-map signature を計算。
  - rational 12 群: gcd 型性が全 d で成立 (failure 0), #signature = τ(exp)
    (S6 12=τ(60), W(B4) 8=τ(24), W(D4) 6=τ(12), ...)。
  - 非 rational 12 群: failure>0, #sigs > τ(exp) (A5 12 vs 8 failure 12; A6 18 vs 12 failure 24;
    W(H3) 12 vs 8 failure 12; D5 6 vs 4 failure 4; ...)。
  - output/gcd_signature_statistics.json (checks 4 all True)。
- **K3018** 追加。K3008/K3009/K3017 に追記。

## 結果

- rational ⇔ gcd 型性成立 ⇔ #signature = τ(exp) が 24 群で整合 (K3017 の H4 も非 rational 側)。
- 群数: rational 12 (S2..S6=5, D3,D4,D6=3, W(B2..4)=3, W(D4)=1);
  非 rational 12 (A3..A6=4, D5,D7..D12=7, W(H3)=1)。

## 検証

- ゲート GCDSIG/* 2、テスト GcdSignatureStatisticsTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `gcd_signature_statistics.py`, `output/gcd_signature_statistics.json`, `output/gcd_signature_statistics.log`
- 更新: `run.py`, `test_sixer.py`, K3008, K3009, K3017
- 知識: `K3018`

---
claim_id: claim-2026-12-25-0050z-oddq-kfactor-rho-dim
session: 2026-12-25 0050z fastlane (4th half)
status: CLOSE
created: 2026-12-25
items: [K3232]
---

# claim: K3232 k-factor rho dim formula

## 出版内容

K3232「k因子grid積のρ次元公式（任意互いに素パリティ・k≥2）」:
- 主張1: dim G = Σdim_r − Σρ_r + max ρ_r・
  ρ_r = val_{x+1}((x^{n_r}+1)/g_r)（証明つき・Step 1-7）。
  K3231がopenとして残した k≥3 混合パリティの因子レベルdim公式の解決。
- 主張2: 系として dim K = Σρ − maxρ（k≥3ではペア積でない「和から最大
  を引く」形）。k=2でκ1κ2（K3231）・全奇数でK3229のe式に正確に帰着。
- census 1160/1160（k=2/3/4・15タプル・N≤210・零/全符号込み）ALL PASS・
  e式は全奇数タプルで失敗0（有効範囲=奇数の再確認）・κ式回帰248/248・
  決定的（再実行同一sha256）。

## 検証手順

1. research/experiments/oddq-kfactor-rho-dim-0050z-20261225/ の kit を
   クローンして cd outputs && python3 ../scripts/kfactor_rho_dim_verify.py
   を実行。期待: RESULT: ALL PASS・exit 0・~0.6s。
2. outputs/kfactor_rho_dim_verify.json が MANIFEST-sha256 の値と一致するか
   確認。
3. 証明（kit README Main theorem + Step 1-7・特に Step 5 の類の非交差と
   Step 7 の deg w_r = dim C_r 恒等式）を独立に読んで検証。
4. 特殊化の確認: k=2でκ式・全奇数でe式に帰着することの手計算確認。

## CLOSE 条件

- census 再実行が ALL PASS で、JSON sha256 が MANIFEST と一致し、
  証明 Step 1-7 にギャップがないこと。

## 備考

- 同一セッション（0050z）の第3ハーフK3231のopen問題を直接解決した成果。
  K3231の予想（「単純なκの積にはならない見込み・包含除去の別解析」）に
  対し、正解は両者でない「sum minus max」形。
- 11x11 の状態は UNKNOWN のまま（verdicts は消費していない）。
- openとして残る: gcd≠1境界（K3223）・k≥3カーネルの符号構造。

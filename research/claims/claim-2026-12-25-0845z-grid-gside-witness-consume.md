---
claim_id: claim-2026-12-25-0845z-grid-gside-witness-consume
session: 2026-12-25 0845z fastlane
status: CLOSED
created: 2026-12-25
items: [K3248]
---

# claim: g側witness判定式・消費単調性・普遍修復可能性・クラス不変性（K3248）

## 目標

K3244 open「TIGHTのwitness集合のより閉じた特徴づけ（どのg_rの組が
素数pを喪失させるかのg側からの判定式）」を解決し、K3245 GENのmg条件
との統一を図る。あわせてK3246 open「衝突クラスでのTIGHTの挙動」を
解決する。

## 主張（仮番号 K3248）

1. **TOPPAIR**: 素数pのwitnessはp-topペア
   （min(v_p(n_r), v_p(n_s)) = v_p(G)）でしか起こらない。
2. **GSIDE-2**: v₂(ord(τ|_K)) = A ⟺ ∃φ・2-topペアで
   min(w[φ][r], w[φ][s]) ≥ 2^{A−1}+1（w = v_φ(cof) = 2^{v₂(n)} − v_φ(g)）。
   第二最大座標の予算はちょうど2^Aなのでgはφ深さの半分未満しか消費できない。
3. **GSIDE-ODD**: 奇素数pはv_p(d_φ) = E_pなるφがp-topペアで
   両cofactorに生存すればwitness。
4. **GSIDE-TIGHT**: tight ⟺ Gの各素数がwitness。判定は(n, u)のみで
   cofactor構築不要。per-prime精確値もuのみで予測。
5. **MONO**: g'_r | g_r（脱消費）なら ord(g) | ord(g') かつ mg(g) ≤ mg(g')。
   位数とmgは消費に整列単調（トレードオフなし）・tight集合と{mg ≥ t}は
   割り算上集合・C1 = MONO + FULL。
6. **REPAIR**: 喪失素数の候補集合は非空（p=2はx+1・奇素数はΦ_{p^{E_p}}因数）。
   全ての素数喪失は消費損失で、最小脱消費量が有限で明示計算可能。
7. **CLASS-INV**: tightnessは(加群類, n)の関数。K3246衝突クラス内では
   ord・tightness・喪失素数は同一、ペア順位割り当てのみが異なる
   （A/B: ord 3・G 12・喪失{2}・ペア順位(3,1,1) vs (1,3,1)）。

## 検証

- 5807ケース（core 3728 + ext 2072 + A/B 2 + worked examples 5）
  ALL PASS・fail 0・決定的（byte-identical再実行2回）・stdlibのみ・約0.8秒。
- 位数3ルート一致（pairwise cof・ann閉形式・uのみg側予測）5807・
  per-prime witness予測・tight予測5807全一致・MONO 5326+5327ステップ・
  REPAIR適用2861/2861・位数公式アンカー216。
- 回帰アンカー: K3244センサス完全再現（tight 3193/2607・喪失素数
  ヒストグラム6素数完全一致）・K3246センサス再現（191クラス・6衝突）。

## エピステミック開示

- POI/PAT/TIGHT/FULL/C4はK3244・GENはK3245・加群分類はK3239の定理。
  新規はTOPPAIR・GSIDE-2/ODD/TIGHT・MONO・REPAIR・CLASS-INV。
- センサス統計は有限データ。11×11空盤UNKNOWN不変・verdicts不消費・
  check.py/build.py未実施（repo checkoutなし・慣例開示）。
- K番号は仮番号（出版時に最新mainで空き確認）。q点版・固定幅には未到達。
- **再採番記録**: 仮番号K3247で作業開始したが、出版前の最新main再取得で
  並走0905zセッションがK3247（grid-perphi-order-integrality・ORD+PINT）を
  08:36Zに出版済みと判明。AGENTS.md規約に従いK3248に再採番。算術基盤
  B2/B3（予算式・位数公式）はK3247 ORDの帰属として明示（本キットは
  独立再証明 + 216直接アンカー）。GSIDE/TOPPAIR/MONO/REPAIR/CLASS-INVは
  K3247と重複なし。

## CLOSE (2026-12-25 0845z)

- 出版完了: commit 13797060（main・単一コミット9ファイル）。
- fetch-back照合: 9/9 byte-exact一致（remote raw == local raw）。
- K3244 open「TIGHT witness喪失のg側特徴づけ」はK3248
  （TOPPAIR/GSIDE-2/GSIDE-ODD/GSIDE-TIGHT/MONO/REPAIR）で、
  K3246 open「衝突クラスでのTIGHT挙動」はCLASS-INVで解決済みとしてクローズ。
- 再採番: K3247→K3248（並走0905zセッションがK3247 ORD/PINTを出版済み・
  B2/B3はK3247帰属・GSIDE等本体主張は重複なし）。

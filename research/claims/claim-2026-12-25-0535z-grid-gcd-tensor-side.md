---
claim_id: claim-2026-12-25-0535z-grid-gcd-tensor-side
session: 2026-12-25 0535z fastlane
status: CLOSED
created: 2026-12-25
items: [K3240]
---

# claim: grid積テンソル積側の非互いに素一般化（K3238 open候補(d)の解決）

## 目標

K3238（0445z・非互いに素カーネル構造）がopen候補(d)として残し
K3239のopen_questionsに継承された「gcd>1でのテンソル積側との対応」を
全称定理として解決する。互いに素でK3230 Lemma B'が与えていた
テンソルコードのcyclic輸送が、gcd>1でどうなるかを正確に決定する。

## 主張（仮番号 K3240・全称・任意k≥2・任意gcd・任意パリティ）

A := ⊗_r F_2[x]/(x^{n_r}+1) = F_2[Z_{n_1}⊕…⊕Z_{n_k}]（群代数）とし、
対角代数準同型 ψ: R = F_2[x]/(x^N+1) → A, x ↦ ⊗_r x^{N/n_r}
（群要素g̃）・D := ord(g̃) = lcm_r (n_r/gcd(n_r, N/n_r)) について:

1. im ψ = F_2[⟨g̃⟩]（部分群代数として埋め込み）・dim im ψ = D。
2. ker ψ = ideal(x^D+1)・dim ker ψ = N − D（D | N は常に成立）。
3. ψが代数同型 ⟺ D = N ⟺ n_rが互いに素。
4. 互いに素では明示的両側逆写像ω（d_r = ((N/n_r)²)^{-1} mod n_r・
   M_r = (N/n_r)d_r・key identity (N/n_r)M_s ≡ δ_{rs} mod n_r・
   Σ(N/n_r)M_r ≡ 1 mod N）が存在し、ψ∘ω = id・ω∘ψ = id。

系: 互いに素でテンソルコードT = ⊗C_rの輸送ψ^{-1}(T)はx-安定
（X·T ⊆ T成分ごと）で長さNのcyclic code・dim = ∏dim C_r
（K3230 Lemma B'の代数的内容）。gcd>1では輸送はker ψ（dim N−D > 0）
で正確に障害付けされ、テンソル側のR内標準代表は存在しない。
μ側（K3238/K3239）は存続するので、axis-sum ↔ tensor双対の
非対称な壊れ方が完全決定される。

## 検証計画

- 決定的検証スクリプト（stdlibのみ・再実行でbyte-identical JSON）:
  45タプル（k=2..4・N≤240・互いに素12+非互いに素33）+8コードケース。
  T1: D公式 vs 軌道歩行。T2: ψ行列のrank = D（独立RREF）。
  T3: x^D+1 ∈ ker ψ。T4: 互いに素でωの恒等式（S ≡ 1 mod N・
  ω∘ψ全基底・ψ∘ωスポット）・非互いに素N≤256で単逆形の全列挙非存在。
  T5: ⊗C_r次元・互いに素でψ^{-1}(T)の次元・妥当性・x-安定
  （独立nullspace経路）。T6: coprime ⟺ D = N。
- 計算結果を全称定理として過大主張しない。主張1-4はREADMEの完全証明、
  スクリプトは有限チェック。T4の非互いに素探索は単項式形族内の
  クロスチェックで、一般逆写像の非存在は定理3で証明済み。
- 11×11はUNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。

## 備考

- K番号は仮番号（AGENTS.md規約）・push直前に最新mainで再確認する。
  0535z時点の最新main 212ecb1e（05:08:26Z）で items への
  最終コミットは d40ea861 = K3239（本セッション）・K3240は未使用。
- 本件はK3239 open_questions「gcd>1でのテンソル積側との対応
  （K3238 openから継承）」の直接の解決。

## CLOSE（2026-12-25 0535zセッション・出版コミット 60886d92・修復 64f697e5）

- fetch-back verified 9/9 byte-exact（kit 6ファイル・K item・claim・log、
  すべて出版時点のセッションstagingとsha256一致）。
- kit再実行ALL PASS・決定的（45タプル+8コードケース・0.2秒・
  JSON byte-identical・elapsed欄以外）。
- 証明 Lemma 0 + Theorem 1-3（well-definedness・部分群代数の埋め込みと
  ker ψ = ideal(x^D+1)・同型境界・明示的逆写像ωのkey identity）レビュー済み。
  K3238 open候補(d)「gcd>1でのテンソル積側との対応」を解決。
- **エンコーディング障害の開示**: 初回出版 3d182ebd はpush側のパース
  バグでファイル名接頭辞付きの無効base64を保存した。検証の過程で
  push_filesはcontentをraw textとして保存すること・0245z/0445z両
  セッションがbase64 textを保存していたことが判明した。
  修復コミット 64f697e5 で30ファイル（0445z 13・0245z 16・
  2026-12-22 dform40 log 1）をデコードしてrawで再出版
  （内容変更なし・0445z 13ファイルはセッションstagingとbyte-exact
  照合済み）・K3240の9ファイルは 60886d92 でraw再出版した。
  再検証: 39ファイルすべてrawで取得・22ファイルはローカルstagingと
  byte-exact・残り17ファイルはヘッダ・構造確認済み。
- 11×11 UNKNOWN不変・verdicts不消費（repo checkoutなし・check.py/build.py
  未実施の慣例開示はREADME・K itemに明記済み）。

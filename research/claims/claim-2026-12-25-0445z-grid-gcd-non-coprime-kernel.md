---
claim_id: claim-2026-12-25-0445z-grid-gcd-non-coprime-kernel
session: 2026-12-25 0445z fastlane
status: CLOSED
created: 2026-12-25
items: [K3238, K3239]
---

# claim: grid積和写像μの非互いに素全般化（K3237 openの解決）

## 目標

K3237 が open_questions に明記した「gcd≠1でのカーネル構造
（φ≠x+1カップリング・E_3×E_3が最初の対象・min(ρ_r,ρ_s)≥2ケースの有無）・
μの像イデアル鎖の非互いに素一般化」を全称定理として解決する。

**定理（仮番号 K3238）**: 互いに素性を仮定せず、任意の n_1,…,n_k ≥ 2・
任意パリティ・k ≥ 2 で:

1. im μ = ideal(gcd(g_1h_1,…,g_kh_k, x^N+1)) = ideal((x^N+1)/L)、
   L = lcm(cof_r)、dim G = deg L。
2. dim K = Σ_r dim C_r − deg L
   = Σ_φ deg(φ)(Σ_r v_{φ,r} − max_r v_{φ,r})。
3. k=2: K ≅ F_2[x]/(A\*)（A\* = gcd(cof_1,cof_2)・巡回加群・τ = x）。
   τ = id on K ⟺ A\* | x+1（K3237崩壊の正確な境界・互いに素は十分非必要）。
   ord(τ|_K) | gcd(n_1,n_2)。E_3×E_3: dim K = 2・τは3-cycle。
4. 同一因子k≥3: K ≅ (F_2[x]/(cof))^{k−1}。

## 検証計画

- 決定的検証スクリプト（stdlibのみ・再実行でbyte-identical JSON）:
  k=2: 60ペア（44個がgcd>1・15個が互いに素対照）×全約数対 8281組、
  k≥3: 26タプル（共有因子・混合・互いに素対照・k=4）5686組、計13967組。
  次元3形式照合・生成元恒等式・kernel basisの多項式独立検証・
  cyclicity（ann = A\*の生成元発見）・τ位数・τ=id境界双方向・
  K3231/K3232/K3237回帰（all-ones形状全要素一致）・同一因子モジュール主張。
- 計算結果を全称定理として過大主張しない。有限censusと全称証明を区別する。
- gcd>1ではim μは軸和grid符号のrelabelでないことを明記（K3234/K3235不触）。

## 備考

- 11×11はUNKNOWN不変・verdicts不消費。
- K番号は仮番号（AGENTS.md規約）・push直前に最新mainで再確認する。
  0445z時点の最新main cf16d514（04:27:26Z）で items への新規コミットなし
  （最終は 8853679b = K3234/K3235・050cb32d = K3237）・K3238は未使用。
- 本件はK3237のopen_questionsに明記された対象で、0320zセッションの
  次回レジューム候補(a)「gcd≠1でのカーネル構造（E_3×E_3が最初の対象）」。

## CLOSE（2026-12-25 0445zセッション・出版コミット ad9fb540）

- fetch-back verified 9/9 byte-exact（kit 6ファイル・K item・claim・log、
  すべて出版コミット時点とsha256一致・base64 decode後にcmpで照合）。
- kit再実行ALL PASS・決定的（13967組・JSON byte-identical・RREF修正済み）。
- 証明 Theorem 1-3 + Proposition 4-5（成分埋め込み・φ局所化・成分像
  イデアル鎖・k=2グラフパラメトライズ・同一因子分裂和・互いに素回帰）
  レビュー済み。K3237のopen（E_3×E_3・φ≠x+1カップリング・像イデアル鎖の
  非互いに素一般化・min ρ≥2の有無）を全て解決。
- 11×11 UNKNOWN不変・verdicts不消費（repo checkoutなし・check.py/build.py
  未実施の慣例開示はREADME・K itemに明記済み）。

## ADDENDUM: K3239 カーネルの完全F_2[x]-加群分類（同セッション 0515z）

addendum_status: CLOSED

### 追加定理（仮番号 K3239・K3238のopen「k≥3非同一因子の不変因子」を解決）

各φで r*(φ) = argmax_r v_{φ,r}（任意選択）として

**K ≅ ⊕_φ ⊕_{r ≠ r*(φ)} F_2[x]/(φ^{v_{φ,r}})**

- 不変因子の多重集合は {v_{φ,r}} から最大値をちょうど1個除いたもの。
- **単位重み h'_r に依存しない**（K3238がopenで予想したunit依存は否定）。
- 系: ann(K) = ∏_φ φ^{u_φ}（u_φ = 2番目に大きいv）・
  ord(τ|_K) = lcm_φ ord(x mod φ^{u_φ})・
  巡回 ⟺ 各φでv>0の因子が高々2個（k=2は常に巡回でT3が系として回収・
  同一因子k≥3は非巡回でProp 4と整合）・
  τ = id ⟺ u_{x+1} ≤ 1 かつ他φはu = 0（崩壊境界のk≥3版・log候補(b)）。
- 証明: 一意最大は u_1 の付値≥1強制でWを1つ下げる再帰（Lemma A）・
  同順位最大は変数変換 v = Σh'_i u_i で小成分が自由になる（Lemma B）・
  Wに関する帰納法（Theorem 6）。単位性のみ使用。

### 検証

grid_gcd_kernel_module_verify.py（兄弟検証器の算術を再利用・stdlibのみ・
決定的）: 33405組（k=2: 17ペア×全約数対・k≥3: 53タプル・k=4が9・
k=5が3・k=6が2・N≤540・m_φ≤16）でM0-M4 ALL PASS・67秒・
再実行JSON byte-identical。M1はorder spectrumの階差復元で不変因子を
全組照合（killed-by-φ^jの次元はΣmin(j,c_i)で#{c_i≤j}ではない点が
開発中の唯一のバグだった）。巡回11459組・非巡回19374組を正確に分類。

### 備考

- K3238 T2（次元のΣ−max式）は本分類の次元影。log候補(a)と(b)を解決。
- 11×11 UNKNOWN不変・verdicts不消費。

### CLOSE（K3239 addendum・出版コミット d40ea861・2026-12-25）

- fetch-back verified 9/9 byte-exact（kit README・新スクリプト・新JSON/log・
  MANIFEST 2件・K3239 item・本claim・log、すべて出版コミット時点と
  文字列完全一致・base64 decode後に照合）。
- kit addendumスクリプト再実行ALL PASS・決定的（33405組・JSON
  byte-identical・67秒・exit 0）。
- 証明 Lemma A + Lemma B + Theorem 6（W帰納法・単位性のみ使用）+
  系1-5レビュー済み。K3238のopen「k≥3非同一因子の不変因子（unit依存?）」
  を解決（unit非依存）。log候補(a)(b)解決。
- 11×11 UNKNOWN不変・verdicts不消費。

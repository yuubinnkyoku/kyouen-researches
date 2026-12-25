# claim 2026-12-25 1315z: lerch-sign

- **status: CLOSED**
- session: 2026-12-25 1315z fastlane
- kit: research/experiments/lerch-sign-1315z-20261225/
- K item: K3261-lerch-sign

## claim

K3260 の open「E_N の合成数 N での符号閉公式（Lerch 型・機械範囲は
N ≤ 9・素数は Zolotarev）」を解決し、COR-ALTN を全称化する定理
パッケージ LERCH-SIGN を出版する。

主要な結果:

1. **THM-LERCH（全称・古典 Lerch 1905 の自己完結証明）**:
   N = 2^{e0}·∏ p_i^{e_i}・a ∈ U(N) に対し
   sgn(m_a on Z/N) = ∏_i (a/p_i)^{e_i·N/p_i^{e_i}} ·
   (-1)^{[e0≥2][a≡3 mod 4]·N/2^{e0}}。場合分けでは
   N 奇: (a/sf(N))（Jacobi・平方核）・N≡2 mod 4: +1・
   4|N: −1 ⟺ a≡3 mod 4。構成補題: LEM-CYC・LEM-CRT-SIGN・
   LEM-QP（商パリティ φ(p^k)/ord ≡ (p−1)/ord_p mod 2）・
   LEM-PP（sgn = (a/p)^e）・LEM-2P・LEM-AFF
   （N_{S_N}(⟨c⟩) = アフィン群）。
2. **COR-E（全称）**: E_N = {a : sgn = +1} の完全決定。
   N 奇: E_N = ker(a ↦ (a/sf(N)))・[U:E] = 2 ⟺ N 非完全平方・
   E_N = U(N) ⟺ N 平方。N≡2 mod 4: E_N = U(N)。4|N:
   E_N = {a ≡ 1 mod 4}（指数 2）。
3. **COR-ALTN-UNIV（全称・K3260 open #2 の本体）**: N 奇 ≥3 で
   A_N の R-軌道数 = 2/[U(N):E_N]、すなわち **1（非平方）/ 2（平方）**
   （K3260 機械範囲 N ≤ 9 の制限を撤去）。
   |N_{A_N}(⟨c⟩)| = N·|E_N|・Hol(C_N) ≤ A_N ⟺ N 平方・
   c^a ~_{A_N} c ⟺ a ∈ E_N。
4. **COR-ALTN-LB（全称）**: N 奇非平方・G ≤ A_N が full N-cycle
   を含むなら #full(G) ≥ 2|G|/N（im μ_G ≤ E_N と THM-COUNT から）。
5. **APP-LEAK-REF**: E_12 = {1,5}・E_20 = {1,9,13,17}・
   E_24 = {1,5,13,17}（leak 家族への参照値・leak Aut 群自体の
   決定は含まない）。

検証: 単一ファイル検証器（stdlib のみ・決定的・約 5.3 秒・別 cwd
再実行で log byte-identical・JSON は meta.elapsed_sec 以外
byte-identical）が **8 checks ALL PASS**:
- three_routes: N = 2..240 全 17,543 単数で直接サイクル分解・
  場合分け閉形式・CRT 積の 3 ルート完全一致。
- quotient_parity（2,194 ケース）・twopower（511）・
  translation_sign（3,239・N 奇で並進は全て偶）。
- e_index: N ≤ 240 で E_N 完全決定（238 ケース）。
- altn_structure: N = 3,5,7 は A_N 全列挙・N = 9 は軽量ルート
  （#full = 40320・2 軌道×3360・|N_{A_9}(⟨c⟩)| = 54）・
  奇 N ≤ 121 で偶アフィン計数 = N|E_N|。
- conj_completeness: LEM-AFF の N ≤ 7 全列挙。
- k3260_regression: E_5/E_7/E_9・A_5/A_7/A_9・trade-off 表
  （奇 N ≤ 49）・ALTN-LB ratios（非平方は全て ≥ 2）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- THM-LERCH 自体は古典（Lerch 1905）に帰着する公式。本 claim の
  新規性は E_N の完全決定・COR-ALTN の全称化・COR-ALTN-LB・
  leak 家族への参照値にあり、Lerch 公式の優先権は主張しない。
- K番号 K3261 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）。

## CLOSE

- 出版コミット: 0db774b4（7ファイル・1コミット・main）。
- fetch-back 照合: 7/7 byte-exact（remote 取得内容 == local 生テキスト・
  git blob SHA-1 全一致: README cee72908・verify.py 31352559・
  verify.json 191b74c0・verify.log 5fcaa307・K item 0d284514・
  claim 978f5cab・log 0e5179a8）。
- 検証: ALL PASS・8 checks・決定的（別 cwd 再実行で log byte-identical・
  JSON は meta.elapsed_sec 以外 byte-identical）・stdlibのみ・約5.3秒。
- K番号 K3261 は出版時点の最新 main で空き確認
  （items/claim/experiment/log の4パスとも取得 404）・出版後の
  list_commits で K3261 の奪合なし（隣接コミットは n11 レーンと
  leak54-singleclass evidence upgrade（K3259/K3260 更新・新規K番号なし））。
- 並走 n11 長期レーンとのパス・K番号衝突なし。

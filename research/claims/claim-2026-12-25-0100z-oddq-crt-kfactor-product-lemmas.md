# Claim: 2026-12-25 0100z — CRT 積補題の k≥3 因子への一般化 (grid 積: 生成多項式閉形式 gcd(g_1h_1,…,g_kh_k, x^N+1)・dim 公式 Σdim_r−(k−1)+Σe_r−∏e_r・零点集合 Z(G) = {t : ∀r, (N/n_r)|t ⟹ s_r(t)∈Z_r}・計数形) + テンソル積補題 (dim T = ∏dim_r・Z(T) = {t : ∃r, s_r(t)∈Z_r}) + K3223 E 帰着 (全因子 x+1 で定義集合 S・dim Σ(n_r−1) に正確に帰着) (K3229)

## Status: CLOSE

## セッション

0100z fastlane。0050z セッション (K3227 出版) の log 次回候補 (a)
「k≥3 因子×一般 cyclic 因子の統合」の実行。n11 battery レーンの
ファイル群には非接触。

## 主張

1. **補題 A_k (grid 積・proved)**: n_1..n_k 奇数・互いに素・N=∏n_r。
   C_r = cyclic_{n_r}(g_r) の grid 積 G = {⊕_r a_r} は CRT relabel で
   cyclic で、生成多項式は閉形式
   g_G = gcd(g_1h_1, ..., g_kh_k, x^N+1) (h_r = (x^N+1)/(x^{n_r}+1))。
   dim G = Σdim_r − (k−1) + Σe_r − ∏e_r (e_r = [(x+1)|g_r])。
   零点集合 Z(G) = {t : ∀r, (N/n_r)|t ⟹ s_r(t)∈Z_r}
   (s_r(t) = t·(N/n_r)^{-1} mod n_r)。計数形
   |Z(G)| = N−1−Σ(n_r−1)+Σ(deg g_r−e_r)+∏e_r。
   証明: lift_r(a)(x) = a(x)h_r(x) が厳密に成立 → grid = イデアル
   (g_1h_1)+...+(g_kh_k) = (gcd) の剰余環像。零点は CRT 座標分類
   (非零座標 ≥2 → 無条件 / ちょうど 1 → s_r∈Z_r / t=0 → ∏e_r)。
   k=2 で K3227 補題 A に正確に帰着。
2. **補題 B_k (テンソル積・proved)**: T = ⊗_r C_r は同様に cyclic で
   dim T = ∏dim_r・Z(T) = {t : ∃r, s_r(t)∈Z_r}。証明: 平坦性
   (単射)・対角シフトの rank-1 保存・CRT 文字の因子分解による
   フーリエ積公式 ŵ(t) = ∏_r â_r(β_r^{s_r(t)})。
3. **E 帰着 (K3223 統一・proved)**: 全 g_r = x+1 で Z(G) = {0}∪
   {t≠0 : zero-residue ≤ k−2} = K3223 の定義集合 S・dim = Σ(n_r−1)
   に正確に帰着。K3223 は本補題の特殊ケース。

## 検証

- kfactor_crt_verify.py: 9 タプル (k=2 回帰 (5,3),(3,7) / k=3 が
  (3,5,7),(3,5,11),(3,5,13),(3,7,13),(5,7,9) / k=4 が
  (3,5,7,13),(3,5,7,11)) の全生成多項式組合せ 1712 組で Ak1-Ak3・
  Bk1-Bk2 1712/1712、Ak4/Bk3 (GF(2^M) 独立経路) 1200/1200
  ((3,5,7,11) は ord=60>20 で GF 構築外)、E 帰着 8/8。
  ALL PASS (exit 0・~17 秒)。外部データ依存なし・標準ライブラリのみ。

## エピステミック状態

補題 A_k・B_k は全称証明 (構成的・K item 本文)。1712 組検証は量化範囲
への網羅的有限サンポートで、全称主張の根拠は証明。偶数長因子
(K3225 側)・gcd≠1 は範囲外・未解決のまま。11×11 空盤は UNKNOWN
不変・verdicts 不消費・check.py/build.py 未実施 (repo checkout なし・
慣例開示)。K 番号は仮番号扱い (AGENTS.md)。

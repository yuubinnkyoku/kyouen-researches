# Claim: 2026-12-25 0110z — CRT 積補題の任意パリティ k 因子版 (grid 積: 生成多項式閉形式 gcd(g_1h_1,…,g_kh_k, x^N+1)・dim G = N−deg g_G・パリティ不問) + テンソル積 (dim T = ∏dim_r) + K3229 dim 公式の混合パリティ反例 (grid(cyclic_3(x²+x+1), cyclic_4((x+1)²)): 公式 3 に対し実測 dim 2) + E_2 コラプス閉形式 (K3225 の E_2×E_n 公式を系として含む) (K3230)

## Status: CLOSE

## セッション

0110z fastlane (0100z セッション継続)。0100z 出版 (K3229) の
続きで、CRT 積フレームワークの (因子数)×(パリティ) 行列の残る角
「k 因子・任意パリティ」を完成。n11 battery レーンのファイル群には
非接触。

## 主張

1. **補題 A' (grid 積・任意パリティ・proved)**: n_1..n_k 互いに素
   (偶数可)・N=∏n_r。C_r = cyclic_{n_r}(g_r) の grid 積 G = {⊕_r a_r}
   は CRT relabel で cyclic で、生成多項式は閉形式
   g_G = gcd(g_1h_1, ..., g_kh_k, x^N+1) (h_r = (x^N+1)/(x^{n_r}+1))。
   dim G = N − deg g_G (パリティ不問)。証明: GF(2) では
   (y+1)Σ_{m<q} y^m = y^q+1 が q の偶奇によらず成立 → lift_r(a)(x)
   = a(x)h_r(x) が任意パリティで厳密成立 → grid = イデアル
   (g_1h_1)+…+(g_kh_k) = (gcd) の剰余環像 (d | x^N+1 の像の次元は
   N−deg d・repeated root でも可)。
2. **補題 B' (テンソル積・任意パリティ・proved)**: T = ⊗_r C_r は
   同様に cyclic で dim T = ∏dim_r (平坦性・奇数性不要)。
3. **境界 (K3229 dim 公式は奇数限定)**: 混合パリティでは
   dim G = Σdim_r−(k−1)+Σe_r−∏e_r は成り立たない。明示反例
   grid(cyclic_3(x²+x+1), cyclic_4((x+1)²)): 公式値 3・実測 dim 2・
   g_G = 0x555 = (x+1)²(x²+x+1)⁴ (N=12)。機構は repeated root に
   よる零点計数の破壊 (cyclic_3(x²+x+1) = {000,111} の定数語が
   collift 側の定数語と衝突)。
4. **E_2 コラプス閉形式 (proved・K3225 の一般化)**:
   grid(E_2, rest) = cyclic_{2N_r}((x^{N_r}+1)·gcd(g_rest,
   (x^{N_r}+1)/(x+1)))。単一奇因子 E_n で K3225 の E_2×E_n 公式
   (n奇 → x^n+1 [2n,n]・n偶 → (x^n+1)(x+1) [2n,n−1]) に正確に帰着。
   零符号因子では grid(zero_2, rest) = cyclic_{2N_r}(g_rest·(x^{N_r}+1))。

## 検証

- kfactor_anyparity_verify.py: 10 混合パリティタプル
  ((3,2),(5,2),(7,2),(9,2),(5,4),(3,4),(3,2,5),(3,2,7),(5,4,3),
  (3,2,5,7)) の全生成多項式組合せ 720 組で Ap1・Ap2・Bp1・Bp2
  720/720・E_2/zero-2 コラプス閉形式 200/200・K3229 dim 公式の
  一致/不一致記録 512/720 一致 (境界反例は assert 検証)。
  ALL PASS (exit 0・<1 秒・外部データ依存なし・標準ライブラリのみ)。

## エピステミック状態

補題 A'・B'・E_2 コラプスは全称証明 (構成的・K item 本文)。
K3229 dim 公式の混合パリティでの不成立は明示反例で確定 (全称
否定)。不一致率の分布は有限観察。gcd≠1 境界は範囲外・未解決の
まま。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
未実施 (repo checkout なし・慣例開示)。K 番号は仮番号扱い
(AGENTS.md)。

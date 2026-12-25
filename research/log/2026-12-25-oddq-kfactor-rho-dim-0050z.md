# 2026-12-25 0050z fastlane 第4ハーフ: K3232 k因子ρ次元公式

## 実施内容

第3ハーフでK3231（2因子κ次元公式）を出版し、そのrelationsに
「k≥3混合パリティの因子レベルdim公式」をopenとして記録した直後、
同一実行内でこのopen問題に着手し、閉形式の解を得て出版した。

1. **定理発見と証明**: K3230閉形式（g_G = gcd(g_1h_1,…,g_kh_k, x^N+1)）
   の付値解析を一般化し、**ρ次元公式**
   dim G = Σ_r dim C_r − Σ_r ρ_r + max_r ρ_r
   （ρ_r = val_{x+1}((x^{n_r}+1)/g_r) = 2^{v_2(n_r)} − val_{x+1}(g_r)・
   co-generatorのx+1付値）を導出。証明の骨子:
   - val_φ(x^n+1) = 2^{v_2(n)}·[f_φ | n]（φ≠x+1・f = ord_φ(x)は奇・
     x^u−1はu奇でsquarefree）。
   - f > 1 奇と互いに素性から f | n_r は高々1個のr。
   - φ≠x+1成分: val_φ(g_G) = E − val_φ(w_s)（f|n_s）または E（full）。
   - x+1成分: val_{x+1}(g_G) = E − max_r ρ_r。
   - deg w_r = dim C_r の恒等式で組み立てると
     dim G = Σdim − Σρ + maxρ。∎
   特殊化: k=2でκ1κ2（K3231）・全奇数でK3229のe式に正確に一致
   （max(1−e_r) = 1−∏e_r の場合分け）。カーネル次元は
   dim K = Σρ − maxρ で、k≥3ではペア積でも包含除去でもない
   「和から最大を引く」形。K3231の予想（単純積でない見込み）は
   方向としては正しかったが、正解は包含除去ではなくsum-minus-max。
2. **census**: 15タプル（k=2奇数(3,5)・k=2混合7・k=3奇数(3,5,7)・
   k=3混合5・k=4混合(3,2,5,7)）×全生成多項式組合せ1160組で
   (A) 生成元割り切れ (B) rank = N−deg g_pred（K3230 Lemma A'の
   k∈{2,3,4}独立再検証） (D) ρ式=rank が1160/1160。
   K3229 e式は872一致/288不一致で**全奇数タプルでは不一致0**
   （e式の有効範囲=奇数を再確認）。k=2 κ式回帰248/248。
   決定的（再実行でJSON byte-identical・sha256 cba6ee73…）・
   0.6秒・exit 0。
3. **CRT積フレームワークの完成**: K3232により互いに素cyclic因子の
   積は (因子数)×(パリティ)×{grid,tensor} の全マスで閉形式+次元公式が
   確定（grid生成元: K3230・grid dim: K3232・tensor dim: K3229 B/K3230 B'）。
   残る境界はgcd≠1（K3223 E_3×E_3非cyclic）のみ。

## 意味

- 混合パリティ・k因子のgrid積について、次元を計算するにはgcdを
  実際に計算する必要がなくなった。因子データ（dim_r・ρ_r）のみで
  閉形式が出る。e式の失敗288ケースがすべてρ式で正確に説明される。
- 11x11（odd-odd）本体探索への直接影響なし。偶数周期構造を含む
  周辺グリッド・積構造の解析が任意kで閉形式化された。

## open（次回候補）

- gcd≠1境界の理論化（K3223 E_3×E_3非cyclic・cyclicになる条件の分類）。
- k≥3カーネルの符号構造（dimは閉形式化済み・kernel自体の記述は未着手）。
- q>1000センサス延長（並走レジューム候補と重複注意）。

## artifacts

- research/experiments/oddq-kfactor-rho-dim-0050z-20261225/
- research/knowledge/items/K3232-kfactor-rho-dim-formula.md
- research/claims/claim-2026-12-25-0050z-oddq-kfactor-rho-dim.md

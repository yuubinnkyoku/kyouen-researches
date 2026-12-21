# w86: N_T1 の独立閉形式（twisted Burnside・K1558）

高速レーン w86。着手時 HEAD = `21479951`（w84 第2成果、並走レーンの
同一定理出版を確認済み）。K1557（w84）の proof.md §6・限界欄が
次候補として挙げた「**N_T1 の独立閉形式**」（N_T1 は残差としてのみ
定義され、型和 = Burnside 差の最終恒等式は 9700 体機械照合にとどまる）
に着手し、**twisted Burnside の単一和閉形式**で解決した。

## 成果

1. **補題 TB（twisted Burnside、全称）**: 指数 2 部分群 H に対し
   分裂軌道数 G_split = (1/|G|)Σ_g ε(g)Fix(g)（ε は G/H の指標）。
   3 行の初等証明（proof.md §1）。
2. **定理 B（PGL(2,q) 類解析、全称・新規導出）**: q 奇数の
   PGL(2,q) の共役類ごとに ε と Fix_6 を確定し
   （ε_split(d) = +1 ⟺ d|(q−1)/2、ε_ns(d) = +1 ⟺ d|(q+1)/2、
   parabolic は ε = +1、Fix_6 > 0 は位数 d ∈ {2,3,4,5,6} と
   char 3/5 の parabolic のみ、類サイズは d=2 で torus 正規化群の
   半分 q(q±1)/2・d≥3 で φ(d)/2 類 × q(q±1)）、
   Σ_ε の閉形式と **G_split(6,q) = Σ_ε/(q³−q)** を得た。
   PSL の類構造を一切使わない独立経路（K1541/K1542 とは別系統）。
3. **定理 C（主結果・全称）**: **N_T1 = G_split − Σ_{X≠T1,split}N_X**
   は N_T1 の独立閉形式（残差を経由しない第 2 経路）。
   これにより **K1557 定理T の最終恒等式（型和 = Burnside 差）が
   全称定理に格上げ**され、N_T1 ≥ 0 も全称的に従う
   （それまでは 9700 体機械検証のみ）。9700 体機械照合は
   実装検証の位置づけになった。
4. **系 D（準多項式）**: 素数 p ≥ 7 では N_T1(p) は p mod 120 の
   各剰余類（32 類）で p の 3 次多項式（全称構造）。
   係数を類ごと 4 点補間 + 2 点検証で決定したところ
   **32 類すべてで 3 次部分が共通**という崩壊が発見された:
   **N_T1(p) = (p³ − 24p² + 201p − 2c)/720、
   c = c12(p mod 12) + 72·[5|p−1]、
   c12 = {1: 377, 5: 337, 7: 287, 11: 247}**。
   7 ≤ p < 200000 の全 17981 素数で一致検証済み。
   c12 の 4 値は p mod 4 / p mod 3 の切り替えの定数項への痕跡、
   72 は 5|p−1 のときの G_split d=5 項 (+4/5) と N_C5 (=1) の
   差 −1/5 の定数寄与 (1/5)·360 と一致。

## 数値（direct 全数検証、w84 census と同じ 19 体）

NPGL→NPSL (G_split)・T1（stab 自明軌道）・全て閉形式と一致:
5: 1→1 (0) T1=0、7: 1→1 (0) T1=0、8: 1→1 (0) T1=0、
9: 2→3 (1) T1=0、11: 4→6 (2) T1=0、13: 5→7 (2) T1=0、
16: 8→8 (0) T1=0、17: 10→15 (5) T1=1、19: 13→19 (6) T1=2、
23: 22→34 (12) T1=5、25: 28→45 (17) T1=7、27: 34→54 (20) T1=10、
29: 42→68 (26) T1=13、31: 51→83 (32) T1=17、32: 53→53 (0) T1=18、
37: 83→140 (57) T1=34、41: 112→192 (80) T1=50、
43: 127→217 (90) T1=60、47: 164→284 (120) T1=83。
T1 値は w84 census 表と全一致。

## 実行記録

- **sweep**（`outputs/w86_sweep.txt`）: 全素数冪 q ≤ 100000
  （9700 体・奇数 9684）554ms。三方一致
  G_split twist == burn == type、二路一致 N_T1 残差 == split 側、
  全型整数性・非負性（w84 再実装）、twisted Σ の可除性。
- **direct**（`outputs/w86_direct.txt`）: 19 体で類解析を使わない
  全数検証。全群要素掃引 Σ_g ε(g)Fix_6(g)（要素数 = q³−q を
  assert、特異代表元は det≠0 で除外）が gsplitSigma と厳密一致、
  C(q+1,6) 全 subset BFS・逐軌道 stab 全走査（T1 = stab 自明）・
  PSL-BFS 直接分裂判定。19 体 ALL OK（q=47 で 164 軌道）。
- **census**（`outputs/w86_census.txt`）: w84 README 出版 19 体表を
  正本埋め込み、全型別値・NPGL/NPSL・G_split 三方で照合。19/19 PASS。
- **expand**（`outputs/w86_expand.txt`）: 32 類の 3 次補間表
  （類ごと 4 点 fit + 2 点検証）+ 崩壊形の 17981 素数全検証。

## 実装（w86.js）

- **gsplitSigma/gsplitClosed**: 本項の新規導出（twisted 単一和）。
  これだけが新しい数学の実装。
- **NPGLbig/NPSLbig/typeCounts6/makeGF/makeAction/makeRank**:
  w84.js（K1557 正本）の verbatim 転写。「もう一方の系統」。
  typeCounts6 末尾に twisted 期待値との照合 assert を追加
  （GsplitTwist・N_T1_split）。
- **directBody**: 類解析に依存しない全数検証器
  （要素掃引 + 全 subset BFS + 逐軌道 stab 走査 + PSL-BFS）。
  fix6FromCycles は一般形（C(c1,2)·c4、c1·c5 等）で実装。
- **censusTable**: w84 README の 19 体表を正本として埋め込み。
- モード: `node w86.js sweep [QMAX]` / `direct q...` /
  `census` / `expand`。

## w85 の取り扱い

前半で w85（D12ns 鏡映定数の独立検証器）を完成させたが、
並走実行が commit `21479951` で同一定理（proof.md §4b + d12ns.js）を
出版済みだったため重複として出版中止（log に記録）。
w86 に pivot した。w85 のローカル成果は破棄。

## 限界・開示

- 11×11 標準盤・19 roots・二石 root・第三手・全 closure class は
  全時点 UNKNOWN・verdict 不消費。
- check.py / build.py は sandbox に repo 全体がなく未実行
  （慣例的開示）。generated 領域は編集していない。
- 系 D の崩壊形（3 次部分の類間共通性）は機械抽出の観察。
  c12 の各値の初等的閉形式導出は今後の整備課題。
- direct は q ≤ 47、sweep は q ≤ 100000、expand は p < 200000。

## publications

`research/knowledge/items/K1558-t1-closed-form.md` +
`research/log/2026-12-03-w86-t1-closed-form.md` + 本 experiment。
K1557 の限界欄・relations を K1558 参照で更新。

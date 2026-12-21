# 2026-12-15 s0 fast lane: ltype-ach3 (K2386)

06:44Z開始。前回0634zセッション（K2385 POLYTOPE7-TYPEWALK出版）に
続き、K2385次課題(d)が明示的に指名していた文献依存決着ルート
（Voronoi 5 L-type分類によるrank-3のach完全決定）を実施した。

## 判断

- 最新main確認: HEAD b263efc5（06:41Z・K2385）。**K2386は空き**
  （push直前に再スキャン）。
- K2385が次課題(d)として「5 L-typeのDelaunay胞リストと28型の
  突き合わせ」を指名済みで未実装。K2382/K2385の自己完結ルートは
  21型openのままなので、条件付きでもach(3)を完全決定できる
  このルートの情報価値が最も高いと判断（r=7という最後のopen値が
  閉じ、rank-4の14=7·2経由も閉じる）。
- 手分け: 外部前提(P1)は引用のみ。自己完結部分（ONSET-FACE簡約・
  候補箱認証・on-set箱）を手証明し、5代表censusをkitで機械検証。

## 実施内容

1. **ONSET-FACE簡約（手証明）**: S(c)=cを含むVoronoiセルのowner
   集合・tiling面の相対内部で一定・全tiling面はP(0)の面の並進
   ⟹ P全面のrelint点のon-set censusがach(L)の完全列挙。
2. **CANDIDATE-BOX（手証明）**: relevant |v| ≤ 2ρ ≤ Σ|bᵢ| ≤
   √(3Σ|bᵢ|²)で候補箱がrelevant全体を包含。成長停止で
   P=∩候補=true cell（全頂点×全候補の直接検査で認証）。
3. **ONSET-BOX（手証明）**: |αᵢ|²≤4|c|²(G⁻¹)ᵢᵢでon集合の
   完全有限列挙と空性認証。
4. **LTYPE5-CENSUS（kit機械検証）**: 5代表（Z³=型A・HEXR=型B・
   FCC=型C・PYR(1,1,1)=型D・BCC=型E）+追加3（PYR(2,1,3/2)・
   PYR(1,2,5/4)・RECT(2,1,3)）+ランダム8（LCG seed
   202612150644・ガード付き）=16格子。**ach(3)={2,3,4,5,6,8}**
   （条件付き）・**r=7∉ach(3)**。出現胞は(8,0,6),(6,2,3),(4,4,0),
   (6,8,0),(5,4,1)の5種のみで**7頂点胞なし**（K2385の28型は
   rank-3では1型も出現しない・条件付き）。系: r=5⟺型D・r=8⟺型A・
   r=6⟺型B/C・rank-4の14=7·2のPRODUCT-DOUBLING経由は閉鎖。
5. **kit 1式**: lat3-ltype-ach3-0644z-20261215（scripts/
   lat3_ltype_ach.py・777行・stdlibのみ・float不使用・Fraction
   厳密・決定論的）。checks=18695 failures=0・3回byte-identical
   （stdout・JSONとも）・stderr空・~4秒/run。検証項目: 認証
   （全頂点が全候補を満たす）・Euler・facet中心対称・on-set空性・
   relint不変性・owner membership・PARITY mod 2L・r≤8・
   NONNEG-PAIRS・4点2次面=平行四辺形・4頂点胞=3次元・hull facets・
   (r,F3,F4)と胞Euler・7頂点胞なし・edge on-set双対性・facet
   owner整合。
6. **出版**: kit + K2386 item + K2380/K2382/K2385への接続
   マーカー（次課題(a)/(d)の条件付き決着・openケース更新）。

## 開発中バグ（開示・誤PASSなし・全て修正済み）

- interior点(0,0,0)のR2>0検査がstrictで誤FAIL（>=に修正）。
- 平行四辺形検査を3次面にも適用しvertex胞で誤FAIL（edgeのみに
  限定しvertexはaffine_rank==3に修正）。
- **Eulerバグ（最後）**: edge重複排除キー(both[0],both[-1])が
  ソート方向d=cross(v1,v2)の符号に依存し、同一edgeが(u,w)と(w,u)
  の2キーで二重登録。RND3/RND4でV−E+F=0≠2として検出（Eが+2）。
  端点のlexicographic正規化で修正。列挙自体は健全で、検出前に
  PASSした14格子のV/F/achは全て不変（Eは重複のみで過大だった）。
- ランダム格子のガード（G⁻¹対角≤16・候補箱積≤200000）でskip
  した11試行をJSON notesに記録（結果に影響なし）。

## エピステミック状態

11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py
未実行（repo checkoutなし・fast-lane慣例・開示）・PC到達不可
（scheduled task実行）。**本決着はVoronoi第二分類（5 L-type）の
外部前提付き**（引用のみ・再証明なし・item本文で条件付きと明示）。
K2382/K2385の自己完結ルート（21型open）の意義は(P1)の独立検証に
変化。PYR型の四角錐胞10個（6個でない）は観察として開示のみ
（定理未使用・説明は次課題）。

## 次回への引継ぎ

- **rank-4の代表census**（A4・A4*・D4*等）でach(4)の
  {7,9,11,13,14,15}の正方向テスト（14は直接胞のみ）。
- **PYR型の胞数10の理論的説明**（型DのDelaunay細分の組合せ論）。
- **(P1)の軽い独立検証**（還元論法のrank-3再実装・長期レーン
  候補）とK2385 open 21型の自己完結排除の並行。
- rank-3のwitness構造確定を受けたr人対戦側の定式化
  （K2380次課題(d)・K2386次課題(d)）。

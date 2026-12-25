# claim 2026-12-25 1035z: esq-square-aut

- **status: CLOSED**
- session: 2026-12-25 1035z fastlane
- kit: research/experiments/esq-square-aut-1035z-20261225/
- K item: K3255-esq-square-aut

## claim

正方積 E_m×E_m の Aut と cyclic 判定を m ≠ 4 で完全に決定し、
K3253 の転置拡張 open と K3254 の正方残 open（E_6×E_6 等）を解決する
定理パッケージを出版する。

主要な結果:

1. **XMIN-ODD（全称）**: 奇数 m ≥ 3 の最小語 = m² 個の交差語
   w_ab = e_a⊗1+1⊗e_b（重量 2(m−1)）。重量閉形式
   wt = m(|u|+|v|) − 2|u||v| の因数分解
   (2x−m)(2y−m) = (m−2)² の奇約数解析で一意性まで全称証明。
2. **XMIN-EVEN（全称）**: 偶数 m ≥ 6 の最小語 = m(m−1) 個の
   ペア語（重量 2m）。因数分解 (2x−m)(2y−m) = m(m−4)。
   m=4 例外は 2 = m−2 の衝突（交差語が最小類に現れる）。
3. **SQAUT（全称）**: m ≥ 3, m ≠ 4 ⟹ Aut(E_m×E_m) =
   (S_m×S_m)⋊C_2・位数 2(m!)²・全自己同型は grid 形か転置形。
   奇数はローク経路（最大クリーク 2m・非交被覆族 2・語↔(行,列)組）、
   偶数はペア語経路（同族交差 {0,m}・異族 4・L(K_m) star 復元）、
   両経路とも核は交差語/ペア語の点インシデンスパターン一意性で自明。
   m=3 は S_9 全置換完全探索で 72 = 2(3!)² を独立確認。
4. **TRANS-CYC（全称・純置換論法）**: 転置形の full m²-cycle は
   m=2 のみ。π² = grid(τσ, στ)（共役ペア）+ サイクル数
   Σgcd ≥ k² の引数。
5. **SQ-NOCYC（全称）**: E_m×E_m は m ≥ 3 全てで非 cyclic
   （m=2 cyclic・m=4 は K3254）。**正方族の cyclic 分類完結**。

検証: 単一ファイル検証器（stdlibのみ・決定的・約3.4秒・
byte-identical 再実行2回）が 25 checks ALL PASS。
- 重量ヒストグラム閉形式照合 m ∈ {3,5,6,7,8,9,10}
  （m=10 は 131072 語）・(7,7)/(8,8)/(9,9)/(10,10) は新規確定値。
- ローク構造 m ∈ {3,5,7} 完全・L(K_m) aut DFS m ∈ {3,5,6}・
  ペア語構造 m ∈ {6,8} 完全。
- m=3: S_9 完全探索 72・9-cycle 0（K3223 アンカー一致）。
- m=5: 実現 28800 全保存・位数 hist 完全一致・25-cycle 0。
- trans_cyc m ∈ {2,3,4,5} 全列挙・m=6 grid サンプル 5000。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。
- K番号 K3255 は出版時点の最新 main で空き確認
  （search_commits K3255 → 0 件・items 照合）。

## CLOSE

- 出版コミット: a0d89502（8ファイル・1コミット・main）。
- fetch-back 照合: 8/8 byte-exact（remote raw == local raw）。
- 検証: ALL PASS・fail 0・決定的（byte-identical 再実行2回・
  meta.elapsed_sec 以外）・stdlibのみ・約3.4秒。
- K番号 K3255 は出版時点の最新 main で空き確認
  （search_commits K3255 → 0 件・直前 HEAD は 5a77d28a:
  n11-6126 長期レーンの resume claim・K番号衝突なし）。
- 同時刻に第2キット emxen46-supergrid（K3256）を同セッションで
  出版予定（K3256 の空きも search_commits で確認済み）。
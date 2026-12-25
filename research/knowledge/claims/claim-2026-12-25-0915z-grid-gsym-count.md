# claim 2026-12-25 0915z: grid-gsym-count

- **status: CLOSED**
- session: 2026-12-25 0915z fastlane（0945z セッションの続き・第2キット）
- kit: research/experiments/grid-gsym-count-0915z-20261225/
- K item: K3251-grid-gsym-count

## claim

K3250（grid-spl-classification）の残 open question「swap 不変セクションの
個数 2^{dim(K∩Fix)} の (n_r,g_r) からの直接閉形式」を解決し、座標 swap
(1 2) から任意のケース自己同型群の部分群 Γ ≤ Aut(n,g) へ一般化した定理
パッケージ GSYM-ORBIT / GSYM-DECOMP / GSYM-DIM / GSYM-PHI /
GSYM-EXIST / GSYM-COUNT / GSYM-INV を出版する。

主要な結果:

1. **GSYM-DIM**: dim(K∩Fix(P)) = Σ_{偶ブロック} deg cof_O +
   Σ_{奇ブロック} deg cof_O − deg L_E（L_E = 奇ブロック cof の lcm）。
   特に swap 分割で **dim(K∩Fix(swap)) = deg cof_1 + Σ_{r≥3} deg cof_r
   − deg L'**（K3250 open の直接の答え）。
2. **GSYM-EXIST**: Γ 不変セクション存在 ⟺ L | L_E ⟺ 各 φ | L の
   v_φ 大域 argmax が奇ブロック上で達成される。偶ブロックは μ で
   消えるため存在に寄与しない。SPL-SYM（k=2 no-go）・SPL-SYM2
   （k≥3 判定）を特殊化として回収。
3. **GSYM-COUNT**: 個数 = 2^{dim(K∩Fix(P))} / 0。
4. **GSYM-INV**: 奇ブロック部分系 K_E の不変因子は K3239 の制限
   （argmax 1個除去）。明示生成元には**単元比補正
   c_O = h_O·h_{O*}^{−1} mod φ^{s*}** が必要（ナイーブ生成元は
   (2,12) g=(1,27) で反例・v_{x+1} = 7 < M = 8）。
5. **COR-FULL**: 全等価ケースで k 奇数なら全対称セクションが常に
   ただ1つ（σ(u) = (1,…,1)）、k 偶数（非自明）なら存在しない。

検証: 単一ファイル検証器（stdlibのみ・決定的・約4.6秒・byte-identical
再実行2回）が core 3728 + ext 2072 = 5800 ケース・軌道分割 7485 +
worked examples 12 で ALL PASS（fail 0）。K3250 出版出力との回帰
アンカー完全一致（sym_cases 305/257/48・sym_exists 206/184/22・
L1 480・uniq 2639・dimk_hist 全キー・スクリプト内照合 MATCH）。
swap 分割は K3250 の m0 ベース計算・E 部分系 nullity・閉形式の
3 独立ルートで一致。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。
- K番号 K3251 は出版時点の最新 main で空き確認済み
  （search_code K3251/K3252/K3253 → 0 件）。

## CLOSE

- 出版コミット: c2b2633a（9ファイル・1コミット）。
- fetch-back 照合: 9/9 byte-exact（remote raw == local raw・最長 resource.text 抽出）。
- 検証: 5800ケース・軌道分割7485・ALL PASS・fail 0・決定的
  （byte-identical 再実行2回）・stdlibのみ・約4.6秒。
- K3251 は出版時点の最新 main（794c5f14）で空き確認済み
  （search_code K3251/K3252/K3253 → 0件・並走の新規出版なし）。

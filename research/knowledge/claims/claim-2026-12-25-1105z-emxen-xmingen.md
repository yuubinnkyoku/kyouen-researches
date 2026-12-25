# claim 2026-12-25 1105z: emxen-xmingen

- **status: CLOSED**
- session: 2026-12-25 1105z fastlane（第3キット）
- kit: research/experiments/emxen-xmingen-1105z-20261225/
- K item: K3257-emxen-xmingen

## claim

K3254 の副産物 open「E_m×E_n の最小語交差グラフの一般化」の
前段階として、最小語族そのものの完全分類 XMIN-GEN を出版する。

主要な結果:

1. **語族在庫表（全称）**: C = E_m×E_n の基本語族と存在条件:
   行語（wt n・在 ⟺ m 奇 ∧ n 偶）・列語（wt m・在 ⟺ n 奇 ∧ m 偶）・
   行/列ペア（常に）・交差語（wt m+n−2・在 ⟺ m,n 奇）。
   **行語・列語の存在条件（偶奇の交差）は本項目の新規知見**で、
   E_3×E_6 の「行 3 語」（K3254 の b=1_6 型行補ペア語）の正体が
   行語 e_i⊗1_6（存在条件 m=3 奇 ∧ n=6 偶）だと確定した。
2. **XMIN-GEN（全称・境界掃引証明）**: wt = |u|n+|v|m−2|u||v| の
   双線形性から非零最小は偶数格子の4辺で達成され、最小語は常に
   基本語族のいずれか。OO/OE/EO/EE の各ケースとタイ条件
   （|m−n|=2・n=2m・m=2n）を完全分類。(4,4) は RM(1,4) 例外
   （30 語・f(2,2) が 2=m−2 の衝突で最小水準に現れる唯一例）。
3. **既存結果の統一**: K3253（E_3×E_9・36 列ペア）・K3254
   （E_3×E_6・18 語 = OE-tie）・K3255（正方 XMIN-ODD/EVEN）・
   K3256（(4,6)・15 列ペア）の最小語観測がすべて分類表の
   1 行に載る。E_3×E_6 の 18 語は n=2m タイの自然な帰結。
4. **Aut 帰着への資料**: 行語/列語のみの最小類は交差構造が
   自明（互いに素）なので Aut 上界には次重量クラスが必要。
   タイ類の混合交差パターン（signature 分離の一般化）が
   非正方 Aut 上界構築の鍵。

検証: 単一ファイル検証器（stdlibのみ・決定的・約1.9秒・
byte-identical 再実行2回）が 13 checks ALL PASS。
- [3,10]² 全 64 対の掃引で (a) ヒストグラム閉形式一致・
  (b) 最小重量 == 予言・(c) 最小類 == 予言語集合の完全一致
  （最大 131072 語）。
- 構造アンナー 12 件（K3253/K3254/K3255/K3256 回帰を含む）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。
- K番号 K3257 は出版時点の最新 main で空き確認
  （search_commits K3257 → 0 件・同セッションで K3255/K3256 出版済み）。

## CLOSE

- 出版コミット: 172b3652（8ファイル・1コミット・main）。
- fetch-back 照合: 8/8 byte-exact（remote raw == local raw・
  claim ファイルは resource 形式で内容照合）。
- 検証: ALL PASS・fail 0・決定的（byte-identical 再実行2回・
  meta.elapsed_sec 以外）・stdlibのみ・約1.9秒。
- K番号 K3257 は出版時点の最新 main で空き確認
  （search_commits K3257 → 0 件・同セッション K3255/K3256 出版後）。
- 同セッション合計: K3255（esq-square-aut）・K3256（emxen46-supergrid）・
  K3257（emxen-xmingen）の3キット出版・全 claim CLOSED。
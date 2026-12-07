# planar-k2d-a9-column-20261207

平面格子 {0..a−1}×{0..m−1}（禁止 = 4相異点が同一円周上 or 同一直線上）の
最大安全集合サイズ K_2D(a,m) の **a=9 列開設** パッケージ。
2026-12-07 高速レーンセッション（10:37Z run）。共有コード（hunt20_sa.js・
gen_catalog.js・verify_witness.py・extend_k23.js）は
`research/experiments/planar-k2d-column-exact-20261207/scripts/` を使用
（本 dir には新規・派生コードのみ同梱）。

## 新結果

| 格子 | 区間 | 根拠 |
|---|---|---|
| K_2D(9,13) | **[21, 27]** | 下界: k=21 SA witness（seed 1・530.5s・3,260,871 moves・Fraction 検査 C(21,4)=5985 組 0違反・独立実装でも 0違反）。上界: K1758 予算定理 min(3a, m+2a−3) = min(27, 28) = 27 |

- **K_2D(9,13) ≥ 21 は a=9 列の最初の確定値**で、線形域予測 K=m+a−1=21 の
  開幕値でもある（a=6: m+5・a=7: m+6・a=8: 仮説 m+7 に続き a=9 は m+8）。
- 旧下界は (7,13)=19（K1792）の 9×13 埋め込み（空列追加）による 19。
  本 witness は +2 更新。転置対称により **K_2D(13,9) ≥ 21** も従う。
- witness: `[0,3,7,15,20,22,30,32,44,52,63,67,75,82,90,91,104,105,107,109,116]`
  （box [9,13,1]・id = x + 9y）。列点数は x0,x1,x3,x8 が3点・x4,x5,x6,x7 が
  2点・x2 が1点（列不足和 6 = 3a−k・k=3a−6 型・分割 {1,1,1,1,2}）。
  行 y6 は空行、行帽 ≤3。
- **構成的延長は全陰性（完全）**: 9×13 に埋め込み可能な全出版 witness 基底
  14種（(8,12) k19・(7,13) k19・(6,13) k18・(7,12) k18・(8,11) k18・
  (6,12) k17×2・(7,11) k17・(8,10) k17・(6,11) k16・(6,13) k16・(7,10) k16・
  (8,9) k17・(6,9) k14）を all・new 両モードで完全排除
  （budget 中断ゼロ・`output/ext_9x13_k21_{all,new}.json`）。
  witness は既知構造の延長でない新構造。
- 陰性は「k=21 witness が出版済み witness を部分集合として含む」構成族の
  完全排除であり、一般の非存在証明ではない。

## 独立検証（第二ホスト・独立実装）

- `output/indep_verify_witness.py`: verify_witness.py とコード非共有の
  from-scratch Fraction 検証器（3点の外接円を明示的に解き残り1点の円上判定・
  共線4点も別経路で判定）。対照実験: 正方形4点（共円）と水平4点（共線）で
  ともに violation 検出（`output/shv_indep/control_*.json`・rc=1）。
- (9,13) k21 witness は本検証器でも 5985 組 0違反
  （`output/indep_verify_9x13_k21_s1.json`）。
- **出版済み 7 witness の第二ホスト独立再検証**（`output/shv_indep/`・
  すべて 0違反・safe）: (8,14) k21・(7,13) k19・(8,11) k18・(8,12) k19・
  (8,10) k17・(7,10) k16・(8,9) k17。検証対象は
  planar-k2d-column-exact-20261207 の出版 witness データ
  （wit_*.json・本セッションの work 領域の同一バイト列）。
  ただし (8,12) k19 witness は 10:34Z 時点で未出版（並走セッションが
  出版予定）であり、本 dir の記録は独立交叉検証記録にすぎない。

## catalog

- 9×13 catalog（quads_9x13.json・82,541 quads・gen_catalog --verify PASS
  〔listed=generated・det非ゼロ0・欠落0・余分0〕・
  sha256 `fd6457d9f3e044796182d57c3593ade23b5ee57112b13e7ce40a0456edf8bdb4`）。
  ファイルは非出版（pin のみ）。SA 検索のみに使用し、下界の正当性は
  witness の catalog-free Fraction 検査に依存する。

## エピステミック状態

K_2D(9,13) ≥ 21 は Fraction 検査 witness による厳密下界。上界 27 は
K1758 出版予算定理。SA はヒューリスティック（陰性は何も証明しない）。
k=22 (=3a−5) 完全列挙モードは未構築（本項目の主張には未使用）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
（sandbox に repo 全体なし・慣例開示）。

## 進行中（本セッション、未完・非出版）

- (9,14) k=22・(9,12) k=20・(9,15) k=23・(9,11) k=19 の SA 探索
  （a9lane2・seed 1-6×600s・witness 発見で verify→出版は次バッチ）。
- (8,17) k=24 DFS p0 resume（m_stab(8) ≤ 17 の witness 探し・
  pack_enum2 v2.3・ckpt 15s・budget 16h・10:38Z 再開）。

## 独立 catalog 監査（第二ホスト・別アルゴリズム・追記 11:10Z）

`output/catalog_audit/catalog_audit_indep.js`: gen_catalog.js の 4点 det 検査と
は別アルゴリズム（全3点組の外接円を BigInt で厳密に解き円バケット＋
方向正規化した直線バケットを構築し、4点以上の円・直線から禁止4点組を
再構成）で catalog の健全性+完全性を監査。
**21 catalog すべて PASS**: expected == catalog_size（逐一致）、
missing 0・extra 0（`audit_*.json` 21件・`audit_status.txt`）。
対照実績: 初回実装は同心円で (ux,uy,D) キーが衝突するバグがあり
6×12 で 2,239 件の偽 extra を検出 → r² をキーに追加して全 catalog で
完全一致。監査対象は本レーン work 領域の catalog で、
`local_catalog_sha256.txt` に全 sha256 を記録。
出版済み pin（7×14 f7f22cea…・7×12 dcc2bcb9…・7×11 19df64f2…・
7×10 41b8c8f0…・8×14 614905cd…・8×10 9d876bc1…・8×9 da18397e…）は
すべて監査済みローカルファイルと byte 一致。
8×17 catalog（120,228 quads・現在小 m_stab(8) 探索で使用中）も PASS。
9×19/9×20 catalog は未監査（コスト大・SA 陰性 probe 専用で主張未使用）。

## 追記: K_2D(9,14) ≥ 22（11:50Z・K1802）

| 格子 | 区間 | 根拠 |
|---|---|---|
| K_2D(9,14) | **[22, 27]** | 下界: k=22 SA witness（seed 5・493.3s・2,377,629 moves・seed 1-4 は best 1-2 停滞後に発見・Fraction 検査 7315 組 0違反・独立実装でも 0違反）。上界: K1758 予算定理 min(27, 29) = 27 |

- a=9 列で線形域予測 K=m+a−1 の **2連続目**（(9,13) ≥ 21 に続き (9,14) ≥ 22）。
- witness 構造: 3点列 x0,x1,x4,x8 + 2点列 x2,x3,x5,x6,x7
  （列不足和 5 = 3a−k・5ペア列）・行 y9 空行。
- **(9,13) witness（K1800）への1点追加では k=22 に届かない**
  （構成的延長探索・全18出版基底・all/new 両モード・完全陰性）。
  witness は新構造。
- 9×14 catalog: sha256 pin 837d81db…・101,025 quads・
  gen_catalog --verify PASS + 独立監査 PASS（catalog_audit addendum）。

## 追記: K_2D(9,9) ≥ 18（14:38Z・K1809）

| 格子 | 区間 | 根拠 |
|---|---|---|
| K_2D(9,9) | **[18, 21]** | 下界: k=18 SA witness 2本（seed 3・442.4s・seed 4・580.6s・相異なる集合・Fraction 検査 C(18,4)=3060 組 0違反・2実装で両 witness 検証）。上界: K1758 予算定理（行対和予算 3t+u ≤ 15 の下で k を最大にするプロファイル (3,6,0,0)・k=21） |

- 奇数正方格で成長則 m+a−1 の予測 17 を反証。奇数 a 例外は
  (7,7)=14・(7,9)=16 に続き3例目。K1808 予想の下で (9,9)=18。
- witness A `[4,8,9,10,12,24,26,30,35,41,45,57,61,63,65,74,78,79]`
  （行 (t,u,v,R0)=(2,5,2,0)・列 (3,3,3,0)）・
  witness B `[1,3,7,16,18,19,29,32,34,44,49,54,60,63,65,77,78,80]`
  （行 (3,3,3,0)・列 (2,5,2,0)・A の転置型プロファイル）。
  両 witness とも K1808 等号形 2t+u=a+R0=9 を行・列両方向で飽和
  （行対和予算は非飽和 3t+u=11 < 15・(7,9) k16 witness と同型）。
- 検証スタック: verify_witness.py（Fraction・catalog-free・外心明示）+
  indep_verify_witness.py（main 出版版を byte-exact 取得）の2実装で
  両 witness 3060 組 0違反。タンパーコントロール（witness 1点置換→
  9違反検出）正しく発火（shv_indep/control_tamper_9x9_k18.json）。
- k=19 の SA 2 seeds は陰性（best_score 3/3・600s each・非証明）。
  k=19 witness は K1808 を反証する（2t+u−R0=10 > a=9 を要求）。
- 9×9 catalog（quads_9x9.json・29,152 quads・gen_catalog --verify PASS・
  sha256 e108c39c…）は SA 探索のみに使用（非出版・pin 記録のみ）。
  下界の正当性は catalog-free Fraction 検査に依存する。


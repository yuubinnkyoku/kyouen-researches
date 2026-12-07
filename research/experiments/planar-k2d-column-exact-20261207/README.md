# planar-k2d-column-exact-20261207

平面格子 {0..a−1}×{0..m−1}（禁止 = 4相異点が同一円周上 or 同一直線上）の
最大安全集合サイズ K_2D(a,m) の**飽和未満 (k < 3a) 厳密値パッケージ**。
2026-12-07 高速レーンセッション。

## 新結果（すべて有限完全列挙 + catalog-free Fraction 検査 witness による厳密値）

| 格子 | 値 | 上界の根拠 | 下界の根拠 |
|---|---|---|---|
| K_2D(6,10) | **15** | k=16 完全列挙（2P 9ラン + S 3ラン、全 found:false、計 374,801,940 nodes） | k=15 SA witness ×3（Fraction 検査 1365 組 0違反） |
| K_2D(6,11) | **16** | k=17 完全列挙（P-mode c=0,1,2、全 found:false、計 256,147,980 nodes） | k=16 SA witness（1820 組 0違反） |
| K_2D(6,12) | **17** | K1784 主張2（18点非存在、106,147,030 nodes・出版済み） | k=17 P-mode witness ×2（2380 組 0違反） |
| K_2D(7,14) | **20** | K1790 主張3（21点非存在・出版済み） | k=20 P-mode c=0 witness（3,187,874,828 nodes・4845 組 0違反） |
| K_2D(7,13) | **19** | k=20 完全列挙（P-mode c=0,1,2,3、全 found:false、計 12,008,888,596 nodes） | k=19 SA witness（3876 組 0違反） |
| K_2D(6,9) | **14** | k=15 完全列挙（3P 10ラン + PS 18ラン + E 3ラン、全 found:false、計 266,096,655 nodes・pack_enum5） | k=14 SA witness（1001 組 0違反） |

補助: (7,14) k=19 witness ×2（SA・3876 組 0違反）、(6,13) k=17 P-mode 陽性対照 ×3。
(7,13)=19 は K1792、(6,9)=14 は K1793 として出版。

## 進行中: a=8 列 (8,14)

| 格子 | 区間 | 根拠 |
|---|---|---|
| K_2D(8,14) | **[21, 24]** | 下界: k=21 SA witness（seed 4・141.1s・Fraction 検査 5985 組 0違反・K1794）。上界: K1758 予算定理 min(3a, m+2a−3)=24 |

- k=22 (=3a−2) の 2P 16ラン + S 4ラン完全列挙を進行中（pack_enum4・
  checkpoint/resume 15s・budget 900s/resume loop）。全ラン found:false なら
  K_2D(8,14) ≤ 21 → **=21**（線形域予測 K=m+a−1=21）。
- witness は 3P 型（列不足 {1,1,1}・k=3a−3）で、行 y6 は空行。
  出版済み小 witness（(7,14) k20・(7,13) k19・(6,13)/(6,12) k17）からの
  構成的延長（1-4点追加・全平行移動配置）はすべて陰性: witness は新構造。
- (6,13) k=18 T モードを pack_enum4 で再実行し K1784 の witness と
  byte-identical の結果（223,614,881 nodes・Fraction 3060 組 0違反）:
  pack_enum2（K1784）と pack_enum4（本 dir）の T モード交叉検証として記録。

## 構成的延長の完全排除と witness の maximality（追記 07:35Z）

`scripts/extend_k23.js`（catalog-free・det[[x²+y²,x,y,1]]=0 直接検査・
検証記録 `output/extend_k23_validation.txt`）で、出版済み全 17 種の小 witness
（(8,14) k21・(7,16) k21・(7,15) k20×2・(7,14) k20・(7,15)/(7,13)/(7,14) k19×4・
(6,13)/(7,12) k18・(6,12)/(7,11) k17・(6,11)/(6,13) k16・(6,9) k14）を
原点角落としに埋め込んだ構成的延長探索を完走（全 68 base×モード×対象、
**budget 中断ゼロ・全列挙**）:

- **(8,16) k=23**: new モード（基底箱外セルのみ）・all モード（盤面全体の
  空セル）とも全 17 基底で陰性（`output/ext_8x16_k23_{new,all}.json`）。
- **(8,15) k=22**: all・new 両モード、全基底（7×16 は埋め込み不可で skip）で
  陰性（`output/ext_8x15_k22_{all,new}.json`）。K1794 の 2 基底のみの
  陰性を全基底・全配置に拡張。
- 陰性は「k=22/23 witness が出版済み witness を部分集合として含む」
  という構成族の完全排除であり、一般の非存在証明ではない（README
  エピステミック状態参照）。SA・完全列挙が引き続き適用可能。
- **k21 witness は 8×14 上で inclusion-maximal**: 非 witness 全 91 セルが
  witness の 3 点と禁止四つ組を少なくとも 1 つ完成させる（最小 2・
  ヒストグラム {2:1, 4:3, 5:7, ..., 18:1}・
  `output/wit8x14_k21_violation_profile.json`）。この witness への
  1 点追加拡張は存在しない（有限全数検査）。K_2D(8,14) の上界とは独立な
  この witness の構造的事実。

## 列構造とモード

box は a 列 × m 行（点 id = x + a·y）。列キャップ ≤3（同一列4点は共線禁止）より、
k 点安全集合の列不足 d_i = 3 − n_i ≥ 0 の和は 3a − k。**各列は空でない**
（空列1つで不足 ≥3）。よって:

- k = 3a: 全列トリプル → T モード（pack_enum2 v2.2 と同一探索）
- k = 3a−1: 不足和1 → 1ペア列 + (a−1)トリプル列 → P モード（PAIRC=c、c=0..⌊(a−1)/2⌋、
  x 反射軌道被覆で完全。自己反射列 2c=a−1 は y1+y2 ≤ m−1 で標準化）
- k = 3a−2: 不足和2 → **2ペア列（2P）または 1単独列（S）のみ**
  - 2P（PAIRS=c1,c2）: c1<c2, c1+c2 ≤ a−1 を実行（x 反射で各軌道に
    c1+c2 ≤ a−1 の代表がちょうど1つ。ラン内標準化なし=過被覆で健全）
  - S（SINGLEC=c）: c=0..⌊(a−1)/2⌋ を実行
- k = 3a−3: 不足和3 → 不足の分割 {1,1,1}/{1,2}/{3} の3型のみ（pack_enum5）
  - 3P（TRIPS=c1,c2,c3）: c1<c2<c3, c1+c2+c3 ≤ ⌊3(a−1)/2⌋ を実行
  - PS（P1S=cp,cs）: cp≠cs, cp+cs ≤ a−1 を実行（ペア列と単独列は識別可能）
  - E（EMPTC=ce）: ce=0..⌊(a−1)/2⌋ を実行（空列1つ+トリプル列）

必要条件（K1758/K1759 出版補題）: C1（列 y ペア和の列間非交差。異列で同和の
2ペアは常に共円）、C2（行 x ペア和の行間非交差）、行帽 ≤3。完全 catalog
（禁止4点組 = 共円 or 共線、det[[x²+y²,x,y,1]]=0 で生成）を適用時点で強制し、
完全割付は自動的に catalog-clean。

## 検証

1. **T モード較正**: pack_enum3 (6,12) フル = nodes 106,147,030 / dead 105,664,544 /
   found:false が K1784 出版値と完全一致（cal3_6x12.json）。
2. **P モード陽性対照**: (6,13) k=17 が c=0,1,2 すべてで witness 発見
   （cal3_6x13p*.json・Fraction 検査 safe）。c=1 の witness は (6,12) k=17 witness
   と同一点列（埋め込み整合）。
3. **(4,7) 交叉検証（構造仮定なしブートフォース照合）**: brute.js が
   C(28,k) 全部分集合を列構造仮定なしで検査:
   - k=12: 安全集合 0（30,421,755 部分集合）→ T モード found:false 一致
   - k=11: 安全集合 0（21,474,180）→ P モード c=0,1 とも found:false 一致
     **（P モードの陰性意味論の独立検証）**
   - k=10: 安全集合 484（13,123,110）→ 484 は 2P 型 420 + S 型 64 に完全分解
     （他構造ゼロ・不足和2の強制の実証）。実行 6ラン（2P×4 + S×2）すべて
     found:true、witness はすべて 484 のメンバーかつ Fraction safe。
     x 反射軌道のサイズ対応も完全一致（例: 2P:0,2 の66 = 2P:1,3 の66）
   - (4,7)=10 は K1758 出版値と一致（第三の独立確認）
4. **pack_enum3/pack_enum4 同一性**: T・P 両モードで L0 スライス実行の
   nodes/dead/witness が完全一致（xv/equiv_summary.json）。
5. **(4,6) 交叉検証（pack_enum5・k=3a−3）**: brute.js が k=9 の全 388
   安全集合を列挙し、列構造分類は 3P型 240 + PS型 148 + E型 0
   （他構造ゼロ=不足和3分割 {1,1,1}/{1,2}/{3} の実証）。12ランのうち
   10陽性ランはすべて found:true・witness は全て 388 のメンバーかつ
   モード整合、**全388集合が実行ランの鏡像軌道代表で被覆**。
   E 2ラン found:false（brute の E型ゼロと一致）。k=10 は brute 0・
   2P/S ラン found:false で陰性意味論一致。3P 再実行で nodes/dead/found
   完全一致（決定論性）（xv5/xv5_summary.json）。
6. **witness 昇格**: 採用 witness はすべて catalog-free Fraction 3D 幾何検査
   （verify_witness.py・外心明示・全 C(k,4) 組）で safe。
7. **catalog**: gen_catalog.js --verify（健全性+完全性）PASS。
   ファイルは非出版・sha256 pin（catalog_sha256.txt）。7×14 の pin
   f7f22cea… は K1790 出版 pin と一致（byte-identical 再生成確認）。
   8×14（sha256 614905cd…・70,518 quads・--verify PASS）を追加。

## 観測（予想であり定理ではない）

- a=6 列: (6,6)=11, (6,7)=13, (6,8)=13, **(6,9)=14, (6,10)=15, (6,11)=16,
  (6,12)=17**, (6,13)=18（**m=6..13 が完結**）。傾き1の線形域 K=m+5 は
  **m=8..13 の6連続**で成立（停滞は m=7→8 の 13 の重複のみ）。
- a=7 列: **(7,13)=19**, **(7,14)=20, (7,15)=20**, (7,16)=21（m=13..16 が完結）。
  m=13,14 は K=m+6、m=15,16 は K=m+5。m=14→15 で値は 20 のまま停滞
  （K_2D(7,14)=K_2D(7,15)・3a−1 の重複）。
  **「K=m+(3a−m_stab) が m∈[m_stab−2,m_stab] で成立する」という素朴な延長は
  a=7 で反例**（a=6 では m_stab−3 まで延長）。線形域の下端は a によって異なる。
- a=8 列: **(8,14) ∈ [21,24]**（下界 21 は witness・K1794・a=8 列最初の確定値）。
  線形域予測 K=m+7（m=14 で 21）と下界が一致。k=22 完全列挙の結果で
  =21 か ≥22 かが決定する。
- SA の best_score 1 停滞は非存在の証拠にならない: (7,14) k=20 は SA 7 seed
  すべて best_score 1 だったが、P モード列挙が witness を発見した。
  (7,13) k=19 も seed 1-3 停滞の直後に seed 4 が witness を発見（停滞は
  存在・非存在のいずれの証拠にもならない）。(8,14) k=21 も seed 1-3 が
  best 2,2,1 で停滞した直後に seed 4 が witness を発見（3事例目）。

## ファイル

- `scripts/pack_enum3.js`: T/P モード列挙器（checkpoint/resume・L0 分割・catalog guard）
- `scripts/pack_enum4.js`: T/P/2P/S モード列挙器（k=3a−2 対応・本パッケージの新設計）
- `scripts/pack_enum5.js`: T/P/2P/S/3P/PS/E モード列挙器（k=3a−3 対応・
  (4,6) 交叉検証済み・K1793 の新設計）
- `scripts/brute.js`: 構造仮定なし全部分集合検査器（交叉検証用）
- `scripts/extend_k23.js`: 構成的延長探索器（catalog-free 直接 det 検査・
  追記セクションの全陰性と maximality プロファイルの根拠）
- `scripts/gen_catalog.js`, `scripts/verify_witness.py`, `scripts/hunt20_sa.js`:
  catalog 生成・witness 検査・SA（a7 実験 dir と同一コードのコピー）
- `output/`: 列挙・SA・検査結果（上表の根拠）
- `output/xv/`: (4,7) 交叉検証一式
- `output/xv5/`: (4,6) k=9 交叉検証一式（pack_enum5 の意味論検証・388 集合完全照合）
- `output/t69/`: (6,9) k=15 の 31ラン完全列挙
- `catalog_sha256.txt`: 使用 catalog の sha256 pin（catalog 本体は非出版・再生成可）

## エピステミック状態

6 厳密値は有限完全列挙（上界）と Fraction 検査 witness（下界）による厳密値。
(7,13)=19・(6,9)=14 を含む 6 厳密値は K1791/K1792/K1793 として出版。
(8,14) の下界 21 は K1794 として出版（上界 24 は K1758 予算定理・値域 [21,24]）。
列挙の健全性は (a) 列構造強制（列キャップ≤3 の全称的事実と鳩の巣）、(b) 反射
軌道被覆の被覆論法、(c) C1/C2 必要条件の出版補題、(d) catalog 完全性の二重構成、
(e) 較正・陽性対照・(4,7) ブートフォース交叉検証、で支えられる。SA は
ヒューリスティックであり失敗は何も証明しない（成功 witness は Fraction 検査で
昇格後にのみ採用）。標準 11×11 空盤・19 roots・二石 root {60,27}・第三手
{100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py
は sandbox に repo 全体がないため未実行（慣例開示）。

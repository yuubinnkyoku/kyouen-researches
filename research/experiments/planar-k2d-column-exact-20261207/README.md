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

補助: (7,14) k=19 witness ×2（SA・3876 組 0違反）、(6,13) k=17 P-mode 陽性対照 ×3。
(7,13)=19 は K1792 として出版。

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
5. **witness 昇格**: 採用 witness はすべて catalog-free Fraction 3D 幾何検査
   （verify_witness.py・外心明示・全 C(k,4) 組）で safe。
6. **catalog**: gen_catalog.js --verify（健全性+完全性）PASS。
   ファイルは非出版・sha256 pin（catalog_sha256.txt）。7×14 の pin
   f7f22cea… は K1790 出版 pin と一致（byte-identical 再生成確認）。

## 観測（予想であり定理ではない）

- a=6 列: (6,6)=11, (6,7)=13, **(6,10)=15, (6,11)=16, (6,12)=17**, (6,13)=18。
  傾き1の線形域 K=m+5 は m=10..13 で成立（m_stab(6)=13 の3つ下まで）。
- a=7 列: **(7,13)=19**, **(7,14)=20, (7,15)=20**, (7,16)=21（m=13..16 が完結）。
  m=13,14 は K=m+6、m=15,16 は K=m+5。m=14→15 で値は 20 のまま停滞
  （K_2D(7,14)=K_2D(7,15)・3a−1 の重複）。
  **「K=m+(3a−m_stab) が m∈[m_stab−2,m_stab] で成立する」という素朴な延長は
  a=7 で反例**（a=6 では m_stab−3 まで延長）。線形域の下端は a によって異なる。
- SA の best_score 1 停滞は非存在の証拠にならない: (7,14) k=20 は SA 7 seed
  すべて best_score 1 だったが、P モード列挙が witness を発見した。
  (7,13) k=19 も seed 1-3 停滞の直後に seed 4 が witness を発見（停滞は
  存在・非存在のいずれの証拠にもならない）。

## ファイル

- `scripts/pack_enum3.js`: T/P モード列挙器（checkpoint/resume・L0 分割・catalog guard）
- `scripts/pack_enum4.js`: T/P/2P/S モード列挙器（k=3a−2 対応・本パッケージの新設計）
- `scripts/brute.js`: 構造仮定なし全部分集合検査器（交叉検証用）
- `scripts/gen_catalog.js`, `scripts/verify_witness.py`, `scripts/hunt20_sa.js`:
  catalog 生成・witness 検査・SA（a7 実験 dir と同一コードのコピー）
- `output/`: 列挙・SA・検査結果（上表の根拠）
- `output/xv/`: (4,7) 交叉検証一式
- `catalog_sha256.txt`: 使用 catalog の sha256 pin（catalog 本体は非出版・再生成可）

## エピステミック状態

4 厳密値は有限完全列挙（上界）と Fraction 検査 witness（下界）による厳密値。
(7,13)=19 を含む 5 厳密値は K1791/K1792 として出版。
列挙の健全性は (a) 列構造強制（列キャップ≤3 の全称的事実と鳩の巣）、(b) 反射
軌道被覆の被覆論法、(c) C1/C2 必要条件の出版補題、(d) catalog 完全性の二重構成、
(e) 較正・陽性対照・(4,7) ブートフォース交叉検証、で支えられる。SA は
ヒューリスティックであり失敗は何も証明しない（成功 witness は Fraction 検査で
昇格後にのみ採用）。標準 11×11 空盤・19 roots・二石 root {60,27}・第三手
{100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py
は sandbox に repo 全体がないため未実行（慣例開示）。

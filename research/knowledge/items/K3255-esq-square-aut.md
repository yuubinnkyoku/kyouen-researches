---
id: K3255-esq-square-aut
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, grid, automorphism-group, complete-enumeration, element-order, rook-graph, line-graph, weight-enumerator, classification, minimum-words, kernel-triviality
aliases: [E_m x E_m minimum words cross words odd m, E_m x E_m minimum words pair words even m, Aut E_m x E_m is (S_m x S_m) semidirect C_2, Aut square product 2(m!)^2, transpose-form full cycle only m=2, E_m x E_m not cyclic for m>=3, square product cyclic classification complete, weight formula m(|u|+|v|)-2|u||v|, transpose extension of GRID-CYC, m=4 AGL(4,2) square exception regression]
relations:
  - type: resolves-open
    target: K3253
    note: "K3253 の open「転置つき Aut（(S_m×S_m)⋊C_2・E_3×E_3 型）への GRID-CYC 拡張で 9-cycle 不存在を機械化」を解決。TRANS-CYC（転置形 π(i,j)=(τ(j),σ(i)) の full m²-cycle は m=2 のみ・π² = grid(τσ,στ) 共役ペアの Σgcd 引数）と SQAUT（m≥3, m≠4 で Aut = (S_m×S_m)⋊C_2 つまり実現集合そのもの）の組合せで、E_3×E_3 の 9-cycle 不存在は全称機械化され、さらに全正方 m に拡張した。"
  - type: resolves-open
    target: K3254
    note: "K3254 の open「残りの gcd>1 積ケース（E_6×E_6 等）の cyclic 判定」の正方側 E_6×E_6 を解決（非 cyclic・Aut = 1036800 = 2(6!)²）。併せて K3254 の「m,n ≥ 3 かつ gcd > 1 ⟹ 非 cyclic」予想の正方データ点 m=5,6,8,10 を追加。非正方 (4,6) は K3256 へ。"
  - type: related
    target: K3223
    note: "E_3×E_3 アンカー（|Aut| = 72・9-cycle 0・非 cyclic）を本キットで S_9 全 362880 置換の完全探索として再取得し、構造論（SQAUT m=3: 72）と独立に一致。位数 hist {1:1,2:21,3:8,4:18,6:24}。"
  - type: related
    target: K3254
    note: "m=4 例外の回帰: E_4×E_4 = RM(1,4) を独立アフィン構成で word-by-word 照合（32語・{0:1,8:30,16:1}）。Aut = AGL(4,2) は K3254 の完全列挙の再掲。本項目の XMIN/SQAUT の m≠4 制限はこの例外のため。"
  - type: related
    target: K3225
    note: "積の cyclic 分類の正方側完結: gcd>1 でも E_2×E_n は cyclic、正方は m=2 のみ cyclic で m≥3 全て非 cyclic（E_3×E_3, E_4×E_4(K3254), E_5×E_5, E_6×E_6, …）。m=2 の転置形 4-cycle 2 個も本キットの全列挙で確認。"
  - type: related
    target: K3221
    note: "基本設定（E_m×E_n・dim = (m−1)+(n−1) − [m偶][n偶]）を正方で確定: 奇 m は dim 2m−2（|C| = 2^(2m−2)・表現一意）、偶 m は dim 2m−3（表現2価性で半減）。重量閉形式 wt = m(|u|+|v|) − 2|u||v| の因数分解 (2x−m)(2y−m) = (m−2)² / m(m−4) で最小語類を全称決定。"
  - type: related
    target: K3276
    note: "本項目の open「全称予想の非正方検証」を K3276 THM-GCD-NONCYC が解決（正方 SQ-NOCYC + 非正方 Aut 分類アセンブリで全称予想が全称証明）。COR-CYC-CLASS: E_m×E_n（m,n ≥ 3）は cyclic ⟺ gcd = 1。"
  - type: related
    target: K3297
    note: "正方 Aut = (S_m×S_m)⋊C_2（m ≠ 4）と full m²-cycle 不存在（TRANS-CYC）は thread B の K3234 m=n 行・Lemma 7 転置ケースと一致（K3297 照合・m=5 位数 28,800 一致）。"
artifacts:
  - research/experiments/esq-square-aut-1035z-20261225/README.md
  - research/experiments/esq-square-aut-1035z-20261225/scripts/esq_square_aut_verify.py
  - research/experiments/esq-square-aut-1035z-20261225/outputs/esq_square_aut_verify.json
  - research/experiments/esq-square-aut-1035z-20261225/outputs/esq_square_aut_verify.log
open_questions: "[2026-12-25 1825z 更新: 非正方 Aut の完全同定は K3273（(4,·) 族）+ K3274（両偶 ≥ 6）+ K3258（m 奇）で完成（Aut ≠ S_m×S_n ⟺ m = n ∨ 4 ∈ {m,n}・task 5 erratum 修正: 元の「min(m,n) = 4」は (3,4)（min=3・|Aut| = 2304）に対して誤り・K3297 R3/R5 で機械確認）。] [2026-12-25 1825z task 4 更新: 全称予想の非正方検証は K3276 THM-GCD-NONCYC で完了 ⟹ 全称予想が全称証明済み（正方 SQ-NOCYC + 非正方アセンブリ）。SQAUT の構造帰着（ローク/L(K_m) クリーク構造）の E_m×E_n への一般化（最小語が交差語になる条件 = 重量解析の非対称版）。[2026-12-25 1825z 更新: K3256 G_n の full Aut 同定は K3273 で解決（Aut = G_n・|Aut(E_4×E_6)| = 4,423,680）。]"
date: 2026-12-25
session: 2026-12-25 1035z fastlane
---

# E_m×E_m の Aut 完全分類: (S_m×S_m)⋊C_2 と非 cyclic 全称確定（K3253転置open・K3254正方openの解決）

## 主張（proved・全称 + 有限完全アンカー）

1. **XMIN-ODD（全称）**: 奇数 m ≥ 3 に対し E_m×E_m の最小語は
   ちょうど m² 個の交差語 w_ab = e_a⊗1_m + 1_m⊗e_b（重量 2(m−1)）。
   重量閉形式 wt(u⊗1+1⊗v) = m(|u|+|v|) − 2|u||v| の因数分解
   (2x−m)(2y−m) = (m−2)² の奇約数解析で最小解 (x,y) = (m−1,m−1)
   の一意性を全称証明。検証: m ∈ {3,5,7,9} 完全（類サイズ・
   交差語一致・ヒストグラム閉形式一致・m=9 は 65536 語）。
2. **XMIN-EVEN（全称）**: 偶数 m ≥ 6 に対し最小語は m(m−1) 個の
   ペア語（重量 2m）。因数分解 (2x−m)(2y−m) = m(m−4) の約数解析で
   {(2,0),(0,2),(m−2,m),(m,m−2)} がすべて同一語（表現2価性）。
   検証: m ∈ {6,8,10} 完全（m=10 は 131072 語・類 90）。
   m=4 では 2 = m−2 の衝突で交差語が最小類に現れ RM(1,4) に
   埋め込まれる（K3254 例外の重量論的な正体）。
3. **SQAUT（全称）**: m ≥ 3, m ≠ 4 ⟹
   **Aut(E_m×E_m) = (S_m×S_m)⋊C_2**（位数 2(m!)²）で
   全自己同型は grid 形か転置形。
   - 奇数経路: 最小類 = 交差語 → ロークグラフ（隣接 = 交差 m−2・
     行/列も異なる2語は交差 2 で非隣接）→ 最大クリーク = 行 m +
     列 m の 2m 個・非交被覆族 = ちょうど 2 → 語 ↔ (行,列) クリーク組
     → aut ↪ (S_m×S_m)⋊C_2。核は交差語の点インシデンスパターンの
     一意性で自明。検証 m ∈ {3,5,7} 完全。
   - 偶数経路: 最小類 = ペア語 → 同族交差 {0,m}・異族 4（m ≥ 6 で
     4 ∉ {0,m} により族が交差数だけで定義可）→ 同族構造 = L(K_m)・
     aut(L(K_m)) = S_m（star 復元: 最大クリーク = m star・各辺 2 star）
     → ≤ 2(m!)²。核同様に自明。検証: クリーク m ∈ {6,8}・
     aut(L(K_m)) DFS 完全 m ∈ {3,5,6} = 6, 120, 720。
   - m=3: **S_9 全 362880 置換の完全探索で Aut = 72 = 2(3!)²・
     9-cycle 0 を構造論と独立に確認**（最強アンカー・K3223 一致）。
   - m=5: 実現 28800 元全保存・distinct・位数 hist
     {1:1,2:795,3:440,4:5460,5:624,6:5640,8:3600,10:4080,12:4800,
     15:960,20:1440,30:960}・25 の倍数なし。
   - m ∈ {6,7}: 先頭 6000 サンプル保存（所属は全称証明）。
4. **TRANS-CYC（全称・純置換論法）**: 転置形 π(i,j) = (τ(j),σ(i)) が
   full m²-cycle ⟺ m = 2。証明: π² = grid(τσ, στ)（共役ペア）で、
   π m²-cycle ⟹ π² は単一 m²-cycle（m 奇）/ 長さ m²/2 の 2 cycle
   （m 偶）。grid のサイクル数 Σ gcd(|c|,|d|) ≥ k² と
   grid 不可能（lcm(c,d) = m² は c=d=m・gcd=1 を要求するが
   gcd(m,m) = m）で m 偶 ≥ 4 は矛盾、m 奇は grid 単一 cycle 不可能と
   衝突。検証: m ∈ {2,3,4,5} 全列挙（m=2: 4-cycle 2 個・
   E_2×E_2 cyclic（K3255 内回帰・K3225 整合））。
5. **SQ-NOCYC（全称）**: m ≥ 3 の全てで **E_m×E_m は非 cyclic**
   （m=2 cyclic・m=4 は AGL(4,2) に位数 16 なし（K3254））。
   SQAUT（Aut = grid∪転置形）+ GRID 不可能 + TRANS-CYC の合成。
   **正方族の cyclic 分類はこれで完結**。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlibのみ・約3.4秒・再実行 byte-identical 2回・
meta.elapsed_sec 以外）が 25 checks ALL PASS。重量ヒストグラムの
新規確定値: (7,7) {0:1,12:49,14:42,20:441,22:490,24:1225,26:1470,
28:70,32:294,42:14}・(8,8) {0:1,16:56,24:784,32:6510,40:784,48:56,
64:1}（相補対称）・(9,9) 14 重量クラス・(10,10) {0:1,20:90,32:2025,
40:420,44:18900,48:44100,52:44100,56:18900,60:420,68:2025,80:90,100:1}。

## エピステミック状態

XMIN-ODD・XMIN-EVEN・SQAUT・TRANS-CYC・SQ-NOCYC は全称証明
（因数分解解析 + クリーク構造帰着 + 核の自明性（点インシデンス
パターン） + 純置換論法）。数値アンカーは有限完全または決定的
サンプル。m=3 の S_9 完全探索は構造論と独立した同定確認。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
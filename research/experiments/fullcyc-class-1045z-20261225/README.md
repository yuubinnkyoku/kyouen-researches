# fullcyc-class: full N-cycle の共役類構造と #full = |G|/N 観測の正体（K3259）

- session: 2026-12-25 1045z fastlane（K3258 の直後・同一実行内第2キット）
- kit: research/experiments/fullcyc-class-1045z-20261225/
- K item: K3259-fullcyc-class
- 前提: K3258（THM-ODD-CLASS・#full = |Aut|/N 観測・DFS 値）・
  K3253（GRID-CYC・full-cycle 個数 (m−1)!(n−1)!）

## 主張（FULL-CYC-CLASS・全称・群論）

G を N 点上の置換群、c ∈ G を full N-cycle とする。このとき:

1. **C_G(c) = ⟨c⟩（位数 N）**。N-cycle の Sym_N 内中心化群は ⟨c⟩
   （古典・g c = c^k g の軌道追跡で初等的）で、G ∩ ⟨c⟩ ∋ ⟨c⟩。
2. **c の G-共役類は |G|/N 個の相異なる full N-cycle を含む**
   （#conjugates = |G|/|C_G(c)| = |G|/N・共役は full cycle を保つ）。
   よって **#full(G) ≥ |G|/N**（等号のない一般下界）。
3. **#full(G) = |G|/N ⟺ G の full N-cycle は単一共役類**
   （≥ が (2) で単一類から来るので、等号は全 full cycle が
   c に共役なことを強制する）。
4. **K3258 の観測「cyclic 積コードで #full = |Aut|/N」の正体は
   単一共役類性**である。一般の群には成り立たない:
   - C_6（正則）: #full = φ(6) = 2 > 1 = |G|/N（等号不成立・2 類）。
   - C_8（正則）: φ(8) = 4 > 1。
   - D_6（位数 12・6 点）: #full = 2 = |G|/N（等号成立・単一類）。
   - A_4（4 点）: full cycle なし（前提不成立・4-cycle は奇置換）。
5. **系（積コードへの適用）**:
   - grid 群 S_m×S_n・gcd(m,n)=1: #full = (m−1)!(n−1)! = |G|/(mn)
     （K3253 GRID-CYC の計数が |G|/N と一致 = 単一類の別表現）。
   - leak 例外 (3,4): #full = 192 = 2304/12、full 12-cycle の
     192 個は Aut 内で単一共役類（機械: 共役閉包が 192 個全体に一致）。
   - leak 例外 (5,4): DFS 値 36864 = 737280/20 と補題 (3) から
     単一共役類が**導出**される（機械直接確認は heavy・導出と明記）。
   - (3,5),(3,7),(5,6): grid なので単一類（機械: 共役閉包一致）。

## 証明の骨格

(1): c = (0 1 … N−1)。g c g⁻¹ = c^k となる g は軌道追跡で
g = c^j に限る（標準的）。(2): 共役類のサイズは
|G|/|C_G(c)|、写像 g ↦ g c g⁻¹ は類上で |C_G(c)| 対 1。
(3): (2) の類は full cycle のみから成り、他の full cycle があると
厳密な不等号。(4)(5): 個別確認。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/fullcyc_class_verify.py
（stdlib のみ・決定的・約 10-13 秒・再実行 byte-identical 2 回・
meta.elapsed_sec 以外）。**8 checks ALL PASS**:

| check | 内容 |
|---|---|
| stab_sanity | (3,4) stab 2304 全要素が Aut に属する（K3258 E34-RM と同一構成） |
| centralizer_34 | full 12-cycle c の stab 内中心化群 = ⟨c⟩（位数 12・集合一致） |
| class_34 | c の共役閉包 = 全 192 full cycle（単一類・集合完全一致） |
| grid_formula | grid 群 (3,4),(3,5),(3,7),(3,8),(5,6) で #full = gcd=1 のとき (m−1)!(n−1)!・それ以外 0 |
| grid_single_class | (3,5),(3,7),(5,6) grid 群で full cycle は単一共役類（共役閉包一致） |
| counterexamples | C_6（2>1・等号不成立）・C_8（4>1）・D_6（2=2・等号成立・単一類）・A_4（前提不成立） |
| lemma_bound | #full ≥ |G|/N が full cycle を含む全検査群（7 群）で成立 |
| dfs_regression | K3258 DFS 値回帰: (3,4) 2304/192・(5,4) 737280/36864・(3,5) 720/48・等号 ⟹ (5,4) 単一類は導出 |

## エピステミック状態

- FULL-CYC-CLASS (1)(2)(3): 全称証明（紙・初等群論）。
  機械は (3,4)・grid 群・反例群・下界の有限アンカー。
- (5,4) の単一類は DFS 値の等号 + 補題 (3) からの導出
  （機械直接の共役類列挙は |Aut| = 737280 で実施せず）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
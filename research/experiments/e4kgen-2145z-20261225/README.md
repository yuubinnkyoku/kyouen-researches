# e4kgen kit (2026-12-25 2145z fastlane)

K3289 E4KW-AUT: 一般 k 因子積符号 ΠE_{d_i} の次元・重量公式
(k 偶奇補正)・4 重積符号 E_m×E_n×E_p×E_q の最小語分類と Aut
完全分類・k = a+4 族 E_2^a×E_m×E_n×E_p×E_q への拡張。
K3288 open「E_2^a×E_m×E_n×E_p×E_q (k = a+4)」を解決する。

## 主結果

1. **LEM-KDIM** (全称): dim(Π_{i=1..k} E_{d_i}) = Σd_i − k −
   max(e−1, 0) (e = 偶数次元の個数)。カーネル = F_2^e の偶数和
   定数ベクトル (サイズ 2^{e−1})。k=3 は K3288 LEM-E3DIM の回帰。
2. **LEM-KWP** (全称・新規): wt(x) = (Πd_i −
   (−1)^{(k−1)·x(0)}·Πα'_i)/2・α'_i = Σ_j (−1)^{x(0..j..0)}。
   k 奇では符号相殠 (K3288 LEM-E3W = k=3 特例)・k 偶では
   (−1)^{x(0)} 補正が残る。
3. **LEM-E4BILIN**: k=4 では wt は成分重量 (s,t,a,b) のみで決まり
   wt = g₁(s,t)·G₀(a,b) + g₀(s,t)·G₁(a,b)。混合語排除が
   タプル全域の有限検証に帰着し、全語列挙不能な大次元でも
   完全検証できる。
4. **LEM-E4MIN** (クリーンレジーム: d_i ≥ 3・4 ∉・e ≥ 1・
   偶数次元 ≥ 6): min 語 = スライス族。シングル (軸奇 ∧ 他に
   偶 ≥ 1・wt = cross(i))・ダブル (常在・wt = 2·cross(i))。
   1 軸語の min(wt(u), d−wt(u)) 解析で support 強制を全称証明。
5. **THM-E4AUT-EVEN** (クリーンレジーム・全称):
   Aut(E_m×E_n×E_p×E_q) = (S_m×S_n×S_p×S_q) ⋊ (等次元軸置換)。
   K3288 適応: min スライス回復 (シングル = 超平面・ダブル = ∩
   トリック) → 面内制限符号 ⟨1⟩+E_×E_×E_ の Aut (4 ∉ dims により
   3-subtuple は K3235 全奇 or K3288 偶数因子クリーンの既証
   レジーム) → wt-2 分離語対角化 (m=4 補集合逃れは 4 ∉ で除外)。
6. **COR-K6GEN** (k = a+4): Aut(E_2^a×E_m×E_n×E_p×E_q) =
   S_{2^a} ≀ Aut(Q'')・#full = (2^a−1)!·((2^a)!)^{mnpq−1}·ν_4・
   ν_4 = (m−1)!(n−1)!(p−1)!(q−1)!·[pairwise coprime]
   (単一軌道 ⟺ lcm = mnpq は全称証明)。E_2^a = a 個の E_2 因子
   (長さ 2^a の反復符号・E_{2^a} とは別物)。mult 型除外は
   CONJ-MULT4 (85,536 個完全列挙 0 件・一般次元は推測)。
7. **OBS-E4-HAD**: (4,4,4,4) は 510 個の非ゼロ語が全て wt 128
   (k=4 では H 型退化が min 語層に現れる・k=3 obs4 と対照)。
   **OBS-E4-ODD**: (3,3,3,3) は min 36 < 54・54 語 (全奇混合)。

## 検証 (scripts/verify_e4kgen.py・決定的)

10 チェック ALL PASS (85.9s):

- dimk: 28 案例 (k=2..6) の echelon ランク = 公式。
- wk: 96,160 語 (k=2..6) で wt·2 + (−1)^{(k−1)x0}·Πα' = Πd_i
  (0 不一致)。
- minclass4: 22 案例の全語列挙で min 支持集合 = スライス予測
  (20 一致 + (4,4,4,4)/(3,3,3,3) の 2 観察)。
- mixbound4: 12 案例 (大次元込み) の全有効タプルで
  wt ≤ minval ⟹ スライス型タプル。
- slicerecov4: ダブル族の ∩ トリックで超平面分割が復元 (5 案例)。
- autgens4: 49 生成元 (軸内隣接交換 + 等次元軸転置) の基底所属。
- nondiag4: 非対角カーネル負例・対角正例。
- k6cell: E_2^a 細胞正準性・細胞符号 = Q''・hist[2^a·w] スケーリング
  (a ∈ {1,2}・6 案例)。
- nu4: full-cycle grid の軌道長 = lcm (320 タプル)。
- numult4: mult 型完全列挙 (3,3,3,3) 7776 + (3,3,3,5) 77760 =
  85,536 個・full cycle 0 件。

決定性: 別 cwd 再実行で log byte-identical・JSON は
meta.elapsed_sec 以外一致 (85.88s / 90.69s)。

## 使い方

```sh
python3 scripts/verify_e4kgen.py outputs            # 全チェック
python3 scripts/verify_e4kgen.py outputs --check wk  # 個別
```

stdlib のみ・外部依存なし。

# Claim: 2026-12-24 2250z — k 個 CRT 積符号補題 (E_{m_1}×…×E_{m_k} は cyclic・定義集合 = zero-residue 計数 ≤ k−2) proved + (5,3)(3,5,7)(3,5,11)(3,) computed 検証 + 境界 3 種 (E_3×E_3 非 cyclic 完全判定・E_2×E_n = x^n+1・E_2×E_2 = 反復) (K3223)

## Status: CLOSE (2026-12-24 fetch-back 検証済み: 出版 9 ファイルすべて remote main と byte-exact 一致・commit ac13da26)

## セッション

2215z fastlane の第 4 成果 (成果 3: K3222 CRT 積符号補題の出版後に
継続着手・K3222 の k 因子一般化)。n11 battery レーンのファイル群には
非接触。

## 主張

1. **補題 (proved・全称・K3223)**: m_1,…,m_k を pairwise coprime
   な奇数・N = Πm_r とする。グリッド積符号
   C = {x(i_1,…,i_k) = a^1_{i_1}⊕…⊕a^k_{i_k} : a^r ∈ E_{m_r}} は
   CRT relabel t = Σ_r M_r M̄_r i_r で長さ N の cyclic 符号で、
   定義集合は **S = {0} ∪ {t ≠ 0 : #{r : t mod m_r = 0} ≤ k−2}**
   (dim = Σ(m_r−1) = N−|S|)。双対 = {v : 各方向 r の fiber 和が
   i_r にわたり一定} (dim |S|)。証明: 単射性 (定数語と奇数長で
   kernel 自明) → CRT 対角シフトで cyclic → 文字和評価で S 上
   消滅 (zero-residue j ≤ k−2 なら各項に vanishing factor・t=0 は
   総重量 0) → S cyclotomic 閉 + 補集合計数
   (ちょうど k−1 個 zero = ⊔_r (m_r−1) 個) で次元計数が閉じる。
   k=2 は K3222 に帰着・k=1 は E_n (S={0}・x+1) に帰着し K3221 の
   x+1 場合と一致。
2. **検証 (computed・有限)**: (5,3) 回帰・(3,5,7) (GF(2^12)・全
   4096 語 belt-and-braces)・(3,5,11) (GF(2^20)・基底)・(3,) で
   shift 不変 ✓・零点集合 == 予測 S ✓・S 外証人 ✓・双対の独立 RREF
   fiber 特徴づけ + 次元一致 ✓。
3. **境界 1 (computed・完全)**: gcd≠1 の E_3×E_3 (長さ 9・dim 4) は
   Aut 全列挙 (9!) で |Aut| = 72 = (S_3×S_3)⋊C_2・full 9-cycle は
   0 個 → **どの relabel でも cyclic 同値でない** (有限完全な否定)。
   補助: 重量分布 {0:1,4:9,6:6} は cyclic [9,4] g=(x+1)³(x²+x+1)
   と同一だが同値でない (重量分布どまりの新実例)。
4. **境界 2 (computed + 証明)**: E_2×E_n (n 奇数) は生成多項式
   x^n+1 の cyclic [2n,n] 符号 (antipodal-constant・n=3,5 で集合
   完全一致)。K3221 の直和 (E_n)² (x²+1) と対をなす。
5. **境界 3 (computed)**: E_2×E_2 は反復符号 {0000,1111}
   (kernel = {(11,11)}・両因子偶数)。

## 検証

- product_kfold_lemma.py: ALL OK。GF(2^L) は既約多項式を Frobenius
  テストで探索してから構成 (ハードコードなし)・積符号は第一原理
  構成・双対は独立 GF(2) RREF (既知小例 3 つで unit-test)。
  依存なし (標準ライブラリのみ・外部データなし・出版済み kit からの
  import もなし)。

## エピステミック状態

補題・双対特徴づけ・境界 2 の一般形は全称証明。検証は構成側の有限
確認 (computed)。境界 1 は有限完全列挙による厳密な否定 (全称は
E_3×E_3 のみの主張)。将来の影例外への適用 (m=105 級の k=3 候補) は
conjectured。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施 (repo checkout なし・慣例開示)。

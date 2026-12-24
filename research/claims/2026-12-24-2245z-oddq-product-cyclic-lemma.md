# Claim: 2026-12-24 2245z — CRT 積符号補題 (E_m × E_n は cyclic・定義集合 = 軸の補集合 ∪ {0}) proved + (5,3)(7,3)(7,5) computed 検証 + q=89 Melas-even 強制の抽象化 (K3222)

## Status: CLOSE (2026-12-24 fetch-back 検証済み: 出版 9 ファイルすべて remote main と byte-exact 一致・commit 624ae02d)

## セッション

2215z fastlane の第 3 成果 (成果 1: q=89 cyclic 同型 + K3219 訂正、
成果 2: 直和型 cyclic 補題 K3221 の出版後に継続着手)。
n11 battery レーンのファイル群には非接触。

## 主張

1. **補題 (proved・全称・K3222)**: m, n を奇数・gcd(m,n)=1 とする。
   グリッド積符号 C = {x_{(i,j)} = a_i ⊕ b_j : a ∈ E_m, b ∈ E_n}
   ⊂ GF(2)^{Z_m×Z_n} (E_k = 長さ k の偶重量符号) は CRT relabel
   t = n·n̄·i + m·m̄·j で長さ mn の cyclic 符号になり、定義集合は
   **S = {0} ∪ {t ∈ Z_mn : t mod m ≠ 0 かつ t mod n ≠ 0}**
   (dim = m+n−2・|S| = 1+(m−1)(n−1))。証明: 単射性 (相補語は
   重量 m の語を E_m に強制、m 奇で矛盾) → CRT 対角シフト
   (i,j)↦(i+1,j+1) で cyclic → 文字和評価で S 上消滅
   (ζ̃ = α^{n·n̄} 位数 m・η̃ = α^{m·m̄} 位数 n・幾何級数 = 0・
   t=0 は総重量 0) → S の cyclotomic 閉性 + 次元計数で締め。
2. **双対特徴づけ (proved)**: C^⊥ = {v : 全 row 和が等しい かつ
   全 column 和が等しい} (row = CRT 剰余類 mod m・column = 剰余類
   mod n)。dim = (m−1)(n−1)+1 = |S|。
3. **検証 (computed・有限)**: (5,3)・(7,3)・(7,5) で積符号を第一原理
   構成 → CRT 全単射 → shift 不変 ✓ → |S| 計数・cyclotomic 閉性 ✓
   → 双対を独立 RREF 実装で計算し特徴づけ包含 + 次元一致 ✓ →
   (5,3) の零点集合を GF(16) 全語評価で {0,1,2,4,7,8,11,13,14} と
   直接確認 ✓。
4. **q=89 への適用 (既知結果の抽象的再証明)**: (m,n)=(5,3) で
   S = {0}∪C1∪C7 = K3220 の Melas 偶重量符号の定義集合。
   K_atom(q=89) = E_5×E_3 (K3219 グリッド同型) ならば、cyclic 符号
   として Melas 偶重量符号であることは本補題から**強制**される。
   「なぜ q=89 は Melas 偶重量符号か」への構造的回答:
   グリッド積 ⟹ CRT ⟹ 零点集合 = 軸の補集合 ∪ {0} ⟹ (5,3) では
   Melas-even。

## 検証

- product_cyclic_lemma.py: 3 ケース ALL OK。グリッド積符号は最初
  から構成 (外部データ不使用)・双対は独立 GF(2) RREF 実装
  (既知小例で unit-test)・GF(16) 演算は出版済み q89_cyclic.py
  (kit d46596bb) の sha256 固定 import。

## エピステミック状態

補題と双対特徴づけは全称証明 (量化範囲: m,n 奇数・gcd=1)。
検証は構成側の有限確認 (computed)。q=89 適用は既出版 K3219/K3220
の computed 同定の上の理論的帰結で、新規の数値主張なし。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
(repo checkout なし・慣例開示)。

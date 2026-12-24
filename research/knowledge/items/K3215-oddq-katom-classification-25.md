---
id: K3215
title: "K_atom 分類の完成 (computed・25/25): 全 25 影例外の縮約コード K_atom ⊂ GF(2)^m (dim 2k) の重量分布を全列挙して同定。E_3 (13 例外)・(E_3)^2 (4)・E_5 (3)・E_7 (1)・E_9 (1)・[15,6,6] (q=89) に加え、q=269 (k=6, m=15) は (E_5)^3 で**符号同型レベルで確定** (関係コード = rep^3・3 つの weight-5 双対語のサポートが 15 原子を 3 disjoint 5-block に分割→ K_atom = (rep^3)^⊥)、q=373 (k=4, m=17) は QR_17^⊥ (長さ 17 の 2 元 QR 符号 [17,9,5] の双対・重量分布 {0:1,6:68,8:85,10:68,12:34} が独立 QR 構成と厳密一致)。【更新 2200z/2330z/2215z】q=373 は K3216 で構成的同型確定 (17-cycle relabel)、q=89 は K3219 (5×3 グリッド積符号 E_5×E_3) + K3220 (cyclic {C0,C1,C7}・CRT で同一符号) で二重に構成的同型確定。**m | h は 25/25**、各ブロック長 n_i | h も 25/25 (3|h, 5|h, 7|h, 9|h, 15|h, 17|h)。UNIFORM-ATOM LAW は 25/25\""
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, code, weight-enumerator, qr-code, direct-sum, block-divisibility
aliases: [K_atom classification 25, (E_5)^3 at q269, QR_17 dual at q373, block length divides h, m divides h]
relations:
  - type: extends
    target: K3213
    note: "UNIFORM-ATOM LAW (16/16) を 25/25 に拡大。3 型分類を拡張: 直和型 ⊕E_{n_i} (Σ(n_i−1)=2k・Σn_i=m) と古典符号型 ([15,6,6]・QR_17^⊥)。「3k|h ⟹ (E_3)^k」の反例は引き続き q=89 のみ、「(2k+1)|h ⟹ E_{2k+1}」は反例なし"
  - type: depends_on
    target: K3214
    note: "251-401 拡大センサスの 9 新例外の kernel から計算 (katom_weights.py・2^dim 語全列挙)"
  - type: related
    target: K3209
    note: "q=269 (k=6, m=15) は 3k=18∤h・2k+1=13∤h で旧実現則の前提外。(E_5)^3 の実現でブロック長 h-整除則 (n_i | h) が実現則の最良後継候補に"
artifacts:
  - path: research/experiments/oddq-census-ext-251-401-20261224/outputs/katom_weights.json
    role: data
    note: "25 例外の K_atom 重量分布・古典候補との照合結果 (E_3×13, (E_3)^2×4, E_5×3, E_7, E_9, [15,6,6], (E_5)^3, QR_17^⊥)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/scripts/katom_weights.py
    role: verifier
    note: "K_atom 重量分布の全列挙と古典候補 (E_n・(E_3)^k・[15,6,6]) 照合"
  - path: research/experiments/oddq-census-ext-251-401-20261224/scripts/verify_katom_types.py
    role: verifier
    note: "(E_5)^3 の 3 畳み込み一致と QR_17 の剰余集合からの独立構成 (双対の重量分布まで一致)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/scripts/verify_relation_code.py
    role: verifier
    note: "関係コード (双対) の直接計算: q=269 は rep^3 + disjoint 5-block 分割で同型確定、q=373 は QR_17 の重量分布と一致"
  - path: research/experiments/oddq-census-ext-251-401-20261224/notes/notes-2150z.md
    role: log
    note: "型分類表・ブロック長 h-整除則・ANOMALY-EQUIVALENCE との相関 (異常例外のブロック長は 3 と互いに素)"
date: 2026-12-24
---

# K_atom 分類 (25 例外)

## 型分類 (computed・重量分布全列挙)

| 型 | m | 例外 |
|----|---|------|
| E_3 | 3 | 11, 17, 41, 83, 113, 137, 227, 251, 257, 281, 347, 353, 401 (13) |
| (E_3)^2 | 6 | 59, 107, 131, 179 (4) |
| E_5 | 5 | 109, 149, 389 (3) |
| E_7 | 7 | 167 (1) |
| E_9 | 9 | 233 (1) |
| [15,6,6] | 15 | 89 (1) |
| **(E_5)^3** | 15 | **269 (1・新)** |
| **QR_17^⊥** | 17 | **373 (1・新)** |

- q=269 (dim 12, m 15): W = {0:1, 2:30, 4:315, 6:1300, 8:1575,
  10:750, 12:125} = E_5 重量分布の 3 畳み込み。**関係コードが
  rep^3 で、3 つの weight-5 語のサポートが 15 原子を 3 つの
  disjoint 5-block に分割** → K_atom = (rep^3)^⊥ = (E_5)^3 が
  座標置換を除いて一意に確定 (符号同型・computed)。
- q=373 (dim 8, m 17): W = {0:1, 6:68, 8:85, 10:68, 12:34}。
  QR_17 (剰余集合 {1,2,4,8,9,13,15,16} + all-ones・[17,9,5]) の
  双対の重量分布と厳密一致 (QR 側・双対側の両方を独立構成で
  確認)。**更新 (2200z・K3216)**: 17-cycle 自己同型 σ を発見し
  構成的同型が確定 (σ(R)=R 全 512 語検証・relabel で cyclic 化・
  QR_17 と厳密一致)。
- q=89 (dim 6, m 15): **更新 (2330z・K3219 / 2215z・K3220)**:
  5×3 グリッド積符号 E_5×E_3 と構成的に同型、かつ CRT
  (Z_5×Z_3 ≅ Z_15) で cyclic [15,6,6] (定義集合 {0}∪C1∪C7・
  Melas 偶重量符号) と同一符号。Aut ≅ S_5×S_3。「[15,6,6]」の
  正体はグリッド積符号 = Melas 偶重量 cyclic 符号。

## 一般則 (観察・computed 25/25)

1. **UNIFORM-ATOM LAW**: kernel は h 列を m 同サイズ原子に完全
   分割 (零クラスなし)・m | h。
2. **ブロック長 h-整除則**: K_atom = ⊕ E_{n_i} (または単一古典
   符号) の各ブロック長 n_i は h を割る: 3|h (E_3/(E_3)^2)・
   5|h (E_5/(E_5)^3)・7|h (167)・9|h (233)・15|h (89)・17|h (373)。
3. **異常例外との相関**: ANOMALY-EQUIVALENCE の異常集合
   {109,149,167,269,373,389} のブロック長はすべて 3 と互いに素
   (5, 7, 17)、正常 19 例外はすべて 3 の倍数 (3, 6, 9, 15)。

## 未解決

- ~~QR_17^⊥ の同型証明~~ → **解消 (K3216・2200z)**: 17-cycle
  relabel で構成的同型確定。
- **ブロック分割の選択規則** (q=89 は (E_3)^3 (m=9) も可能なのに
  グリッド/cyclic の m=15 を選ぶ)。q=89 がグリッド積符号になる
  構造的理由 (E 行 σ 軌道選択からの必然性) は未解決。
- mod-24 順方向 (q ≡ 11, 17 mod 24 ⟹ dim > 0) の証明。q ≡ 11, 17
  (mod 24) ⟺ 3 | q+1 かつ (−2/q) = 1。

# log — 2026-12-24 2200z fastlane: QR_17 同型の構成的証明

## 経過

1. K3214-K3215 出版完了 (fetch-back 20/20 byte-exact・claims CLOSE
   d7b1bb2b) 直後に、K3215 の残課題「QR_17^⊥ の同型証明」に着手。
2. 方針: R ≅ QR_17 ⟺ Aut(R) が 17-cycle を含む (QR_17 は cyclic
   なので translation が自己同型・逆に 17-cycle があれば relabel
   で R は cyclic になり、長さ 17 の [17,9] cyclic 符号は
   定義集合 {0}∪QR / {0}∪NQR の 2 つで互いに乗法子同値)。
3. Aut(R) ⊆ Aut(G₃) (co-degree 保存) を利用し、G₃ (8-正則・
   co-degree {2:68, 3:68}) の 17-cycle を orbit backtracking
   (伸長時の (v_i,v_j)∈G₃ ⟺ (v_{i+1},v_{j+1})∈G₃ 枝刈り) で
   探索 → σ を発見 (数秒)。
4. σ(R)=R 全 512 語 ✓ → relabel → cyclic ✓ → QR_17 と集合として
   完全一致 (乗法子不要) → **構成的同型確定**。
5. アドデンダム (script・log・notes・MANIFEST 更新) と K3216 を
   出版。

## 成果

- K3216: q=373 の K_atom = QR_17^⊥ が符号同型として確定。
  K_atom 分類は 25 例外中 24 が同型レベル ([15,6,6] at q=89 のみ
  重量分布同定)。

## lessons

- 同型証明の実効手順: co-degree グラフ → その 17-cycle 探索 →
  全語検証 → cyclic 化 → 既知符号との集合比較。17 点程度なら
  純 Python の orbit backtracking で数秒。
- 「重量分布一致」から「同型」への昇格は、自己同型群の元
  (cycle) を 1 つ見つけるだけで足る場合がある (cyclic 符号の
  場合)。

## 次回レジューム

1. K番号は **K3217 以降**。
2. 候補: (a) q=89 の [15,6,6] 同定の同型レベル化 (Aut(K_atom)
   の構造探索・[15,6,6] は非 cyclic なので今回は困難・重量
   分布 + 自己同型群位数で近似)。(b) σ orbit の差分列
   (+1,+4,+4,+4,+1,−4,−4,−4,…) と原子幾何の関係。(c) ブロック
   長 h-整除則の理論化 (K3209 接続)。(d) mod-24 順方向の証明尝试。
   (e) センサス q ≤ 550 拡大。

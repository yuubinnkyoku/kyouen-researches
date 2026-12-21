# 2026-11-30 K1453: 五角形の対角線共点定理 (pentagon → conic nucleus)

高速レーン。着手時 HEAD `a0b0634c` (K1452 `0a87ae0a` の後に長期レーン k40/k41 log が出版済み・
path 非重複を list_commits で確認)。次のK番号は K1453 (items の新規追加は K1452 まで)。

## 動機

K1452 の残務 (b)「≥5点部分集合への δ(S) の一般化」に着手。
最初に立てた作業仮説は「4点→対角線 δ の塔が 5点→点、6点→直線…と続く」というもの。
実験 (tower_test) は 六角形で塔の停止を示したが、その「退化」個数が
q=8 で 84 = C(9,6)、q=16 で 12,376 = C(17,6) (= 放物線 conic の 6-subset 数)
と厳密一致したことが決定的な手がかりとなり、次の定理に到達した。

## 主成果 [PROVEN・全称・char 2]

**定理P (五角形・核共点)**: PG(2,q) (q=2^h) の任意の 5-arc S について、
5 つの部分四角形 Q_i=S∖p_i の対角線 δ(Q_i) は共点し、共有点は
S が決定するただ一つの conic C(S) の nucleus n(C(S)) である。

証明鎖:
1. 補題D' (任意 4-arc は GL(3) で {e₁,e₂,e₃,(1,1,1)} 化・対角点は常に相異なる共線)。
2. 補題N1 (5-arc ⟹ 一意の非退化 conic; frame 計算 + 標数2二次形式分類)。
3. 補題N2 (conic の PGL 推移性; 「conic 3点 + nucleus」を frame にして
   像 conic が XZ+Y² に強制される構成的証明)。
4. 補題N3 (内接四角形の δ ∋ nucleus; K1452 定理A の par4 δ=(σ₁,0,σ₃)・
   par3+INF δ=(1,0,σ₂′) の y 係数 0 ⟹ N を通る、を推移性で輸送)。
5. 定理P: 5 つの部分四角形はすべて C(S) に内接。

副産物:
- **系H**: 正則 hyperoval 5-subset の閉形式共有点。
  par5/par4+INF → N=(0,1,0)、
  par4+N {P(a),P(b),P(d),P(e),N} → **(σ₃,σ₂,σ₁)**
  (C(S)=X²+σ₁XY+σ₂XZ+σ₃YZ+σ₄Z²)、
  par3+INF+N {P(a),P(b),P(d),INF,N} → **(σ₂′,σ₁′,1)**
  (C(S)=XY+σ₁′XZ+σ₂′YZ+σ₃′Z²)。
- **K1451/K1452 定理C (par4/par3+INF 像 = tangent family) の構造的説明**:
  tangent family = nucleus を通る pencil = conic の接線全体であり、
  内接四角形の δ は conic の接線 (par4 は P(σ₃/σ₁) の、par3+INF は P(σ₂′) の)。
- **系D6**: conic 上の 6-subset ⟹ 6 つの部分 pentagon の共有点がすべて一致
  (退化)。H 内の conic は C₀ だけなので退化数 = C(q+1,6)
  (q=8,16 全列挙で厳密一致・q≤16 では逆も観察)。
  塔は六角形で停止。
- **補題D'**: K1445 定理D (対角点共線) に「対角点は常に相異なる」を補完。

## 検証

- probe 18/18 PASS (hyperoval 5-subset 全列挙 q=8/16/32 = 252/8,568/278,256、
  q=32 par4+N 全 35,960 件閉形式、一般 5-arc 各 3,000 (q=16,32,64)、
  **q=4 完全全列挙 (全 1,008 5-arc = conic 数 |PGL(3,4)|/|PGL(2,4)|)**、
  D6 計数、4-arc 対角点健全性)。
- 独立 verifier 10/10 ALL_OK (別既約多項式・log表・原始元探索・
  pencil-of-degenerate-conics による conic 構成・別ペア順の対角点、
  par4+N 閉形式は q=64 全 635,376 件)。
- 両スクリプト 2 走 byte 同一
  (probe out `6bef7e97…`・stdout `73bb2438…` / verify out `7ee2abb6…`・stdout `8acea1cd…`)。
- 開発バグ 7 件は PROOF.md §10 に開示
  (主要: GF(64) 可約多項式 x⁶+x⁵+x³+x+1→x⁶+x⁵+1、q=4 の 5-arc 期待値 336→1,008、
  verifier の α=2 非原始 → 原始元探索)。

## 出版

experiment dir `research/experiments/ag2q-pentagon-nucleus-concurrency-20261130/`
(kit 5 file + out 4 file) + K1453 item + K1451/K1452 に relation 追加 + 本 log、計 5 commits (kit+out 4・items/log 1)。
check.py/build.py は sandbox に repo 全体が無く未実行 (K1452 session と同じ扱い)。

## レジューム

- 次のK番号は **K1454** (要確認)。
- 候補: (a) 系H 閉形式の N5/N6 型への接続 (par4+N pentagon の
  C(S)=X²+σ₁XY+σ₂XZ+σ₃YZ+σ₄Z² と H の交点計数・五角形 category 別の
  C(S) と H の位置関係の全称分類)。
  (b) D6 逆向き (退化 ⟹ conic 上) の全称証明。
  (c) K1445 定理D との統合監査 (補題D' は独立に証明済みだが K1445 item 側への
  relation 整理)。(d) LS/monomial hyperoval への pentagon 側拡張
  (5-arc は一般に conic 上なので、LS hyperoval 内の 5-subset は
  par3+N 的な「conic に 2 点だけ乗る」型になり、対角線は nucleus を通らない
  — どの点を通るかの一般則)。
- 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。

## 訂正 (同日・出版後)

K 番号の衝突を検出: 並走 hourly 実行が単項式超楕円 M_d の δ(S) を K1453
(commit `2a997c27`・items/K1453-monomial-delta-hyperovals.md) として先行出版していた。
本五角形の成果は **K1454** に改番 (K1453-pentagon item は削除・
K1451/K1452 の relation target も K1454 に訂正・item 側の log artifact 参照は不変)。
実験 dir・PROOF.md・probe/verify/out は内容不変 (ファイル名に K 番号を含まず)。
次のK番号は **K1455** (要確認)。

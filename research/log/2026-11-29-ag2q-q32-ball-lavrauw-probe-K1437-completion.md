# K1437 完了: AG(2,32) Ball–Lavrauw 原典照合 + q=32 スペクトラムギャップ probe

- 日時: 2026-11-29
- 宣言: `research/log/2026-11-29-ag2q-q32-ball-lavrauw-probe-K1437-declaration.md` (commit 1ee1672a)
- kit: `research/experiments/ag2q-q32-ball-lavrauw-probe-20261129/` (commit 0ab68e87)
- knowledge item: `research/knowledge/items/K1437-q32-ball-lavrauw-spectrum-gap.md`

## 結果 (すべて宣言の事前登録表どおり・偏差ゼロ)

1. **原典照合 [DOCUMENTED]**: Ball–Lavrauw (arXiv:1908.10772v2) Thm 49/50/51
   の定理文を HTML 原典から抽出し照合。K1423 T3 の引用は正確。
   K1436 の「t≥q−√q+2 包含」観測は Thm 49 の系として定理昇格可能。
2. **T2 [PROVEN・全称・初等]**: S ⊆ hyperoval H, |S| ≥ q/2+2 ⟹
   u(S) = |H∩ℓ∞| ∈ {0,2}。K1435/K1436 の u 観測を全称化。
3. **T4 [PROVEN・全称]**: 完全 AG cap が hyperoval 包含なら C = H∩AG
   (|C| ∈ {q, q+2})。特に t<q の完全 cap は包含されない。
4. **T3 [PROVEN・q=32]**: 完全 cap サイズは ≤26 または {32,34}。
   ギャップ 27..31 は定理。一般形 (非平方/平方偶数 q) も PROOF.md に記載。
5. **実験 [HEURISTIC・SEED=73001]**: Part A u==hinf 250/250 (t∈{20,24,27,30,33})・
   Part B size_hist {15:50,16:3682,17:11578,18:4467,19:201,20:14,21:4,22:1,34:3}
   u_hist {0:19523,1:471,2:6}・Part C (MCMC t=24/25/26) contained 300/300・
   Part D 二峰 {34×6,32×2} vs ≤22 (bestBelow=22)・Part D2 (capAt=26) best=22。
   **23..26 帯の完全 cap は未発見のまま (未解決)**。

## 検証 (fail-closed・すべて PASS)

- Python 独立検証器 `verify_q32.py` (GF(32) を多項式乗算で独自構築・
  共線判定は斉次座標 3×3 行列式・JS の line 表に非依存・self-test で
  共線 3 点を reject する失敗能力を確認): **4127 checks ALL_OK**。
- 決定性: 全 5 part (A,B,C,D,D2) は 2 走 byte-identical (md5 一致・C/D は kit push 後の追試で確認)。
- fetch-back: kit commit 0ab68e87 から 3 ファイル (PROOF.md・verify_q32.py・
  part_C.json) を取得し byte-exact 確認。

## 更新した既存 item

- K1423: 「T3 の原典照合は未実施」→ K1437 で完了した旨を追記。
- K1436: 原典照合の残務を完了・u=|H∩ℓ∞| は T2 で全称化された旨を追記。

## スコープ外・不消費

AG(2,32) 完全 cap の 23..26 帯の (非)存在。u の t<q/2+2 側。
標準 11×11 空盤・19 roots・二石 root・第三手・S2・closure class は不消費。

## 備考 (運用)

本セッションで 1 コマンド 295s タイムアウトによる環境リセット・作業ファイル
消失が 2 回発生した。以降の probe は partwise 実行 (1 コマンド ≤90s) を
標準とする。実行順序の開示 (宣言前に公式 seed 実行が完了) は宣言に明記済み。

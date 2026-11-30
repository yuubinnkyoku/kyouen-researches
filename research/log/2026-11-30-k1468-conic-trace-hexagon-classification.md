# 2026-11-30 K1468: d=2^{h−1} の hexagon 完全分類 (崩壊三区分・補題BS)

高速レーン。HEAD `6cf9b6bc` (K1467 出版直後) から着手。K1464 のレジューム
候補 (c)「定理CT の残り hexagon 型」を選定: K1458 残務 (a) (det6 の閉形式)
は Wp 座標 132 単項×D 形式指数の 6×6 行列式展開が破綻的規模になるため
本セッションでは着手せず、代わりに K1464 が未分析のまま残した
M_{2^{h−1}} の全 6-subset 型 ({6有限}, {5有限+N}, {5有限+INF},
{4有限+INF+N}) の pentagon 崩壊の完全決定を目指した。着手前に
search_code で K1468 (0 件)・items path でも念のため確認 (K1461 衝突 lesson)。

## 到達した成果 (K1468・PROVEN + EXHAUSTIVE)

1. **観察(0)**: d=2^{h−1} では任意の hexagon S ⊆ M_d について
   S∖{INF} ⊆ C: X²+YZ なので、pentagon(S∖{INF}) = nucleus(C) = INF。
   **INF は常に 6 pentagon 点のうちの 1 点**。これは {5有限+INF} 型でも
   {4有限+INF+N} 型でも例外なく成立 (par5 の U も INF になる)。
2. **定理CT6 三区分**: 6 pentagon 点の完全一致 (at INF) ⟺ INF ∉ S
   ⟺ conic 内接。INF ∉ S なら S ⊆ C∩M_d。逆方向は Bézout: conic D が
   INF 含有 S を含めば D∩C ⊇ S∖INF (5点) → D=C か INF∈C で矛盾
   (line-pair 場合も各直線 ≤2 点)。K1455 定理D6c で INF 含有 S の
   pentagon 6 点は相異なり。
3. **計数**: 崩壊 hexagon = INF-free = C(q+1,6) (q=8: 84・q=16: 12376、
   完全列挙と厳密一致)、INF 含有 = C(q+1,5) (126/6188 一致)。
4. **補題BS (big sections)**: F(P(t)) = a1t^{2d}+a4t^{d+1}+a5t^d+a2t²+a6t+a3
   の係数比較 + t^e (e≤q−2) の一次独立性で、{P(t)}∪{N} が conic 上に
   載るのは d=2^{h−1} (X²+YZ) のみ、{P(t)}∪{INF} は d=2 (XZ+Y²) のみ、
   他の有効 d では {P(t)} 部すら載らない。h=2 では t⁴=t の衝突で基底
   kernel が 2 次元 {X²+YZ, XZ+Y²} になり、F(N)=0/F(INF)=0 がそれぞれ
   を選ぶ (両大切片の両立)。
5. **ミラー**: τ(x,y,z)=(y,x,z) で d=2 に輸送 (N/INF 役割交換・崩壊
   at N ⟺ N ∉ S)。
6. **q=4 境界**: hexagon は全体の 1 つのみ、pentagon 集合 {INF, N, 4×Wn}
   で全点相異なり (conic は 5 点しかもたず非内接 → D6c で全称)。

構造観察: q=8 の全 INF 含有 126 hexagon の pentagon multiset はすべて
{INF, W, W, W, W, W} (N は pentagon 点に現れない)。

## 検証

- probe_k1468.py 8/8 PASS (幾何機構: 対角点→δ線→共有点)。S1 conic 切片
  h=3..7 両 d・S2 補題BS h=3..7 有効 d 全グリッド (q+2 点系 kernel 0
  込み)・N0 q=4 境界・N1 q=8 d=4 完全 210 + type 国勢調査・N2 q=16 d=8
  完全 18564・N3 mirror d=2 q=8/16 完全・N4 q=32/64/128 層化標本 (d=2^{h−1}
  と d=2 それぞれ 1200/400/150)・N5 切片 5-subset 完全 (q=4/8/16 両 d)。
  約 7s。2 走 byte 同一 (out sha256 `7cb2c612…`)。
- verify_k1468.py 4/4 ALL_OK (完全独立: carryless shift-XOR 演算・Fermat
  逆元・実行時探索の第二原始既約多項式 (GF(4) は x²+x+1 のみなので
  共有 modulus にフォールバック・開示)・pentagon は純 conic-nucleus
  機構 (Veronese RREF + polar kernel) で対角線を全く使わない・行列式は
  bottom-up pivot)。V2 は q=4/8/16 の d=8 と d=2 両方を完全列挙。
  約 21s。2 走 byte 同一 (out sha256 `7c160e29…`)。

### 開発バグ (3 件・PROOF.md §3 開示)

1. probe の cross/dot を整数演算で書いてしまい (F.mul 未使用)、q=4 の
   境界チェックが即座に検出 (対角点の非共線)。記録前に修正。
2. N0 で global F の局所シャドウイング (q=128 の表が q=4 の点に適用
   される index error)。
3. N4 層化サンプラーで「もう一方の特殊点」を二重追加し得た (非 arc 化)。
   プールから除外して修正。

## 過大主張の回避

- INF 含有 hexagon の det6≠0 は q=8/16 完全列挙 + q≤128 標本の機械確認
  のみ。全称証明は K1458 残務 (a) (det6 の閉形式) に接続すると明記。
- 三区分・計数・補題BS・q=4 境界・ミラーは手証明で全称
  (Bézout・D6c・定理P・係数比較)。
- d ∉ {2, 2^{h−1}} の sporadic な conic 6-subset は本項では未分類
  (K1458 標本では 0 件)。

## 出版

1 commit・11 file: experiment kit 7 (MANIFEST/PROOF/fresh_run.sh/probe/
verify/out×2) + K1468 item + K1464 item 更新 (relation extended_by K1468・
定理CT 域の完成注記) + 本 log。push 前に HEAD 再取得・fetch-back byte
検証。check.py/build.py は repo 全体が sandbox に無く未実行 (開示)。

## レジューム (着手前に必ず最新 main 再取得・hourly 並走注意)

- 次の K 番号は **K1469** (search_code + items path で `K1469` の実在を
  必ず確認)。
- 候補: (a) K1458 残務 (a) det6 の閉形式 (Wp/U の D 形式指数のまま
  因子分解ルート: Δ₅ 可除は補題DV と本項の三区分から予想される構造
  「det6 = Δ₅ × G・G≠0 ⟺ INF∈S (d=2^{h−1})」の記号検証から)。
  (b) INF 含有 hexagon の pentagon 集合 {U, Wi} / {Wi, Wn} の d=2^{h−1}
  における簡約閉形式 (t^{2^h}=t の衝突で Wn/Wi が劇的に簡約される
  可能性・probe N1 の type 国勢調査が足場)。
  (c) 補題BS の d=6 (Segre) 拡張 (K1459 の d=6 観察層との接続)。
  (d) K1453 §5 開放問題。
- 作業tree `/home/user/work/kfast42/` は env リセットで消滅し得る
  (kit は main 出版 byte から fresh_run.sh 約 30s で再構成可)。
- push は sandbox 内 `file_system.read_file` → `github_app.push_files`、
  fetch-back は `get_file_contents` の `resource.text` で byte 比較。
- **標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費・nodes/wall は
  bookkeeping。**

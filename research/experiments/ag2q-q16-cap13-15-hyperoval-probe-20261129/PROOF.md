# PROOF — AG(2,16) サンプル cap 13/14/15 の hyperoval 包含と完全 13-arc witness (K1436, 2026-11-29)

宣言: `research/log/2026-11-29-ag2q-q16-cap13-15-probe-K1436-declaration.md`

## 0. 謝り入れ: K1435 resume (a) の q=16 側の採択

- K1429/K1435 の「中間層ゼロ」を一般偶数 q に拡張する第一歩として、不正則 hyperoval が
  存在する最小の q=16 でサイズ 13/14/15 (=q−3..q−1) の cap をサンプルし、
  (i) u-スペクトラム、(ii) hyperoval 包含 (18-arc への拡張可能性・constructive witness)、
  (iii) witness での u = |H∩ℓ∞| 相関、を測定した。

## 1. 主結果

1. **[WITNESS-VERIFIED] 完全 13-arc (PG(2,16))・hyperoval 非包含の witness**:
   seed 949 の greedy-restart で発見した 13-cap
   `S = [78, 241, 248, 25, 45, 27, 51, 0, 184, 42, 1, 131, 154]` (id=y·16+x) は
   **PG(2,16) で完全** (全 273 点が S または secant 上・u=0) かつ**いかなる hyperoval にも
   含まれない** (拡張 DFS が nodes=1 で即完全枯渇 = 1点も追加不能なので 18-arc は存在し得ず、
   独立 Python 実装の全数拡張探索でも確認)。**サイズ 13 = q−√q+1 (16−4+1) は
   Ball–Lavrauw Thm 50 (K1423 T3 と同一の expository 引用・原典照合は K1423 どおり未実施)
   の「hyperoval 非包含完全 arc ≤ q−√q+1」の上界ちょうどに到達**。q=8 での
   完全 6-arc (K1429/K1435 の escape 層, 6 = q−√q+1 の床) と同型。
2. **[HEURISTIC] サイズ 13/14/15 × 200 標本 (決定的 seed・greedy-restart)**:
   - **14/15-cap は 400/400 すべて hyperoval 包含** (constructive witness つき)。
     サイズ ≥ q−√q+2 = 14 では上記引用上界から包含が導かれる枠組みと整合
     (greedy サンプリングの hyperoval-bias を開示: greedy は hyperoval 状の形に成長しやすい)。
   - 13-cap は 199/200 が包含、唯一の非包含が上記の完全 13-arc (greedy が 13 で stall した
     もの = AG-maximal)。13 = q−√q+1 は保証の外側で、実際に両方が観測される境界層。
   - **u-スペクトラムは 600/600 標本で u∈{0,2} のみ** (u=1・u≥3 は皆無)。
   - **witness の無限遠点数は u(S) と 599/599 全一致** (u = |H∩ℓ∞|、K1435 T2 の
     q=16 での構造的再現)。
3. **[EXHAUSTIVE-bonus]**: 放物線 y=x² (+垂直無限遠点+核 ∞_{m=0}) の正則 hyperoval の
   16 点アフィン部分について、**全 C(16,2)=120 通りの 14 点部分集合が
   「H 外のアフィン点を一切追加できない」** (120/120・各 base 240 点を全検査)。

## 2. 限界・スコープ

- [HEURISTIC] 標本は greedy-restart (決定的 xorshift・seed 1..~1260) で、hyperoval 状の
  cap に偏る。包含率 400/400 は上界引用と整合するが全数主張ではない (t=14, 15 の
  AG(2,16) 全数 census は計算量が大きすぎ本キットの範囲外)。
- 完全 13-arc の非包含は数学的必然 (完全かつサイズ<18) であり「hyperoval を含まない」
  ことの全称は witness 1 個で確定。q=16 の最小完全 arc サイズ等の全数は未測定。
- u=|H∩ℓ∞| の一般偶数 q 証明は未解決のまま (q=8 全数 + q=16 標本の強い支持)。
- 標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費。

## 3. 実装と検証

- probe (Node): GF(16)=GF(2)[t]/(t⁴+t+1)。greedy-restart cap 成長・拡張 DFS
  (budget 3×10⁶ node・全標本で hit せず)・witness 記録。2 走 byte-identical。
- verify (Python, 完全独立): 共線判定で PG(2,16) の線を独自構築・arc/u/完全性を
  全 record 再検査・witness の 18-arc 性・包含・無限遠数==u を確認・完全 13-arc に
  対する独立実装の全数拡張探索 (追加不能を再確認)・核の一意性。
  **16 checks ALL=PASS**。
- 開示バグ (開発段階・すべて検出し修正): verify 初版の collinear が垂直線で全点 True
  (cross product の dx=0 退化)・line 重複 key の誤り・u の direction 復元を Node の
  line index 順に依存させた誤り (line 内の無限遠点から復元する方式に変更で解決)。
  probe 側: `const blocked` への再代入 (実行時即検出)。初期実験コード
  (probe_q16.js: hyperoval から 2 点除いて外部 1 点追加する構成) は
  「14 点部分集合に追加可能な外部点が存在しない」ため全 trial 空振り → bonus 検査に転用。

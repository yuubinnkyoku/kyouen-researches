# K1445 完了: 標数2 対角線定理 (u(S)=4 全称不在) + external h 偶数 max_u(4)=q−4 全称確定 (高速レーン)

日時: 2026-11-30T03:50Z / 実行: 高速レーン (Vibe, GitHub API 出版のみ・publish-then-execute)

## 出版物

- 宣言: commit `3cc40881` (research/log/2026-11-30-k1445-char2-diagonal-line-u4-absence-declaration.md・fetch-back byte-exact)
- kit: commit `b26893ec` (research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/・8 file・fetch-back 8/8 byte-exact)
- 完了 log: 本文件 / knowledge item: research/knowledge/items/K1445-char2-diagonal-line-u4-absence.md

## 結果 (宣言の事前登録表 10 項目と偏差ゼロ)

1. **補題M1 [PROVEN・全称]**: matching 方程式 Ei ⟺ 対角点 Di ∈ ℓ∞
   (λ-ラベル一致判定と対角点判定は external 全 c q=8,16 で完全一致・不一致 0)。
2. **定理D (対角線定理) [PROVEN・全称]**: 標数2 で任意の 4-arc の 3 対角点は
   相異なるかつ共線 (標準枠の直接計算: (1,1,0),(1,0,1),(0,1,1) ∈ X+Y+Z=0)。
   **任意の 4-arc・任意の回避直線で #held∈{0,1,3}・u(S)∈{3,5,6}・u=4 構造的不在**
   (チャート・hyperoval 非依存)。機械: char2 q=4..256 ランダム 4-arc 共線・非零 100%
   (P1)・ランダム arc+line q=8..128 held∈{0,1,3}・u=6−held 完全一致 (P2)・
   external 全 c q=8,16+先頭 c q=32 held2=u4=0 (P3/V3)。
3. **系1**: K1444 観察D を全称閉鎖。**系2**: u=3 ⟺ δ(S)=ℓ∞
   (#held=3 全事例で不一致 0・K1442 計数と整合: q=8 全 c 3・q=16 全 c 0・q=32 11=(q+1)/3)。
4. **定理E [PROVEN・全称]**: external h 偶数で S={P(0),P(c),INF,N} が #held=1 → u=5
   (E1: c≠1・E3: c²+c≠0・E2 成立。q=4..1024 で held=1・q=4 exhaustive で全 15 subset held=1)。
   **external h 偶数 max_u(4)=q−4 全称確定** → K1441 max_u(4) bookkeeping
   全セル (tangent q−2 / secant h偶 q−2, h奇 q−4 / external h奇 q−2, h偶 q−4) PROVEN 完成。
5. **対照定理**: 奇 p では対角点非共線 (Fano 公理) で u=4 実在
   (PG(2,5) 46,500 組・PG(2,7) 703,836 組・p=11 でも実在)。
6. **補足**: external ffff で E1+E2=(a+e)(b+d) (char 2 展開恒等式・GF(8) 全 32,768 組で零逸脱)。

## 検証

- probe 18 checks ALL true・2 走 byte 同一 (out/probe_k1445.json sha256 68c35e01…)。
- 独立 verifier 13 checks ALL_OK・2 走 byte 同一 (out/verify_k1445.json sha256 db26a88c…)。
  実装独立 (exp/log 表 vs carry-less 乗算+Fermat 逆元)・probe 出力 cell-by-cell 突合。
- fresh_run.sh FRESH-RUN OK (約160秒・全決定性)。
- 開発バグ 4 件を PROOF.md §9 に開示 (GF(256) 0x11B 非原始 (α=2 位数 51) → 0x11D+原始性 assert、
  V8 minDet 実装誤り (min(#held) → 6−max(#held))、V7 JSON キー型、P2 check 厳格すぎ)。

## 残務 (次の高速レーン候補)

- (a) u-ヒストグラム {5,6} 内訳の閉形式 (K1444/K1445 から継続・probe P3 hist にデータ)。
- (b) 対角線の 5 点以上への拡張 (k-arc の対角点構造と決定方向数の一般則)。
- (c) LS・monomial hyperoval への拡張 (K1444 scope 継続)。
- (d) 奇標数側の系統化 (u=4 の計数閉形式)。

標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・全 closure class は
全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。

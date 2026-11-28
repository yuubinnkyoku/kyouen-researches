# 完了log: PG(2,5) s=4 構造addendum残課題3点の解決 — 2026-11-28 (高速レーン)

宣言: research/log/2026-11-28-pg25-s4-orbit-structure-declaration.md (HEAD pin `b5f01b9a`)。
実験dir: research/experiments/pg25-s4-orbit-structure-20261128/。仮K番号: K1376。
所有セル: K1375 構造addendum レジューム (a)。n11 系・REMO cap16・W_24・8x29 系の並走レーンとは非衝突。

## 結果 (PG(2,5) 有限全数)

1. **size-13 軌道の frame からの明示構成 (K1375 次回課題を解決)**:
   S(F) = F ∪ 3対角点 ∪ 各6辺の「対角点の調和共役」は 4-safe 極大 13点。
   F↦S(F) は 15,500 frame ↔ size-13 軌道の全単射 (dump 双方向完全一致)。
   各 S 内で S を再現する frame はちょうど1個 (15,500/15,500)。
   4-secant 9本 = 6辺 + 3対角線。K1375 の「6点軌道」= 6辺の調和点集合。
2. **orbit15-4 (15,500・stab 24) の完全特徴付け**: S(ℓ,v,X) =
   X ∪ ⋃_{y∈ℓ∖X}(vy∖{v,y}) (31·25·C(6,3)=15,500 組) が全て 4-safe 極大で
   orbit15-4 と一意対応 (表現多重数は全て1)。ℓ = 唯一の 3-secant・
   v = stab の不動点・X = S∩ℓ。15,500 = #4-arcs の一致は偶然と確定。
3. **hist 同値対 (15-2/15-3) の分離不変量**: 含まれる conic (6-arc) 数 20 vs 22
   で分離 (軌道内定数は PGL 同変性・300サンプル×2 で機械確認)。
   5-arc 数 346/345 と per-point profile も分離。3点共線数・4-arc 数・
   4-secant 点対数は分離せず。

## 検証

- 較正: 出版 enum.c で dump 再生成 sha256 `9af9a06a...` byte一致 (出版 pin)。
  orbits.js 再分類は出版 orbits25s4.json と完全同一。zig 0.13.0 pin `d45312e6` 一致。
- 構成検証: JS 全件 (frame 15,500・triple 15,500・0失敗) + Python アフィンモデル
  独立実装全件 PASS。ラベル写像直線像 31/31 fail-closed PASS。map 済み frame
  {6,8,16,18} → 出版 rep `0x000739e7` 再現。orbit15-4 rep `0x006b5f27` 構成。
- 開示: 探索・検証は宣言出版に先行して同一 session で実施 (scratch)。
  kit 再実行で全数値再現可能 (out/verify_log.txt)。

## レジューム (着手前に必ず最新main再取得・hourly並走注意)

- (a) 残る未特徴付け軌道: 14 (regular)・15-0・15-1・15-2・15-3・16-0・16-1・16-3・16-4。
  15-2/15-3 は conic 数 20/22 という指標は得たが幾何学的構成は未取得。
- (b) size-13 軌道の Grundy (conic 10個包含などの構造は計算に使えるか要検討) は
  引き続き未計算 (重い・長期レーン候補)。
- (c) 他レーン所有中 (不参入): n11 系・8x29 系・closure ladder 系・REMO cap16・W_24。
- (d) **標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費。**

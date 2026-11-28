# 宣言: PG(2,5) s=4 構造addendum残課題 (size-13 明示構成・orbit15-4 特徴付け・hist同値対分離) — 2026-11-28

- 作業セル: 高速レーン・PG(2,5) s=4 構造addendum レジューム (a) (K1375・pg25-s4-orbit-census-20261128 の直接続編)。単一オーナー。
- HEAD pin (宣言作成時点): `b5f01b9a` (W_24 octad census 直後の main)。並走レーン (n11 twenty-first k02 reaudit・REMO cap16・W_24) とは無関係パス。
- 他レーン所有中 (不参入): n11 系全種・8x29 系・closure ladder 系・REMO cap16・W_24。

## 出版予定の成果 (いずれも PG(2,5) 有限全数・一般 q 外挿なし)

1. **A: size-13 軌道の frame からの明示構成**: frame F に対し S(F) = F ∪ 対角点3点 ∪ 各辺の対角点の調和共役6点 は 4-safe 極大 13点集合で、F↦S(F) は 15,500 frame と size-13 軌道の全単射。各 S 内で S(F')=S となる frame は一意 (全 15,500 で確認予定)。
2. **B: orbit15-4 (15,500・stab 24) の完全特徴付け**: S(ℓ,v,X) = X ∪ ⋃_{y∈ℓ∖X}(vy∖{v,y}) (ℓ 直線・v∉ℓ・X⊂ℓ, |X|=3) が全て 4-safe 極大で、(ℓ,v,X) 全 31·25·C(6,3)=15,500 組が orbit15-4 と一意対応。
3. **C: line_hist 同値対 (15-2/15-3) の分離不変量**: S に含まれる conic (6-arc) 数が 20 vs 22 で分離 (軌道内定数は PGL 同変性による)。

## 手法・較正 (kit に同梱)

- 出版 enum.c (zig cc 0.13.0) で dump 再生成し sha256 `9af9a06a...` (出版 pin) と byte一致を確認の上、JS で frame/triple 全件構成・dump との双方向一致・軌道割当、Python アフィンモデル独立実装で全件再検証、ラベリング写像は直線像 fail-closed 検査。
- 6.35MB dump は非出版 (sha pin のみ)。

## 開示

- 同一 session 内で探索・全検証実行が宣言に先行して実施済み (scratch)。成果の正当性は kit スクリプトの再実行で誰でも検証可能 (verify_log.txt)。「宣言→実行→kit→完了log」の通常鎖に対し実行が先行している点を開示する。
- 仮番号 K1376 (統合時再採番判定)。
- 標準 11×11 空盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。

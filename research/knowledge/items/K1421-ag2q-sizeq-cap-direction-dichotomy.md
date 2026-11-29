---
id: K1421
title: "AG(2,2^e) サイズq capの方向二分法: u∈{0,2}・u=2⟺hyperoval secant-section・u=2⟹完全 D=q−1 (K1418 開放問題(a) 構造半分、q=4,8 では全数で完全解決)"
date: 2026-11-29
type: finite-geometry
status: complete
experiment: research/experiments/ag2q-evenchar-sizeq-cap-direction-dichotomy-20261129/
declaration: 1833c211
kit: 255da0fa
---

# K1421: サイズq capの方向二分法

K1418 開放問題 (a)「サイズqの完全capは常にちょうど2方向未決定か」の構造半分を解決した。u(S) = cap S の未決定方向数とすると、**定理A/B/C + 補題L1 [PROVEN]**: 偶数 q≥4 の AG(2,q) の任意のサイズq cap で u∈{0,2} であり (u=1 は不可能・u≥3 も不可能)、u=2 ならば S は完全 cap で D=q−1。**系E [PROVEN]**: u=2 ⟺ S̄=S∪{∞₁,∞₂} が PG(2,q) の hyperoval かつ ℓ_∞ がその secant (S̄∩ℓ_∞={∞₁,∞₂}) — K1419 の exterior-line 切断 (q+2・全方向) の secant-line 版 (q・2方向未決定)。**命題F [PROVEN]**: u=0 の完全capが存在すれば PG(2,q) 偶次数の完全 q-arc になる (奇数qでは Segre の「q-arcは円錐曲線に含まれる」定理により存在しない) — 開放の残りはこれに帰着。

## 結果

1. **補題L1 [PROVEN・初等的]**: PG(2,q) q偶数の任意の (q+2)-arc は接線なし (全直線が0点か2点で交わる)。接線があれば残り q+1 点が P を通る q 本の直線に高々1点ずつしか乗れず矛盾。(K1419 補題A は特定 hyperoval での同一性質; L1 は任意の (q+2)-arc に対する版で二分法のエンジン。)
2. **定理A [PROVEN・全称]**: u≥3 と仮定すると S̄=S∪{∞₁,∞₂} が (q+2)-arc → L1 で全直線0/2点 → 第3未決定方向の q 本の平行線は各々 S̄ と≤1点 → 0点 → S の点が乗らない、で矛盾。
3. **定理B [PROVEN・全称]**: u=2 のとき外部点 P を通る S̄-secant は (q+2)/2=q/2+1 本、うち無限遠点を含むのは高々2本 → q/2−1≥1 本は S の2点を通る affine secant → 完全。D=q−1。
4. **定理C [PROVEN・古典引用]**: u=1 は不可能。S∪{∞₁} は oval、∞₁ での接線は ℓ_∞、Segre nucleus 定理 (q偶数で oval の接線は1点に共点) により核 n∈ℓ_∞ は別方向 d₂ の無限遠点で、n を通る全直線が接線 → d₂ の各平行線は S とちょうど1点 → d₂ も未決定、矛盾。nucleus 定理は引用 (キット内で再証明せず)、各点の接線一意性などの初等部分はキットで証明。q=4,8 全数で u=1 は 0 回 (機械補強)。
5. **[EXHAUSTIVE]** q=4: 全1,792 cap、サイズ4の840個で u-hist `[720,0,120,0,0,0]`、joint (u,完全) は u=0→720不完全/0完全・u=2→0/120完全、**完全⟺u=2**。q=8: 全9,136,800 cap、サイズ8の584,640個で u-hist `[564480,0,20160,0,…]`、u=0→564,480/0・u=2→0/20,160、**完全⟺u=2**。u=1・u≥3 は両全数で正確にゼロ (定理A/Cの全数検証)。per-k 較正は K1418/K1408 と完全一致 (完全 {4:120,6:48} / {6:959616,8:20160,10:12544})。
6. **[HEURISTIC・標本]** q=16: 一様ランダム6,000個 (seed 2/7) で u-hist `[4593,0,1407,0,…]`、u=2 の1,407個すべて完全・0不完全。q=32: 100個 (seed 3、rejections 533,162 開示) で u-hist `[76,0,24,0,…]`、u=2 の24個すべて完全。標本であり全数ではない。
7. **[HEURISTIC・SA風景]** u最大化アニーリング (q=16): u=0 初期化から400k iters で best u=0 (u=0 basin から出ない)、u=2 完全cap 初期化から2M iters・accepted=0 (swap-frozen)。定理A/Cと整合する観察。
8. **開放 (本item由来)**: (i) u=0 ⟹ 不完全 (⟺ K1418(a) の残り半分 ⟺ 偶次数 PG(2,q) に完全 q-arc なし、命題F)。q=4,8 は全数で確認済み、q≥16 は未解決。(ii) u=0 cap の構造 (hyperoval-section でないサイズq cap の標準族はあるか)。(iii) 奇数qでの二分法の対応物 (L1 は奇数qで偽なので別の議論が必要)。

## 検証

二重独立実装: capdich.js (Node・bitwise GF) が全出力を生成、verify_dich.py (Python・桁ごと GF(2)[t] 環・コード共有なし) が 2^16 全サブセット力ず検査で q=4 の joint (u,完全) ヒストグラムを二重計算・q=4/8/16/32 witness 検証 (cap/u/完全性/S̄ (q+2)-arc 射影3×3行列式/S̄ 全直線census 0/2のみ)・SA終端状態: **43/43 PASS**。検証器の det3 展開バグ (fh/di/eg 項の欠落) を発見・修正済みで開示 (log 参照)。fresh run: 出版キット fetch-back 14/14 byte一致、fetch-back scripts から再生成 8/8 byte 一致 (FRESH-RUN-OK)。

## 備考

- K1419 (hyperoval exterior-line 切断、宣言 6cc949b0) とは同一対象クラスの逆型切断で主張は独立・非重複 (宣言時に HEAD 4373d013 で確認)。
- 文献チェックは本環境では未実施 (二分法の構造は古典的に知られていた可能性がある; 主張は証明と repo 内構造接続 (K1418(a)、K1419、K1411/K1413 のPG対応) に基づく)。
- 11x11 空盤・19 central-reply roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。

# rtie-completion-0335z-20261215 (K2379 kit)

exact r-tie の定義域側・一般格子側の完結。11×11 盤面 census（凸定義域
での r-tie 完全分類: r=3 は 0・r=4 は 100 単位正方形・r>=5 は 0）、
ランク 2 格子の二分法（3-tie XOR 4-tie・直交基底特徴付け）、既出版値
との整合で構成する。stdlib のみ・float 不使用・Fraction/int のみ・
決定論的。

## 出版文脈

本 kit の開発中に、並走レーンが非制限 Z^n の r-tie 分類（本 kit の
part A/B が独立に到達していた丸め積構造と同等の CELL-NEC+DECOMP）
を K2377 として出版した。よって part A/B/E は K2377 の第三者独立検証
（Voronoi立方体sweepに対する丸め積ルート・別実装・別中心集合で
同一値）として位置づけ、part C/D が K2379 の新規成果（K2376(b)/
K2377(a) 凸定義域側・K2377(b) rank-2 格子側の決着）となる。

## 実行方法

```
python3 scripts/rtie_completion.py
```

約 2 秒/回。進捗行 → `RTIERC_OK checks=N failures=0` → JSON 1 行を stdout。
JSON は `output/rtie-completion-log.json` にも書かれる。
3 回実行して byte-identical・stderr 空（`output/run{1,2,3}.{log,err}`）。

## Parts

- **A: ROUNDING-LEMMA core（n=1..5）**。最近傍集合
  N(c) = prod_i N_i、N_i = {round(c_i)}（c_i が Z+1/2 でない）または
  {c_i-1/2, c_i+1/2}（c_i が Z+1/2）。brute（窓 floor-1..floor+2、
  |p-c| <= sqrt(n)/2 < 1.2 で安全）と product の一致、|N| = 2^k、
  単位 k-box 頂点構造、witness 領域の摂動（自由座標はサイズ保存・
  同一 round なら N 保存・半整数に当たると 2 倍化）。
- **B: TIE-CUBE-ZN 分類 brute（n=2,3,4,5）**。最近傍集合サイズは
  すべて 2^k (k=0..n)、tie はすべて軸単位 k-box。Z^3 の 8-tie 存在、
  Z^3 の 4-tie はすべて同一平面上の軸単位正方形、Z^2 の 2-tie 方向は
  2 軸方向（TIEDIR(Z^2)=4 ベクトル）。
- **C: 11×11 盤面 census**。全 C(121,3)=287,980 トリプルの 3-tie
  証明書ルート: 同一パリティ対 kill（179,080）→ 非原始 kill
  （100,356、うち collinear 0: 直線は高々 2 パリティ類しか通らない
  ため異パリティトリプルは同一直線上にない）→ 残り 8,544 トリプルは
  整数外心 scan で盤面内の厳格内部点（6,621）または追加境界点
  （1,923）を発見。よって盤面 3-tie は 0。円辞書ルート: 非同一直線
  トリプル全体の外接円（167,539 個の (中心, R^2)）をキーに on 点を
  蓄積し、4 点以上の円の空性を分類: 空かつ on=4 はちょうど 100 個の
  単位正方形、on>=5 の空円は 0。220 隣接対は丸め witness で 2-tie、
  100 単位正方形は丸め witness で 4-tie。
- **D: ランク 2 格子二分法**。Z^2、L_e = Z(2,0)+Z(0,1)、
  L_d = Z(1,1)+Z(1,-1)、A_2（Gram [[2,1],[1,2]]）。中心グリッドで
  最近傍集合サイズのヒストグラム: 矩形格子は {1,2,4} のみ、A_2 は
  {1,2,3} のみ。4-tie はすべて直交基底上の矩形（辺の直交性と
  行列式 ±1 を検証）。A_2 の deep hole {(0,0),(1,0),(0,1)}（中心
  (1/3,1/3)、R^2=2/3）は 3-tie。A_2 の直交基底不存在証明書:
  q_min=2、covol^2=3（|u||v| >= 2 > sqrt(3)）、窓内の全基底対で
  直交なし。直交基底の矩形は 4-tie（逆方向）。弦中点恒等式
  q(m-c) = R^2 - q(p-q)/4 を各格子の計量で検証。2-tie 方向は
  矩形格子で 2 方向、A_2 で 3 方向（Voronoi relevant vectors）。
  部分格子の tie 創出: (1,0) は Z^2 の点だが L_d/L_e の点ではなく、
  両者の 4-tie 円の厳格内部点。
- **E: 既出版値との整合**。K2376 R-TIE-Z2 {2,4} / R-TIE-Z3 {2,4,8}
  （r=1 は自明）、K2367 の盤面 220 隣接対、K2368 UNIT-BAND
  （中心 (1/2,t)、t は (-1/2,1/2) で 2-tie、端点で 4 隅に成長）、
  K2375 TIEDIR(Z^2)=4、矩形格子に 3-tie なし・A_2 に 4-tie なし。

## 手証明と kit の分担

- ROUNDING-LEMMA / TIE-CUBE-ZN（全 n）、TIE5+-CONVEX、TIE4-CONVEX、
  TIE3-CERT、RANK2-DICHOTOMY は手証明（item K2377 に記載）。kit は
  その各構造・系・境界ケースの独立機械検証と、盤面 census の完全列挙。
- 盤面 census の完全性: 3-tie は証明書ルートが全トリプルを kill、
  4-tie は円辞書が全非同一直線トリプルを通じて全円を列挙、
  r>=5 は TIE5+-CONVEX（手証明）+ 円辞書 brute の双方。
- 2-tie の盤面完全性は K2367（BBOX-EMPTY）による。kit は 220 対の
  witness 再検証のみ行う。

## 決定論性

乱数不使用（LCG は固定 seed 20261215・上位ビット抽出）。辞書は
挿入順で決定論的、JSON は sort_keys。float は全面禁止（Fraction と
整数のみ）。3 回実行で byte-identical、stderr 空。

## 開発中バグの開示（いずれも kit 自身の assert が検出、誤 PASS なし）

1. 円辞書のキーに R^2 を含めていなかった（同心円が merge され
   empty_ge5=20 の誤検出）。キーを (Sx, Sy, Dd, R2n) に修正。
2. LCG の下位ビット退化で n=5 の half-integer 座標が一度も生成されず
   サイズが {1} に張り付いた。上位ビット抽出に修正し、n=5 には
   構造化 32 パターンも追加。
3. 隣接対 witness の中心式を (2y+1)/4 と書いていた（正しくは
   (4y+1)/4 = y+1/4）。180 対で FAIL → 修正。
4. 2-tie 方向の収集が sorted 正規化で ± を collapse するのに
   4 ベクトルとの一致を期待していた。2 方向との一致に修正。
5. C(121,3) の見積り 288,980 は誤り（正しく 287,980、kit が訂正）。

---
id: K1474
title: "M_4 上 k≥8 quadric の完全国勢調査 (q=32/64/128 EXHAUSTIVE): 命題E8 (k≥8 ⟺ a≠0 かつ g=x^8+bx^5+cx^4+ex^2+fx+g0 が 8 根)、系NORM (λ³-b 正規化・q=128 で cube 全単射により b=1 に 1 类・q=64 で 3 类)、分類定理 (b=0=flats・q=64 非flat は全て line pair・q=128 非flat 585,216 個は全て conic)、Frobenius 軌道 660 (658×7+2×1) [PROVEN (E8/NORM/分類判定は全称) + EXHAUSTIVE q∈{32,64,128}]"
kind: proposition
status: computed
topics: [geometry]
aliases:
- "[PROVEN・全称] 命題E8: d=4・GF(2^h) で quadric C (a≠0 に正規化) が |C∩M_4|≥8 ⟺ F(t^4,t,1)=0 が GF(q) に 8 根をもつ ⟺ g=x^8+bx^5+cx^4+ex^2+fx+g0 (サポート {0,1,2,4,5,8})。a=0 なら次数論証で |C∩M_4|≤7 (a=e=0 は F=X(bY+cZ)+... で ≤4)。8-subset T ↔ sparse g は全単射で fiber>8 は存在しない (deg 8)。b=0 ⟺ T がアフィン 3-flat (K1472 定理F)。"
- "[PROVEN・全称] 系NORM: σ_λ(x,y,z)=(λx,λy,z) は (b,c,e,f,g0)→(λ³b,λ⁴c,λ⁴e,λ⁵f,λ⁸g0) で count(b)=count(λ³b)。q-1=127 素数では cube map が全単射で非flat 国勢は b=1 の 4,608 解の 127 倍に畳める。q=64 では cube 類 3 (各 21 元)。conic/line pair 型は λ-軌道上不変 (collineation)。"
- "[EXHAUSTIVE q∈{32,64,128}] 国勢: k≥8 総数 q=32: 620 (全て flat・非flat 0)、q=64: 51,480 = flats 11,160 (=1395・8) + 非flats 40,320 (=21・1,920)、q=128: 774,192 = flats 188,976 (=11811・16) + 非flats 585,216 (=127・4,608)。k=9 (e=0・N∈C): q=64 で 72 (全て flat conic)、q=128 で 18,288 (flats 2,032 + 非flats 16,256=127・128)。q=32 の 620 は K1469/K1472 出版値と一致 (校正)。"
- "[EXHAUSTIVE + 幾何交叉検証] 分類: q=64 の k≥8 は conic 8,640 (全て flat・1,080 個の uniform-conic subspace) + line pair 42,840 (flats 2,520 = 315 個の uniform-linepair subspace ×8 + 非flats 40,320)。非flat conic は q=64 で 0 個。4 点直線 336 本の M_4 外交点 pair 42,840 が line pair 総数と完全一致 (独立幾何ルート)。q=128 の非flat 585,216 個は全て conic 型 (polar 判定で例外 0・全例 129 点)。K1472 の予測「q=64/128 で k≥8 が flat のみか」は q=64 (line pair) でも q=128 (conic 585,216) でも否定、下界 (定理F 十分方向) は正確だった。"
- "[EXHAUSTIVE q=128] Frobenius 構造: 正規化 b=1 の 4,608 解の平方軌道は 660 個 (size 7 が 658・size 1 が 2)。size-1 は GF(2) 係数の固定解 (例: g=x^8+x^5+x^4+1・k=9)。全例で非 XOR-closed・conic・129 点・τ-ミラー (F(Y,X,Z)、M_4→M_32) が k を保存。"
- "[PROVEN・全称] char 2 quadric 分類判定: polar 双線形形式の根基 ν=(f,c,b) (b=c=f=0 は double line) に対し Q(ν)=af²+ec²+g0b²+bcf ≠0 ⟺ conic (q+1 点)、=0 ⟺ line pair (2(q+1)−1 点)。probe は閉形式、verify は 3×3 連立のガウス消去で独立実装し全分類一致・点数全数で検証。"
relations:
- type: extends
  target: K1472
  note: 'K1472 の PREDICTION「q=128 で k≥8 国勢が flat のみからなるかは開放」を完全国勢で閉じる: 非flat は 585,216 個存在し全て conic 型 (q=32 との対比で「flats のみ」は q=32 固有の現象と確定)。定理F の下界 11811×16 と a2=0 の ≥2,032 個 (k=9) は正確。系DIV31 の q=32 分析の q=64/128 拡張として Frobenius 660 軌道・λ 正規化 (系NORM) を確定。'
- type: extends
  target: K1469
  note: 'K1469 の sporadic 行 (q=32 d=4: k=8 620 個) を q=64/128 の d=4 に拡張した完全国勢。d=6 (Segre) の q=64/128 国勢は本項の範囲外で残務。'
- type: depends_on
  target: K1472
  note: 定理F (b=0 ⟺ 3-flat・P_U のサポート {0,1,2,4,8}) と部分空間調査 (155/1395/11811・a2=0 の 0/0/9/127) を b=0 側の校正に使用。
artifacts:
- path: research/experiments/ag2q-q128-conic-census-monomial-20261130/PROOF.md
  role: proof
  note: 命題E8・系NORM・grid census (fiber 8 重計数と g0=0 の列初期値 1 の根拠)・char 2 分類判定・q=64 幾何交叉検証・開発バグ 5 件の開示、制限 (d=6/q=256/N_norm の理論説明/k=6・7 sporadic は open)
- path: research/experiments/ag2q-q128-conic-census-monomial-20261130/probe_k1474.py
  role: verification
  note: 主実装 (第一原始多項式 0x13/0x25/0x43/0x83・log/exp 表・cell layout c・q+g0・e-外側ループ)。全 assert PASS (~36 s)。
- path: research/experiments/ag2q-q128-conic-census-monomial-20261130/verify_k1474.py
  role: verification
  note: 独立実装 (第二原始多項式・carryless 乗算で MUL 表構築・転置 cell layout g0・q+c・f-外側ループ・greedy canonical basis 部分空間列挙・ガウス消去 polar 判定)。probe 全数値・全例題と照合 ALL_OK (77 checks) (~26 s)。
- path: research/experiments/ag2q-q128-conic-census-monomial-20261130/fresh_run.sh
  role: verification
  note: probe/verify 各 2 走 + sha256 + cmp の自動再現性確認。両方 byte 同一を確認済み。
- path: research/experiments/ag2q-q128-conic-census-monomial-20261130/out/probe_k1474.json
  role: data
  note: 主数値 (q32/q64/q128 辞書・例題・flat checks・Frobenius 軌道)。
- path: research/experiments/ag2q-q128-conic-census-monomial-20261130/out/verify_k1474.json
  role: data
  note: '検証結果 (V1〜V5・all_ok: true)。'
---

# M_4 上 k≥8 quadric の完全国勢調査 (q=32/64/128)

## 命題と範囲

GF(2^h) (h=5,6,7)、d=4 の単項式曲線
M_4 = {(t^4,t,1) : t∈GF(q)} ∪ {(1,0,0),(0,1,0)}
上で、非零 quadric F = aX²+bXY+cXZ+eY²+fYZ+g0Z² について
|C∩M_4| ≥ 8 となる (q, C) を**全数列挙**した。
d=4・2d=8<q なので K1472 命題V の Vieta 特性化が適用でき、
k≥8 ⟺ a≠0 かつ g=x^8+bx^5+cx^4+ex^2+fx+g0 が 8 根 (命題E8)。

## 主結果

| q | k=8 | k=9 | k≥8 計 | flats (b=0) | 非flats (b≠0) |
|---|-----|-----|--------|-------------|---------------|
| 32 | 620 | 0 | 620 | 620 | **0** |
| 64 | 51,408 | 72 | 51,480 | 11,160 | 40,320 (全 line pair) |
| 128 | 755,904 | 18,288 | 774,192 | 188,976 | 585,216 (全 conic) |

- q=64 内訳: conic 8,640 (全て flat) + line pair 42,840。4 点直線 336 本の
  M_4 外交点 pair 42,840 と幾何学的に完全一致 (独立交叉検証)。
  1,080 個の subspace は 8 coset 全て conic、315 個は全て line pair (mixed 0)。
- q=128: 正規化 b=1 解 4,608、Frobenius 軌道 660 (658×7+2×1)。
  非flat 585,216 個は polar 判定で全て conic・全例 129 点・非 XOR-closed・
  τ-ミラーで k 不変。
- k=9 (e=0): q=64 で 72 (9 個の a2=0 subspace ×8 coset・全 conic)、
  q=128 で 18,288。

## 新規性

1. K1472 の予測 (q=128 で flat のみか?) を否定: 非flat conic が大量に存在。
   「Vieta quadric が全て flat」は q=32 固有。
2. q=64 では非flat が全て line pair 型 (4 点直線対) で、q=128 では全て
   conic 型という型の転移を発見。
3. Frobenius 軌道構造 660 = 658×7 + 2×1 の確定 (GF(2) 固定解の存在)。

## 根拠

- 完全列挙 (grid census): 各 (b,e,f) について s≠0 の fiber cell を
  q×q grid で 8 重計数。b=0 の grid 総数が 3-dim 部分空間列挙
  (155/1395/11811 × coset 8) と厳密一致で校正。
- 独立検証: verify は第二原始多項式 + carryless 乗算 + 転置 layout +
  canonical basis 列挙 + ガウス消去分類の完全独立実装で probe の全数値・
  全例題 (probe 側の体での再計算を含む) と照合、ALL_OK (77 checks)。
- 再現性: probe・verify とも 2 走 byte 同一 (sha256 を MANIFEST に記録)。

## 限界 (過大主張の排除)

- 本項は d=4・q∈{32,64,128} の有限全称のみ。d=6 (Segre) の q=64/128、
  q=256、k=6/7 sporadic の構造は open。
- N_norm=4608 (q=128) の群論的説明はなく、現状は完全列挙の数値。
- 11×11 空盤 (19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class) は全時点 UNKNOWN のまま。

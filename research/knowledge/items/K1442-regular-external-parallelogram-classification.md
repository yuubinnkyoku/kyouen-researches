---
id: K1442
title: "正規形 external chart のチャート平行四辺形の完全分類: 型A {P(b),P(b+1),INF,N} (b²+b=c+1) と型B ψ_c 軌道、計数 (q+1)/3 ⟺ h 奇数 [PROVEN]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称] 正規形 H={(t²,t,1)}∪{(1,0,0),(0,1,0)}、external chart ℓ∞: Y=X+cZ (Tr(c)=1) のチャート平行四辺形は (i) 型A {P(b),P(b+1),INF,N}（b²+b=c+1）と (ii) 型B {P(y),P(ψy),P(ψ²y),N}（ψ_c(y)=(by+c)/(y+b+1), b²+b=c+1）のみ。有限4点・有限3点+INF は不可能（K4 1-因子分解 + 対称式計算）。"
- "[PROVEN・全称] 計数: h 奇数なら計 (q+1)/3 個（型A 1 + 型B (q−2)/3）、h 偶数なら 0 個。型B は fixed-point-free order-3 Möbius ψ_c の PG(1,q) 有限軌道と全単射（Cayley–Hamilton: M²+M+I=0, det=1, tr=1 ⟹ ψ³=id、不動点=x²+x=c の根で Tr(c)=1 により存在せず）。h 偶の不能: 型A は Tr(c+1)=1、型B は Frobenius 判定 (by+c)(y+b²+1)+(b²y+c)(y+b+1)=(b²+b)(y²+y+c) により ψ(y)∈GF(q) ⟹ y²+y=c が Tr(c)=1 で不能。"
- "[FINITE・bookkeeping] max_u(4) 新記録: q=64 (h=6, c=32): 60、q=128 (h=7, c=1): 126=q−2。q=64 は予想B の 2t−3 則セル (q+4−8−… t=4 は 2t−3=5 ではなく平行四辺形非存在でも 60)。全称主張ではない。"
relations:
- type: resolves
  target: K1441
  note: '予想D「regular external chart 平行四辺形存在 ⟺ h 奇数」を証明で解決。K1441 の出版値 (q=8: 3, q=32: 11) と完全一致。'
- type: extends
  target: K1440
  note: 'external chart (hinf=0) の平行四辺形構造の完全決定。max_u(4) の細胞 (q=64: 60, q=128: 126) を追加。'
- type: related
  target: K1441
  note: 'L1 (決定方向数3 ⟺ 平行四辺形) と接続: h 偶数の regular external では平行四辺形なし ⟹ max_u(4)=q+1−min…の 2t−3 側に寄与。'
artifacts:
- path: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/PROOF.md
  role: proof
  note: 型分類・(I)(II) 導出・ψ³=id・h 偶奇 trace 論法・限界・開発バグ開示
- path: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/probe_k1442.js
  role: probe
  note: 決定的 (SEED=73006 未使用)。P1 ブルートフォース 4-subset q≤128 (q≤32 全 external chart, 64/128 は 2 chart)、P2 ψ 軌道 q≤2048、P3 σ 全列挙 q≤2048、P4 max_u(4)
- path: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/verify_k1442.py
  role: verifier
  note: 完全独立実装 (桁ごと GF・辞書幾何・置換軌道・GF(2)[x,b] 恒等式)。V1..V10 計 56 checks ALL OK、2 走 byte 同一 (sha256 360bd49a…)
- path: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/out/probe_k1442.json
  role: data
  note: 公式出力 40 parts・2 走 byte 一致 (sha256 92efdea4…)
- path: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/MANIFEST.md
  role: manifest
- path: research/experiments/ag2q-regular-external-parallelogram-classification-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN OK (probe 再生成 JSON 同一 + verifier ALL OK)
scope: 定理は正規形 (conic+nucleus) hyperoval の external chart に限る。他の hyperoval (LS・monomial) への拡張は残務 (内部チャート (hinf=2) の分類は K1443 で解決)。max_u(4) の q=64:60・q=128:126 は有限実測 (bookkeeping) で全称主張ではない。ψ 軌道の σ 全列挙は q≤2048、ブルートフォースは q≤128。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費・nodes/wall は bookkeeping。
evidence: '宣言 56e37a8e (HEAD pin 7ff06deb・事前登録表 q=2..2048・宣言前 draft/probe 実行の開示つき) → kit 9fb312dd (7 files) → 完了log + 本 item。probe 2 走 byte 一致・独立 verifier 56/56 ALL_OK (2 走 byte 同一)・fresh_run 再実行 JSON byte 同一・宣言の事前登録表と実測の偏差ゼロ・K1441 出版値 (q=8: 3, q=32: 11, q=64: 0) と完全一致。'
---

# K1442: 正規形 external chart 平行四辺形の完全分類

## 主張

1. **分類 [PROVEN・全称]**: チャート平行四辺形は型A・型B のみ。
   - 型A: {P(b), P(b+1), INF, N}、b²+b=c+1。方向の等式 3 本がすべて
     この条件に同値。Tr(c+1)=0 (⟺ h 奇数) のときちょうど 1 個。
   - 型B: {P(y), P(ψy), P(ψ²y), N}。有限 3 点の対称式 σ, e2, e3 が
     (I) e2+σ=c、(II) e3=cσ+σ+c を満たすことが 3 つの方向等式と同値
     (Q=(x+1)g(x) の割り算で導出)。(I)(II) ⟺ ψ_c の 3-軌道。
   - 有限 4 点・有限 3 点 + INF は不可能 (対称式系の trace 矛盾)。
2. **計数 [PROVEN・全称]**: h 奇数: 1 + (q−2)/3 = (q+1)/3 個。
   h 偶数: 0 個 (型A: Tr(c+1)=1、型B: Frobenius 判定で ψ(y)∈GF(q) が
   y²+y=c を強制するが Tr(c)=1 で不能)。**K1441 予想D 解決。**
3. **機械確認 [FINITE]**: ブルートフォース 4-subset 全列挙 (q≤128)・
   ψ 軌道 census・σ 全列挙 (q≤2048) がすべて上記と一致。
   q=2048: 683=(q+1)/3 個。max_u(4): q=64→60, q=128→126。

## 証明の骨子 (PROOF.md 参照)

- K4 の 1-因子分解 {ab|ed, ae|bd, ad|be} により、平行四辺形条件は
  6 secant 方向の 3 対合同。INF/N の含有で 4 ケースに分類。
- 型B の (I)(II): g(x)=x³+σx²+e2x+e3 の根が s,t,u。x=1 での評価と
  係数比較で (I)(II) を導出。c=1 の直接計算 [s+t+u=1, (s+1)(t+1)(u+1)=1]
  から ψ 軌道と同値、平行移動共変性 t↦t+b (c↦c+b+b²) で一般 c に拡張。
- ψ_c の行列 M は Cayley–Hamilton で M²+M+I=0、det M=1、tr M=1。
  ⟹ ψ³=id、不動点は x²+x=c の根のみ (Tr(c)=1 で存在せず)。
- h 偶数の不能: Frobenius 判定式
  (by+c)(y+b²+1)+(b²y+c)(y+b+1)=(b²+b)(y²+y+c) は GF(2)[x,b] で
  機械展開済み (verify V5)。

## 残務 (次の高速レーン候補)

- 予想 B (2t−3 則) の一般証明 — 本定理で h 偶数側の t=4 セルは
  補強された (平行四辺形不在が全称で確定)。
- LS・monomial hyperoval への拡張: LS q=16 の 8 個・第 2 軌道 14 個の
  型分類 (型A/B 類似の構造があるか)。
- 内部チャート (hinf≠0) の平行四辺形分類 → **K1443 で解決** (tangent chart: 零和 u-集合・計数 q(q−1)(q−2)/24 全 h、conic-secant chart: μ₃-コセット ∪ {N}・計数 (q−1)/3 ⟺ h 偶数、いずれも全称証明)。
- max_u(4) の q=64:60 の位置づけ (2t−3 則では 5、平行四辺形則では
  q−2=62; 60 は両方と違い、h 偶数特有の構造か)。

## 開示

- 開発中の代数誤り 2 件 (x² 項と x³ 係数の混同、σ の算術誤り) は
  独立検証で検出・修正済み (PROOF.md §6)。
- 宣言前実行 (draft・probe) は宣言ファイルに開示済み。すべて決定的。

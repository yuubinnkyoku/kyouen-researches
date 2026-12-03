---
id: K1460
title: "M_{2^i} の完全直線センサス: φ_u(x)=x^{2^i}+ux は加法写像で繊維が一律 (2^g または 1)。よって直線と M_{2^i} の交点数は 0/1/2/2^g のみで、3..2^g−1 点の直線は存在せず、2^g 点直線は (q−1)/(2^g−1)·q/2^g 本 (各 u∈im(x^{2^i−1}) につき q/2^g 本・交点集合はアフィン F_{2^g} 部分空間)。定理T の第2証明と g=1 の 0/2 点性 (secant=C(q+2,2)) を同時に得る [PROVEN・全称 q=2^h, 1≤i≤h−1]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題F: φ_u(x)=x^{2^i}+ux は GF(2)-加法写像、ker = {0}∪{x≠0 : x^{2^i−1}=u}。u ∈ im(x^{2^i−1}) なら ker = c·F_{2^g} (1 次元 F_{2^g} 部分空間・g=gcd(i,h)) で全繊維サイズ 2^g・|im φ_u| = q/2^g。それ以外 (u=0 を含む) は全単射。"
- "[PROVEN・全称] 定理M: λμ≠0 直線の M_{2^i} との交点数は |{t : φ_u(t)=v}| (u=μ/λ, v=ν/λ) で、2^g (u∈im かつ v∈im φ_u)・0 (u∈im, v∉im φ_u)・1 (u∉im) のみ。3 点以上の直線はすべてちょうど 2^g 点。2^g 点直線の交点集合は F_q のアフィン F_{2^g} 部分空間 (c·F_{2^g} の平行移動)。"
- "[PROVEN・全称] 系: L_{2^g} = (q−1)/(2^g−1)·q/2^g 本で T = L_{2^g}·C(2^g,3) = q(q−1)(2^g−2)/6 (K1459 定理T の第2証明)。g=1 では全直線が 0 or 2 点で secant 総数 = C(q+2,2) (hyperoval 性の別証明)。λ=0/μ=0 直線は常に 2 点・Z=0 は {N,INF}。"
- "数値例 (EXHAUSTIVE): (16,4): 4点直線 20 本・1点 160・0点 60・T=80。(64,4): 336 本・T=1344。(64,8): 8点直線 72 本・T=4032。K1459 実測 T と全一致。"
relations:
- type: extends
  target: K1459
  note: 定理T の第2証明 (K1459 の順序つき全単射に依存しない加法写像による証明)。系L の v=0 族が L_{2^g} の部分と確定。K1459 残務 (c)「3 点ちょうど直線の閉公式」を閉鎖 (存在しない)。K1459 PROOF §11(b) の「5 本+60 本」予測の誤りを訂正 (正しく 20 本の 4 点直線のみ)。
- type: extended_by
  target: K1480
  note: '定理M の別証明かつ精密化: 座標明示パラメトライズ ℓ(a,c)={P(a+cu):u∈F_{2^g}}∪{(c^{2^i},c,0)}、N/INF 非含有、P(0) を含む多重点直線 L0=(q−1)/(2^g−1) 本、非零 t 規約の計数 T_nonzero=(q−1)(2^g−2)(q−3)/6 を全称証明。'
- type: depends_on
  target: K1453
  note: M_d の点集合定義を共有。2^g 点直線のアフィン F_{2^g} 構造は K1453 §5 開放問題 (per-line 計数) に接続可能。
artifacts:
- path: research/experiments/ag2q-m2i-line-census-20261130/PROOF.md
  role: proof
  note: 補題F・定理M・第2証明・erratum・開発バグ 3 件の開示
- path: research/experiments/ag2q-m2i-line-census-20261130/probe_k1460.py
  role: verification
  note: 主実装 5/5 PASS (N1 繊維一律性と核の加法閉・N2 センサス閉形式・N3 g=1 secant 計数・N4 総交点数・N5 3..2^g−1 点不存在)。2走 byte 同一 out sha256 27df301a…
- path: research/experiments/ag2q-m2i-line-census-20261130/verify_k1460.py
  role: verification
  note: 独立実装 4/4 ALL_OK (探索第 2 既約多項式・log/exp engine・全射影直線正規化列挙・直線総数検査込み)。2走 byte 同一 out sha256 07af803b…
- path: research/experiments/ag2q-m2i-line-census-20261130/out/probe_k1460.json
  role: output
- path: research/experiments/ag2q-m2i-line-census-20261130/out/verify_k1460.json
  role: output
- path: research/log/2026-11-30-k1460-m2i-line-census.md
  role: completion
  note: 経緯 (系L の v=0 以外の v から繊維一律性を発見)・erratum・残務
scope: PG(2,q) 標数 2・d = 2^i (1 ≤ i ≤ h−1) の monomial M_d の直線センサスに限る全称命題。Frobenius 冪の加法性が本質で d=6 (Segre 型)・LS hyperoval にはそのまま伸びない。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1460: M_{2^i} の完全直線センサス (φ_u の一律繊維)

## 主張

φ_u(x) = x^{2^i} + ux の繊維がすべて同サイズ (2^g または 1) であることから、
M_{2^i} と直線の交点数が 0/1/2/2^g の 4 種類しかないことが全称的に従う。
3..2^g−1 点の直線は存在しない (K1459 PROOF の予測 «5 本+60 本» の訂正)。

## 中心的な構造

- 加法写像の階数・繊維定理が (u,v) 平面上のセンサス全体を決める。
  u ∈ im(x^{2^i−1}) ごとに v ∈ im(φ_u) の q/2^g 本が 2^g 点直線で、
  交点集合はアフィン F_{2^g} 部分空間。
- T = L_{2^g}·C(2^g,3) は K1459 の閉公式と代数的に一致 (第2証明)。
- g=1 では「全直線が 0 or 2 点」が落ちてきて、hyperoval 性の定義的
  特徴と secant 計数 C(q+2,2) が両方従う。

## 検証

- probe 5/5 (繊維一律性・核の加法閉・センサス閉形式・secant 計数・
  3..2^g−1 点不存在・総交点数)。独立 verify 4/4 (第 2 既約多項式・
  log/exp engine・全射影直線列挙)。両 2 走 byte 同一、数値全部一致。

## 限界・残務

- Frobenius 冪の加法性を使うため d=6 への拡張は非自明 (別ルートが必要)。
- 2^g 点直線のアフィン部分空間構造と K1453 δ 統計・K1458 6-subset
  観察との接続は未着手。

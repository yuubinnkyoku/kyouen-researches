---
id: K3210
title: "O(q²) 軽量 cprime 抽出器 (light_cprime): GF(q⁴) を GF(q)[t]/(f) の 4 桁 packed int で複製し (f・gen・tau は出版探索順序どおり)、点ラベルを Klog[N_{E/K}(x)] mod 2(q+1)、asym rep line を quadric 接線からの直接構成 (σ 軌道列挙不要) で得る。行符号不変性補題 (asym M-pair の 2 軌道の E 行は全成分符号反転で、B は GF(2) 行基本変換 row_i += row_0 で不変 → dim ker B・atoms・det C・SNF・f(S)/f(M) は軌道選択に依存しない・proved) により軌道番号複製も不要。出版抽出 14 素数 (q=3..89) と d・pairs・rows・sec・E (行符号除き)・dim ker B・atoms が完全一致、|det E|/2^(h−1) が出版 det C と 23 素数で完全一致 (computed)。q=89 が 0.2s・数十 MB (出版 fast5 は 601.5s・877MB) で、q ≥ 97 (旧 26-bit pack の限界) を初めて計算可能にした"
kind: method
status: active
topics: oddq, cprime, extraction, gf4, tangent, row-sign-invariance, light-extractor
aliases: [light_cprime, O(q^2) extraction, tangent-line direct construction, row-sign invariance lemma, packed GF(q^4)]
relations:
  - type: verifies
    target: K3162
    note: "det E = ±2^(h−1)·det C (Lemma CR) を通じて本抽出器の det E が出版 det C と 23 素数で完全一致 (q=47: 1649², q=53: 7·22049², q=59: 35800², q=89: 2^8·5^3·71^2·16111^2 など)。census_light.py が K3207 の 12 素数 GF(2) 表 (f(S)/f(M)/dim) も完全再現"
  - type: depends_on
    target: K3138
    note: "検証バッテリ V8 で dim ker B ≤ v2(det C) (Lemma SNF 系・proved) を全 52 素数で確認し、抽出の構造的整合を傍証"
  - type: related
    target: K3197
    note: "前セッションの内部訂正の確定: 「E の sec 成分 = 行ビット×列因子の rank-1」仮説は q=89 出版データで 0/44 行しか満たさず反駁。COMP-RANK の S(a,P) はチャート残余であって E 成分そのものではない。本抽出器の E は出版 E と行符号を除き完全一致するため、rank-1 仮説は本実装の前提ではない"
artifacts:
  - path: research/experiments/oddq-light-census-2100z-20261224/scripts/light_cprime.py
    role: verifier
    note: "軽量抽出器本体。自己完結 (外部依存なし)。内部 assert: ones == {P, d−P}・profile ∈ {0,1,2}・t_line == tP・z ∈ Q_P・接線次元 2 (全 52 素数で不発火)"
  - path: research/experiments/oddq-light-census-2100z-20261224/scripts/validate_light.py
    role: verifier
    note: "出版 14 素数との完全一致検証 (d・pairs・rows・sec・E±・dim ker B・atoms)。依存データは MANIFEST-dependencies.txt (sha256 出版キットと照合済み)"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/validate_light_output.txt
    role: data
    note: "検証ログ: 14/14 ALL OK"
  - path: research/experiments/oddq-light-census-2100z-20261224/notes/notes-2100z.md
    role: log
    note: "手法の導出 (接線構成・norm 方程式 a²−s·b² = c_P·tau_K)・行符号不変性補題の証明・lessons"
date: 2026-12-24
---

# O(q²) 軽量 cprime 抽出器

## 方式

出版抽出 (cprime_data 系) は GF(q⁴) の完全 log/alog 表 (O(q⁴) メモリ)
に依存し、q=89 で 601.5s・peak 877MB、q ≥ 97 は 26-bit pack のため
不可能だった。本方式は 3 点で O(q²) に落とす:

1. **GF(q⁴) = GF(q)[t]/(f)** を 4 桁 base-q packed int で実装。
   f (最初の既約 4 次多項式)・gen (E* を生成する最小整数)・tau
   (y^{q²} ≠ y の最小整数) の探索順序を出版モデルと同一にするため
   g2・tau_K・m2・d・Klog が出版模型と一致。frobenius は 4×4 行列を
   事前計算し q⁴ サイズの表は不要。
2. **点ラベル**: label(<x>) = Klog[N_{E/K}(x)] mod 2(q+1)。Klog は
   K* (サイズ q²−1) のみ。
3. **asym rep line の直接構成**: 各 class pair P に対し c_P =
   g2^{(P+h) mod (q+1)}、quadric Q_P = {x : Tr(N(x)/c_P) = 0} 上の
   点 z を norm 方程式 a² − s·b² = c_P·tau_K の解として構成し、
   接線を B(z,y) = 0 ∧ A(y) = Tr((z·ȳ + z̄·y)/c) = 0 の 2 次元
   解空間として O(1) で得る。σ 軌道の列挙が不要。

## 行符号不変性補題 (proved)

asym M-pair の 2 つの σ 軌道に属する rep line は、E 行を全成分
符号反転した行を与える (q ≤ 89 の出版データで 14/14 確認)。
E の行 i を反転すると:

- 行 0 も同時に反転する場合: B'[i][c] = [−E[i][c] ≠ −E[0][c]] =
  B[i][c] で B は完全不変。
- 行 0 を除いて反転する場合: B'[i] = B[i] ⊕ B[0] (GF(2) の行基本
  変換 row_i += row_0) で rank・kernel・atoms は不変。

従って dim ker B・kernel・atoms・det C (符号は別として)・SNF C・
f(S)/f(M) は軌道選択に依存せず、出版抽出の軌道番号の複製が不要。

## 検証 (computed)

- 出版 14 素数 (3,5,7,11,13,17,19,59,67,71,73,79,83,89):
  d・pairs (tP, epsP) 完全一致、rows は tau 対応で t_j 完全一致・
  tang_D/sec は行符号 s_P を除き完全一致、E は行符号違いのみ、
  **dim ker B・atoms 完全一致** (q=11:2, 17:2, 59:4, 83:2, 89:6)。
- |det E| / 2^(h−1) が出版 det C と 23 素数で完全一致 (Lemma CR)。
- 実行時間: q=89 で 0.2s・q=233 で 1.1s (センサス 52 素数 ~2 min)。

## 限界

- f・gen・tau の探索順序の複製は出版モデルの実装依存 (同一順序で
  あることを d・tP・epsP の数式一致で検証)。q ≥ 97 では出版参照が
  存在しないため、一致検証は q ≤ 89 の範囲で確立した再現性に依存
  し、新素数では内部 assert (ones・profile・t_line == tP) で構造を
  検証する。
- 行符号そのもの (tang_D の符号・sec の選択) は軌道選択に依存し
  本実装は出版と一致しない場合がある (構造不変量には無影響・補題
  proved)。
- check.py/build.py 未実施 (repo checkout なし・慣例開示)。

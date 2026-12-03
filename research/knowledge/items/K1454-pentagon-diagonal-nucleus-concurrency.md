---
id: K1454
title: "五角形の対角線共点定理 (char 2): 任意 5-arc の 5 つの部分四角形の対角線は、その 5 点が決定する唯一の conic の nucleus で共点する。系H: 正則 hyperoval 5-subset の閉形式共有点 (par5/par4+INF→N、par4+N→(σ₃,σ₂,σ₁)、par3+INF+N→(σ₂′,σ₁′,1))・内接四角形の δ=接線・D6 退化=conic 6-subset [PROVEN・全称 q=2^h]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 定理P (五角形・核共点): PG(2,q) (q=2^h) の任意の 5-arc S に対し、5 つの部分四角形 Q_i=S∖p_i の対角線 δ(Q_i) はすべて一点で共点し、共有点は S を通る唯一の conic C(S) の nucleus n(C(S)) である。"
- "[PROVEN・全称] 補題N1: 任意の 5-arc はただ一つの (mod スカラー) 二次形式を決め、その零点集合は nucleus を持つ非退化 conic である (frame 計算: e₁,e₂,e₃,(1,1,1)+(α,β,γ) で解空間 1 次元・可約型は鳩の巣で排除)。"
- "[PROVEN・全称] 補題N2 (conic 推移性・構成的): 非退化 conic C′ の 3 点と nucleus n′ は frame をなし、{INF,P(0),P(1),N} へ搬送すると像 conic は nucleus=(0,1,0)・INF・P(0) 通りの条件で XZ+Y²=0 (C₀) に強制される。"
- "[PROVEN・全称] 補題N3 (内接四角形): conic C に内接する 4-arc Q の対角線 δ(Q) は n(C) を通る。正規形では K1452 定理A の δ=(σ₁,0,σ₃) (par4)・(1,0,σ₂′) (par3+INF) の y 係数 0 ⟹ N を通る。さらに δ(Q) は C の接線 (par4 は P(σ₃/σ₁) の、par3+INF は P(σ₂′) の接線) — K1451/K1452 定理C の像=tangent family (nucleus を通る pencil) の構造的説明。"
- "[PROVEN・全称] 補題D′: char 2 で任意の 4-arc の 3 つの対角点は常に相異なる共線点 (任意 4-arc は GL(3,q) で {e₁,e₂,e₃,(1,1,1)} に搬送でき、対角点は (1,1,0),(1,0,1),(0,1,1))。K1445 定理D に相異なる性を補完。"
- "[PROVEN・全称] 系H (正則 hyperoval 5-subset の閉形式): par5・par4+INF は C(S)=C₀ で共有点 N=(0,1,0)。par4+N {P(a),P(b),P(d),P(e),N}: C(S)=X²+σ₁XY+σ₂XZ+σ₃YZ+σ₄Z² (σᵢ={a,b,d,e} の初等対称関数)、共有点 (σ₃,σ₂,σ₁) (σ₁=σ₂=σ₃=0 は 4 点共線で 5-arc 外)。par3+INF+N {P(a),P(b),P(d),INF,N}: C(S)=XY+σ₁′XZ+σ₂′YZ+σ₃′Z²、共有点 (σ₂′,σ₁′,1)。"
- "[PROVEN・全称] 系D6: conic 上の 6-subset の 6 つの部分 pentagon の対角線共有点はすべて一致 (nucleus)。逆方向 (D6 退化 ⟹ conic 上) は K1455 で全称証明され同値確定。H 内の conic は C₀ のみなので退化 6-subset は C₀ の 6-subset と一致し、退化数は C(q+1,6) が q に依らず成立 (q=8: 84・q=16: 12,376 全列挙でも一致)。conic 外の 6-subset の 6 点は相異なる (K1455 系2)。H 内非退化 6-subset の 6 点は 6-arc (K1456 定理W・全称)。一般 6-arc の非共線は q≤16 全列挙の観察 — δ の塔は六角形で停止。"
relations:
- type: extends
  target: K1452
  note: 'K1452 の δ(S) 理論 (4-subset) を ≥5 点に一般化: 5-arc の部分四角形の δ は conic nucleus で共点 (K1452 scope 残務 (b) の閲鎖)。系H は par4/par3+INF/par3+N/par2 の閉形式の五角形版。'
- type: depends_on
  target: K1452
  note: 補題N3 の正規形計算は K1452 定理A (par4 δ=(σ₁,0,σ₃)・par3+INF δ=(1,0,σ₂′)) に依拠。定理C の par4/par3+INF 像=tangent family が「nucleus を通る接線 pencil」として構造的に説明される。
- type: extends
  target: K1445
  note: 定理D (char 2 の対角点共線性) に「対角点は常に相異なる」(補題D′) を補完し、δ の対象を conic に内接する四角形に拡張した解釈 (δ=接線) を与える。
- type: related
  target: K1451
  note: par2 カテゴリ {P(s),P(t),INF,N} は par3+INF+N 五角形の部分四角形であり、その δ は五角形の共有点 (σ₂′,σ₁′,1) を通る (PROOF.md 系H・機械検証済)。
- type: related
  target: K1450
  note: par4+N・par3+INF+N 五角形の C(S) と hyperoval H の位置関係 (C(S)∩H がちょうどその 5 点) は系D6 の conic 分類で使用。
- type: related
  target: K1455
  note: 系D6 の逆方向 (D6 退化 ⟹ conic 上) を K1455 が全称証明して同値を完成 (補題N4 pencil nucleus 単射性・対角点の相異なる性を kernel で使用)。
- type: related
  target: K1456
  note: 系H の閉形式をもとに K1456 が定理I (N∈S なら C(S)∩H=S・S⊆C₀ なら C(S)=C₀。レジューム (a) 系H 交点計数を閉鎖) と定理W (H 内非退化 6-subset の pentagon 6-arc) を全称証明。D6 逆方向の H 内別証明 (補題Pair 経由) も K1456 実験に記録。
- type: related
  target: K1464
  note: '系H の monomial 一般化 (K1464 定理PM: M_d 4 カテゴリ 5-subset の pentagon 閉形式・D=2 で系H に正確帰着)。d=2^{h−1} では {P(t)}∪{N} が conic X²+YZ (nucleus INF) 上 (K1464 定理CT) で、H の {P(t)}∪{INF}⊂XZ+Y² (nucleus N) とミラー対応。'
artifacts:
- path: research/experiments/ag2q-pentagon-nucleus-concurrency-20261130/PROOF.md
  role: proof
  note: 定理P・補題N1/N2/N3/D′・系H・系D6 の完全証明と開発バグ7件の開示
- path: research/experiments/ag2q-pentagon-nucleus-concurrency-20261130/probe_pentagon.py
  role: verification
  note: 主実装。18 checks PASS (hyperoval 5-subset 全列挙 q=8/16/32、q=32 par4+N 全35,960件閉形式、一般5-arc 各3,000 (q=16,32,64)、q=4 完全全列挙1,008件、D6 計数)。2走 byte 同一 out sha256 6bef7e97…
- path: research/experiments/ag2q-pentagon-nucleus-concurrency-20261130/verify_pentagon.py
  role: verification
  note: 独立実装 (別既約多項式・log表・原始元探索・pencil conic・別対角点ペア)。10 checks ALL_OK、par4+N 閉形式は q=64 全635,376件。2走 byte 同一 out sha256 7ee2abb6…
- path: research/experiments/ag2q-pentagon-nucleus-concurrency-20261130/out/probe_pentagon.json
  role: output
  note: probe 実行ログ
- path: research/experiments/ag2q-pentagon-nucleus-concurrency-20261130/out/verify_pentagon.json
  role: output
  note: verify 実行ログ
- path: research/log/2026-11-30-k1453-pentagon-nucleus-concurrency.md
  role: completion
  note: 経緯 (六角形塔の停止から C(q+1,6) 一致による発見)・検証・訂正 (K1454 改番)・残務
scope: PG(2,q) 標数2・任意 q=2^h の全称命題 (q=2 は 5-arc 不存在で空虚的、q=4 は完全全列挙+全称証明)。標数奇数では対角点が非共線 (Fano) で δ が定まらないため対象外。D6 の逆方向 (退化⟹conic上) は K1455 で全称証明済み。非退化 6 点の非共線は EXHAUSTIVE q≤16 の観察であり全称主張しない (H 内非退化六角形に限れば K1456 で全称証明済み)。LS/monomial hyperoval の pentagon は K1464 定理PM で閉鎖 (d=2^{h−1} の {P(t)}∪{N} が conic X²+YZ 上に載る K1464 定理CT の場合を除き、5-subset は一般に conic 上でない)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1454: 五角形の対角線共点定理

## 主張

PG(2,q)、q=2^h、標数2。任意の 5-arc S (5 点・3 点共線なし) の
5 つの部分四角形 Q_i = S∖p_i の対角線 δ(Q_i)
(char 2 で 3 対角点は常に相異なる共線点・補題D′) はすべて共点し、
共有点は S が決定する唯一の非退化 conic C(S) の nucleus n(C(S)) である。

証明鎖: 補題D′ (4-arc の正規形化と対角点の相異なる性) → 補題N1
(5-arc ⟹ 一意非退化 conic・frame 計算と標数2二次形式分類) →
補題N2 (conic の PGL 推移性・「conic 3 点+nucleus」frame による構成的証明) →
補題N3 (内接四角形の δ ∋ nucleus・K1452 定理A への帰着) → 定理P。
詳細は PROOF.md。

## 副産物

- 系H: 正則 hyperoval 5-subset の composition 別閉形式共有点
  (par5/par4+INF→N、par4+N→(σ₃,σ₂,σ₁)、par3+INF+N→(σ₂′,σ₁′,1))
  および C(S) の閉形式。
- 内接四角形の δ は conic の接線: K1451/K1452 定理C
  (par4/par3+INF の像 = tangent family) の構造的説明
  (tangent family = nucleus pencil = 接線全体)。
- 系D6: conic 上の 6-subset は D6 退化 (6 点一致)、退化数 = C(q+1,6)。
  δ の反復塔 (4点→直線、5点→点) は六角形で停止。
  (逆方向を含む同値は K1455 で全称証明。)
- 補題D′: K1445 定理D への「対角点は常に相異なる」補完。

## 検証

- probe 18/18・独立 verifier 10/10 (別既約多項式・log表 GF・
  pencil-of-degenerate-conics による conic 構成・別対角点ペア順)。
  両 2 走 byte 同一。q=4 は PG(2,4) の全 5-arc (1,008 個 = conic 数) を
  完全全列挙で確認、一般 5-arc は q=16/32/64 で各 3,000 標本、
  par4+N 閉形式は q=64 まで全件 (635,376) 確認 (verifier)。
- 開発バグ 7 件 (GF(64) 可約多項式、q=4 期待値誤り、α=2 非原始 等) は
  PROOF.md §10 に開示。

## 限界・残務

- D6 の逆方向は K1455 で全称証明 (同値確定)。非退化非共線は q≤16 EXHAUSTIVE の観察
  (H 内非退化六角形は K1456 で全称証明済み)。
- LS/monomial hyperoval の 5-subset (conic に乗らない五角形を含む) への拡張は K1464 定理PM で閉鎖。
- 標数奇数は対象外 (対角点非共線)。

## 命名の訂正 (2026-11-30)

当初 K1453 として出版したが、hourly 並走実行が同日に単項式超楕円 M_d の δ(S)
(K1453-monomial-delta-hyperovals) を K1453 として先行出版していたため、
本項を **K1454** に改番した (旧 K1453-pentagon item は削除・
K1451/K1452 の relation target も K1454 に訂正・log は同一ファイル名に
訂正節を追記)。実験 dir・PROOF.md・out/ は内容不変。

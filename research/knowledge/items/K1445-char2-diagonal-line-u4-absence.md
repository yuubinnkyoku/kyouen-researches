---
id: K1445
title: "標数2 対角線定理: 4-arc の決定方向数 u(S)=4 の全称不在 [PROVEN・定理D]、u=3 ⟺ 対角線=チャート直線 [PROVEN・系2]、external h 偶数 max_u(4)=q−4 の全称確定 [PROVEN・定理E]、奇標数では u=4 が実在 [PROVEN+EXHAUSTIVE]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題M1: 4-arc S の matching 方程式 Ei は対角点 Di=(対辺交点) が ℓ∞ 上にあることと同値 (#held(S)=#{Di∈ℓ∞})。K1444 の λ-ラベル一致判定と対角点判定は external 全 c q=8,16 で完全一致 (不一致 0)。"
- "[PROVEN・全称] 定理D (対角線定理): PG(2,q) q even で任意の 4-arc の 3 対角点は相異なるかつ共線。標準枠 e1,e2,e3,(1,1,1) の直接計算で対角点 (1,1,0),(1,0,1),(0,1,1) が X+Y+Z=0 上 (char 2 で X−Y−Z=X+Y+Z)。よって任意の 4-arc S (hyperoval 部分集合に限らない) と回避直線 ℓ で #held∈{0,1,3}・u(S)∈{3,5,6}・**u(S)=4 は構造的に不在** (チャート型非依存・全素数冪)。機械: char2 q=4..256 ランダム 4-arc 共線・非零 100%、external 全 c q=8,16+先頭 c q=32 で held2=u4=0。"
- "[PROVEN・全称] 系1: K1444 観察D (external chart u=4 不在) を全称証明で閉鎖。K1444 定理B の secant u=4 不在にも統一的根拠 (対角線) を与える。tangent chart の {3,6} (K1444 定理A) はさらに強い refine で本項の {3,5,6} 上位集合制約と整合。"
- "[PROVEN・全称] 系2: u(S)=3 ⟺ #held=3 ⟺ δ(S)=ℓ∞。chart-parallelogram (K1442/K1443) = 対角線がチャート直線と一致する 4-arc。#held=3 全事例で δ(S)=ℓ∞ (不一致 0)。K1442 計数と整合: q=8 全 c held3=3、q=16 全 c 0、q=32 先頭 c 11=(q+1)/3。"
- "[PROVEN・全称] 定理E: external chart (X+Y+cZ=0, Tr(c)=1) h 偶数で S={P(0),P(c),INF,N} は #held=1 → u=5 (E2: c=0²+c 成立、E1: c≠1 (Tr(1)=0≠Tr(c))、E3: c²+c≠0 (c∉{0,1})。λ-式は K1444 補題L)。u=3 不在 (K1442)・u=4 不在 (定理D) と合わせ **external h 偶数 max_u(4)=q−4 全称確定**。K1441 bookkeeping 全セル (tangent q−2 / secant h偶 q−2, h奇 q−4 / external h奇 q−2, h偶 q−4) がすべて PROVEN に。機械: q=4..1024 held=1、q=4 exhaustive 全 15 subset held=1。"
- "[PROVEN+EXHAUSTIVE] 対照定理: 奇素数 p では対角点は非共線 (Fano 公理・枠計算で (0,1,1)∉X−Y−Z) で u=4 設定が実在: PG(2,5) 全 15,500 quadrangle×直線で 46,500 組、PG(2,7) 234,612×直線で 703,836 組 (held=2)。u=4 不在は標数2の現象そのもの。witness (p=5): S={e1,e2,e3,(1,1,1)}, ℓ=X+Y+4Z=0。"
- "[PROVEN・全称] 補足: external chart ffff の matching 方程式 (λ-式) は char 2 で E1+E2=(a+e)(b+d) (展開恒等式・E1∧E2→2点一致で矛盾)。GF(8) 全 32,768 組で零逸脱。"
relations:
- type: closes
  target: K1444
  note: 観察D (external u=4 不在・EXHAUSTIVE+CONJECTURE) を全称証明で閉鎖。定理C external h 偶数セル (q−4) を定理E で全称確定。
- type: refines
  target: K1442
  note: external 平行四辺形分類に「δ(S)=ℓ∞」幾何学的特徴づけを付与 (系2)。count3=(q+1)/3 を対角線経由で再照合。
- type: related
  target: K1443
  note: チャート方向公式・λ-ラベルの背後の標数2機構を分離 (対角線定理はチャート非依存)。tangent {3,6}/secant {0,1,3} スペクトラを対角点で再導出。
- type: related
  target: K1441
  note: max_u(4) bookkeeping の全セル PROVEN 化が完了 (external h 偶数 q−4 が最後のセル)。
artifacts:
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/PROOF.md
  role: proof
  note: 補題M1・定理D (枠計算+射影帰納)・系1/系2・定理E (witness 構成)・対照定理・ffff 和恒等式の導出と開示・機械検証範囲。
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/probe_k1445.js
  role: probe
  note: 決定的 (LCG seed 固定・GF 原始性 assert)。P1 対角点共線 q=4..256・P2 held∈{0,1,3}/u=6−held・P3 external 全 c q=8,16+q=32 (case spectra・u3⟺δ・λ≡対角点・count3)・P5 奇 p 対照・P6 和恒等式・P7 tangent/secant 再導出・P8 定理E witness q=4..1024。18 checks ALL true。
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/verify_k1445.py
  role: verifier
  note: 完全独立実装 (carry-less 乗算 GF・Fermat 逆元・射影 cross product)。V1..V8 13 checks ALL_OK・probe 出力 cell-by-cell 突合・奇 p 全列挙。2 走 byte 同一。
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/out/probe_k1445.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 68c35e01…)。
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/out/verify_k1445.json
  role: data
  note: 検証器出力・2 走 byte 一致 (sha256 db26a88c…)。
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/MANIFEST.md
  role: manifest
  note: 全 7 ファイルの sha256 表。
- path: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN OK (probe+verifier 再生成 hash 一致・約160秒・全決定性)。
scope: 定理D/E・系1/系2・対照定理は PG(2,q) 標数2 の全称定理 (全 4-arc・チャート非依存)。K1444 残務の u-ヒストグラム {5,6} 内訳閉形式は未着手 (probe P3 hist にデータ記録)。5 点以上への拡張 (対角線の高次類似) は未着手。LS・monomial hyperoval への拡張は K1444 から引き継ぎ残務。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
evidence: 宣言 (本 log と同一 session・HEAD pin eef5299c・事前登録表つき・事前実行開示済み) → kit (8 file・fetch-back byte-exact) → 完了log + 本 item。probe 2 走 byte 一致 (68c35e01…)・独立 verifier 13 checks ALL_OK 2 走 byte 同一 (db26a88c…)・fresh_run FRESH-RUN OK・宣言の事前登録表 10 項目と実測の偏差ゼロ。開発バグ 4 件 (GF(256) 0x11B 非原始・V8 minDet 実装誤り・V7 JSON キー型不一致・P2 check 厳格すぎ) は PROOF.md §9 に開示。
---

# K1445: 標数2 対角線定理と u(S)=4 の全称不在

## 主張

1. **補題M1 [PROVEN・全称]**: matching 方程式 Ei ⟺ 対角点 Di ∈ ℓ∞。
2. **定理D [PROVEN・全称]**: 標数2 で 4-arc の対角点は常に相異なる・共線
   (対角線)。よって **u(S)=4 は任意の 4-arc・任意の直線で不在**、
   u(S) ∈ {3,5,6}。
3. **系1**: K1444 観察D を全称閉鎖。
4. **系2**: u=3 ⟺ δ(S)=ℓ∞ (平行四辺形の幾何学的特徴づけ)。
5. **定理E**: external h 偶数で {P(0),P(c),INF,N} が u=5 を実現 →
   **max_u(4)=q−4 全称確定**・K1441 bookkeeping 全セル PROVEN 完成。
6. **対照定理**: 奇 p では u=4 が実在 (標数2現象であることの確認)。

## 背景

K1444 は external chart の u=4 不在を q≤64 の有限列挙にとどめ、
「λ-ラベル簡約が次回の証明の道具」と記した。本項はその直言目に
対し、ラベル代数の各ケース計算ではなく、matching 方程式が
「対角点が ℓ∞ 上に載る」ことに他ならないこと (補題M1) と、
標数2 では完全四角形の対角点が常に共線 (対角線) という古典事実
(枠計算で自明) を組み合わせ、**hyperoval にもチャートにも依存しない**
全称定理として解決した。奇標数では対角点が非共線 (Fano 公理) で
u=4 が普通に実在することも示し、現象の所在を確定した。

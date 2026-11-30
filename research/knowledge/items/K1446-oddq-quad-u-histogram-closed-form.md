---
id: K1446
title: "奇標数 4-arc の u-ヒストグラム閉形式: 各 arc とも u=4 がちょうど3本 (対角辺) [PROVEN・定理F]、u=5 が 3(q−3) 本・u=6 が (q−3)² 本、N_quad(q) 2独立閉形式 [PROVEN・定理G]、T4(q)=3·N_quad(q) と K1445 有限値の閉形式化 [PROVEN・系H]、偶奇二分法 T4=0 vs 3N [PROVEN]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称・標数非依存] 補題O1: 任意の 4-arc S の対角辺 DiDj は S の頂点を一切含まない (frame 推移性により標準枠 e1,e2,e3,(1,1,1) に帰着、枠計算で非incident)。機械: q=3,5,7 全 (S,l) 列挙・q=9,11 全 arc 列挙で bad 0。"
- "[PROVEN・全称] 補題O2: 奇標数では対角点は相異なるかつ非共線 (標準枠 det[D1;D2;D3]=−2。標数2では =0 で共線 = K1445 定理D)。"
- "[PROVEN・全称・奇標数] 定理F: 各 4-arc の S-回避直線 (q²−3q+3 本) の u-ヒストグラムは u=4 (held=2): ちょうど 3 本 (対角三角形の 3 辺)、u=5 (held=1): ちょうど 3(q−3) 本、u=6 (held=0): ちょうど (q−3)² 本。数え上げ: Di を通る直線 q+1 本のうち S と交わるのは2本 (対辺)・もう1つの対角点を含むのは2本 (対角辺)、対辺は対角点を1つしか含まない。機械: q=3,5,7 完全列挙 (per-arc 定数性・u=6−#held 直接計算 100%)、q=9..25 決定的サンプリング。"
- "[PROVEN・全称] 定理G: N_quad(q) = (q²+q+1)(q²+q)q²(q−1)²/24 (順序付き: P3 は q² = v−(q+1) 通り、P4 は (q−1)² = v−3q 通り) = q²(q³−1)C(q+1,4)/(q−2) (円錐経路: 非退化円錐 q²(q³−1) 個・4-arc を含む非退化円錐はちょうど q−2 個 = pencil q+1 − 退化 3 (対辺の直線対))。2 経路の多項式恒等式は整数係数展開で厳密一致。機械: N = 234 / 15,500 / 234,612 / 1,769,040 (q=9, GF(9) 経由) / 8,851,150 (q=11) 全列挙一致。"
- "[PROVEN・全称・奇標数] 系H: T4(q) = 3·N_quad(q)、T5(q) = 3(q−3)·N_quad(q)、T6(q) = (q−3)²·N_quad(q)。T4(5)=46,500・T4(7)=703,836 は K1445 対照定理の全列挙値と厳密一致。新規値: T4(3)=702 (T5=T6=0・全 S-回避直線が対角辺)、T4(9)=5,307,120、T4(11)=26,553,450、T4(13)=101,316,852。T4+T5+T6 = (q²−3q+3)N (S-回避対の総数) と整合。"
- "[PROVEN・全称] 二分法: T4(q) = 0 (標数2・K1445 定理D: #held∈{0,1,3}) vs 3·N_quad(q) (奇標数)。u=4 の実現個数は標数の二分法そのもの。奇標数では各 4-arc がちょうど 3 本の u=4 直線 (対角辺) を持つ。機械: char2 q=4,8,16,32 サンプリングで held=2 直線 0・対角点共線 100%・u=6−held 100%。"
relations:
- type: extends
  target: K1445
  note: 対照定理の有限値 (PG(2,5)=46,500・PG(2,7)=703,836) を閉形式 3·N_quad(q) に一般化し、u=4 計数を標数について完全に閉じた (二分法)。補題U (u=6−#held) は K1445 補題M1 の標数非依存版。
- type: related
  target: K1444
  note: 偶数標数側のチャート別 u-スペクトル {3,5,6} と対になる、奇標数側の全称 u-ヒストグラム {4,5,6}。K1444 残務の標数2 {5,6} 内訳閉形式には本項の数え上げ手法 (S-回避直線の per-arc 数え上げ) が直接使える。
- type: related
  target: K1443
  note: u=3 (平行四辺形) 側の理論と対になる u=4 側の奇標数理論。対角辺 = held=2 直線の特徴づけ。
- type: related
  target: K1442
  note: 対角辺がチャート平行四辺形 (δ(S)=ℓ∞) と幾何的に対応する構造 (K1445 系2) の奇標数対応物。
artifacts:
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/PROOF.md
  role: proof
  note: 補題U/O1/O2・定理F (per-arc ヒストグラム数え上げ)・定理G (2独立経路)・系H (T4/T5/T6 表)・二分法の導出と開発バグ 6 件の開示。
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/probe_k1446.js
  role: probe
  note: 決定的 (LCG seed 0x12345678・フェーズ分割 p1..p6+merge)。C1-C4 q=3,5,7 全 (S,l) 列挙・C5 K1445 一致・C6 q=9,11 全 arc・C7 q=9..25 サンプリング・C8 円錐経路・C9 char2 対照・C10 多項式恒等式+整数性。30 checks ALL true。
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/verify_k1446.py
  role: verifier
  note: 完全独立実装 (表なし brute force・q=3,5 全 (S,l) brute force で u 直接計算・GF(p²) 別構成・Fraction 厳密多項式展開・probe 出力 cell-by-cell 突合)。11 checks ALL_OK。
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/out/probe_k1446.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 44d9766a…)。
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/out/verify_k1446.json
  role: data
  note: 検証器出力・2 走 byte 一致 (sha256 5ea95453…)。
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/MANIFEST.md
  role: manifest
  note: 全 7 ファイルの sha256 表。
- path: research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN 再生成スクリプト (約 10〜20 秒/走・全決定性)。
scope: 定理F/G/H・補題O1/O2/U は奇標数 PG(2,q) の全称定理 (全素数冪・全 4-arc・全 S-回避直線)。標数2 側の u-ヒストグラム {3,5,6} の {5,6} 内訳閉形式は未着手 (K1444/K1445 残務)。≥5 点部分集合への拡張・LS/monomial hyperoval チャートへの拡張は未着手。標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
evidence: 宣言 c5f6080c (HEAD pin ee608cad・事前登録表 10 項目・事前実行開示済み) → kit 4bf06c15 (8 file・fetch-back 8/8 byte-exact) → 完了log + 本 item。probe 30 checks 2 走 byte 一致 (44d9766a…)・独立 verifier 11 checks ALL_OK 2 走 byte 同一 (5ea95453…)・宣言の事前登録表 10 項目と実測の偏差ゼロ。開発バグ 6 件は PROOF.md に開示。
---

# K1446: 奇標数 4-arc の u-ヒストグラム閉形式

## 主張

1. **補題O1/O2/U [PROVEN・全称]**: 対角辺は頂点を含む (標数非依存)・
   奇標数で対角点は非共線・u = 6 − #held。
2. **定理F [PROVEN・全称]**: 奇標数の各 4-arc は S-回避直線のうち
   u=4 をちょうど 3 本 (対角辺)、u=5 を 3(q−3) 本、u=6 を (q−3)² 本持つ。
3. **定理G [PROVEN・全称]**: N_quad(q) = (q²+q+1)(q²+q)q²(q−1)²/24
   = q²(q³−1)C(q+1,4)/(q−2) (2独立導出)。
4. **系H [PROVEN]**: T4(q)=3·N_quad(q) など。K1445 の 46,500 / 703,836 と厳密一致。
5. **二分法 [PROVEN]**: T4 は偶数 q で 0、奇数 q で 3·N_quad(q)。

## 背景

K1445 は標数2で u=4 が全称不在 (対角線定理) であることを示し、
奇素数 p では PG(2,5)/PG(2,7) の全列挙で 46,500 / 703,836 組という有限値を与えた。
本項は奇標数側を閉形式で完全に決定した: 各四角形はちょうど 3 本の u=4 直線
(対角三角形の辺) を持ち、その総数が N_quad(q) の閉形式で書ける。
u=4 の有無・個数は標数の二分法として閉じた。

---
id: K1447
title: "標数2 4-arc の u-ヒストグラム閉形式: 各 arc とも u=3 がちょうど1本 (対角線) [PROVEN・定理F2]、u=5 が 3(q−2) 本・u=6 が (q−2)(q−4) 本、T3(q)=N_quad(q) (u=3 対 = 四角形と対角線の対) [PROVEN・系H2]、両標数二分法完成: T3 は奇標数でのみ 0・T4 は偶標数でのみ 0 [PROVEN]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称・標数2] 定理F2: 各 4-arc S の S-回避直線 (q²−3q+3 本・標数非依存) の u-ヒストグラムは u=3 (held=3): ちょうど 1 本 (対角線 δ(S))、u=4 (held=2): 0 本 (K1445 定理D: 対角点共線により Di を通る直線が3対角点を含む ⟺ δ)、u=5 (held=1): ちょうど 3(q−2) 本 (各 Di を通り 2本の対辺と δ を除く)、u=6 (held=0): ちょうど (q−2)(q−4) 本 (残差)。恒等式 1+3(q−2)+(q−2)(q−4)=q²−3q+3。機械: q=4,8 全 arc + 全 (S,ℓ) 完全列挙 (per-arc 定数性・u=6−held 直接計算 100%)、q=16 (20,000)/q=32 (10,000) 決定的サンプリングで不良 0。"
- "[PROVEN・全称・標数2] 系H2: N_quad(q)=(q²+q+1)(q²+q)q²(q−1)²/24 (標数非依存・q=4: 2,520/q=8: 686,784 全列挙一致) として T3(q)=N_quad(q) (u=3 対 = 四角形とその対角線の対・K1445 系2 のペアレベル版)、T4(q)=0、T5(q)=3(q−2)N、T6(q)=(q−2)(q−4)N。"
- "[PROVEN・全称] 両標数二分法 (K1446 との統合): 偶標数 T3=N・T4=0・T5=3(q−2)N・T6=(q−2)(q−4)N / 奇標数 T3=0・T4=3N・T5=3(q−3)N・T6=(q−3)²N。T3 は奇標数でのみ 0、T4 は偶標数でのみ 0。(4-arc, 直線) の u-計数は全素数冪 q で完結。総和恒等式 T3+T4+T5+T6=(q²−3q+3)N を全素数冪 q≤64 の両標数で BigInt 厳密確認。奇数行は K1446 実測値 (T4=702/46,500/703,836/…) を再現 (クロスキット整合)。"
relations:
- type: extends
  target: K1445
  note: 定理D (標数2で対角点共線) を u-ヒストグラムの完全決定に昇格。系2 (δ と S は incident でない ⟺ u=3) のペアレベル版 T3=N_quad を閉形式化。
- type: related
  target: K1446
  note: 奇標数側の u-ヒストグラム閉形式。両項の統合で (4-arc, 直線) u-計数の二分法表が完成 (T3/T4 のゼロが標数で入れ替わる)。
- type: related
  target: K1443
  note: u=3 平行四辺形理論のペアレベル版。標数2では u=3 対が各四角形の対角線にちょうど対応。
- type: related
  target: K1444
  note: 偶数標数チャート別 u-スペクトル {3,5,6} の {5,6} 内訳が本項で閉形式 3(q−2)/(q−2)(q−4) に確定 (チャート非依存)。K1444 残務の集計形式 (チャート内 4-部分集合) は別問題として残存。
- type: related
  target: K1442
  note: 対角線 δ(S) とチャート (δ=ℓ∞) の対応構造の標数2側の全称化。
artifacts:
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/PROOF.md
  role: proof
  note: '定理F2 (per-arc ヒストグラム数え上げ: Di を通る直線の内訳 q+1 = 対辺2 + δ + 残り q−2)・系H2・二分法表の導出と開発バグの開示。'
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/probe_k1447.js
  role: probe
  note: 決定的 (LCG seed 0x12345678・フェーズ p1..p4+merge)。13 checks ALL PASS。E1-E4 q=4,8 全列挙、E5 q=16,32 サンプリング、E6a 恒等式・E6b 二分法表総和 q≤64・E6c K1446 クロスキット整合。
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/verify_k1447.py
  role: verifier
  note: 完全独立実装 (多項式算術・GF(2²) 独立構成、q=4 全 (S,ℓ) brute force で T3/T5/T6 を直接再計算)。6 checks ALL_OK。
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/out/probe_k1447.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 0f1060f3…)。
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/out/verify_k1447.json
  role: data
  note: 検証器出力・2 走 byte 一致 (sha256 1475f883…)。
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/MANIFEST.md
  role: manifest
  note: 全 7 ファイルの sha256 表。
- path: research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN 再生成スクリプト (約 2〜5 秒/走・全決定性)。
scope: 定理F2・系H2・二分法表は標数2 (q=2^h) PG(2,q) の全称定理 (全 4-arc・全 S-回避直線)。K1444 のチャート集計形式 {5,6} 内訳 (チャート内 4-部分集合) は未着手の別問題。≥5 点部分集合 (5-arc, hyperoval) への拡張は未着手。標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
evidence: 宣言 5f4b660e (HEAD pin b9905492・事前登録表・事前実行開示済み) → kit 82101b04 (8 file・fetch-back 8/8 byte-exact) → 完了log + 本 item。probe 13 checks 2 走 byte 一致 (0f1060f3…)・独立 verifier 6 checks ALL_OK 2 走 byte 同一 (1475f883…)。宣言初稿の転記ミス (q=16 N 366,393,600→178,214,400、q=32 u=6 720→840) を kit push 前に BigInt 再計算で発見・修正、kit 本体出力への影響なし。開発バグ 2 件 (未使用 lhs 行の残留ほか) は PROOF.md に開示。
---

# K1447: 標数2 4-arc の u-ヒストグラム閉形式・両標数二分法完成

## 主張

1. **定理F2 [PROVEN・全称・標数2]**: 各 4-arc の S-回避直線の u-ヒストグラムは
   {u=3: 1 (対角線), u=4: 0, u=5: 3(q−2), u=6: (q−2)(q−4)}。
2. **系H2 [PROVEN・全称]**: T3(q)=N_quad(q) (u=3 対 = 四角形と対角線の対)、
   T4(q)=0、T5(q)=3(q−2)N、T6(q)=(q−2)(q−4)N。
3. **二分法完成 [PROVEN・全称]**: T3 は奇標数でのみ 0、T4 は偶標数でのみ 0。
   K1446 (奇) との統合で (4-arc, 直線) の u-計数が全素数冪 q で完結。

## 背景

K1445 は標数2で対角点が共線 (対角線 δ) となることを示し、K1446 は奇標数側の
u-ヒストグラム {4,5,6} を閉形式で決定した。本項は標数2側の {3,5,6} を決定し、
両者を統合して u-計数の完全な二分法表を確立した。鍵は K1446 と同じ数え上げ:
Di を通る q+1 本の直線 = 対辺 2 本 + δ 1 本 (共線ゆえ) + 残り q−2 本。

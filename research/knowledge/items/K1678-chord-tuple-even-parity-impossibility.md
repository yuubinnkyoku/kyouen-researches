---
id: K1678
title: "弦タプルの偶パリティ不可能性定理 — 2階差 −2 の平方数列は長さ 3 でちょうど尽きる。全偶コードタプルは w=3 のみに存在し、w≥4 のすべての 2w点円は奇弦を持つ（全 w・全 m・全 C・証明付き）。5平方問題の偶パリティケースは全 C で閉鎖、奇ケースは局所可解（2進で解集合がちょうど s_0≡1, δ≡4 mod 8、奇素数 p≤200 は全て可解）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/chord-tuple-even-parity-theorem-20261204/
topics: [rectangles, geometry, variants, maximal-safe]
aliases: [chord tuple parity theorem, 偶パリティ弦タプル不可能性, 5平方問題 偶ケース, second difference -2 squares]
relations:
- type: extends
  target: K1664
  note: "コードタプルパラメル化定理にパリティ構造を追加。全偶タプル (c_y=2d_y) は 2階差 −2 の平方列と一対一で、こちらは長さ 4 以上で存在しない。よって w≥4 の弦タプルはすべて全奇"
- type: extends
  target: K1665
  note: "w=5,6,7 の空性（C≤10⁸・prefix route）の偶パリティ側を全 C に昇格。K1665 の未解決問題「5平方が放物線に乗るか」は奇パリティ場合のみに帰着。残る奇ケースは局所障害なし（2進可解・奇素数可解）で大域的議論が必要"
- type: related
  target: K0317
  note: "w=4 の 15 タイプ（C≤10⁸）がすべて奇という観測が必然になった。4×m q=8 の 8点円カタログは将来どの m まで延ばしても奇タイプで閉じる（第2円族 (35,51,63,73) の m=74 到着以降も含む）"
- type: related
  target: K0446
  note: "w=4 完全分類の全タイプが奇であることの理論的説明"
- type: related
  target: K1666
  note: "境界最大性の前提（w=5,6,7 の空性）は奇パリティ側が未解決のため m≤10⁸+1 条件付きのまま。本項は偶側のみ無条件化"
- type: related
  target: K1658
  note: "q=2w 境界の行フル計数の安全条件カタログは w≥4 では偶タイプの検索が不要になる"
artifacts:
- path: research/experiments/chord-tuple-even-parity-theorem-20261204/README.md
  role: proof
  note: "定理の完全証明（mod 4 交代補題・放物線形式・mod 8 場合分け）・機械証明書の設計・検証スタック・範囲と限界"
- path: research/experiments/chord-tuple-even-parity-theorem-20261204/scripts/verify_parity_theorem.mjs
  role: verifier
  note: "Node 主系: 列空間 mod 8/16 全列挙証明書（長さ4・5）・陽性対照（長さ3・2階差−8）・mod 4 交代補題・還元検査・2進/奇素数局所可解性"
- path: research/experiments/chord-tuple-even-parity-theorem-20261204/scripts/verify_parity_theorem.py
  role: verifier
  note: "Python 独立実装: パラメータ空間 (u,v) 列挙という別経路の証明書・有理数厳密円検証・有界整数探索・15タイプ全奇性確認"
- path: research/experiments/chord-tuple-even-parity-theorem-20261204/output/parity_theorem_certificate.json
  role: data
  note: "全証明書と対照の成果物（長さ4/5 mod 8・16 は 0 解・対照は非零・k=3..14 の 2進可解数 4^(k-3)・p≤200 の素数別解数）"
- path: research/experiments/chord-tuple-even-parity-theorem-20261204/output/py_verify.json
  role: data
  note: "Python 独立系統の全成果物（判決 12 項目すべて PASS・(8,18,24) の円中心 (12,33)・r²=1105 の有理数厳密検証含む）"
status: proved
---

# 弦タプルの偶パリティ不可能性定理（2階差 −2 の平方数列は長さ 3 で尽きる）

## 主張（すべて全称・証明付き）

1. **定理**: 4 個以上の整数の平方で定数 2階差 −2 を持つ列は存在しない。
   すなわち d_0..d_3 ∈ ℤ が d_y² − 2d_{y+1}² + d_{y+2}² = −2 (y=0,1)
   を満たすことはない（零・負・重複を許しても）。長さ 5 以上は長さ 4 の
   prefix で自動的に不可能（長さ 5 の直接の mod 8/16 列挙でも確認）。
2. **系1**: K1664 の弦タプルで全偶のものは d 列（2階差 −2）と一対一なので、
   **全偶弦タプルは w=3 のみ**。w ≥ 4 のすべての弦タプル・すべての 2w 点円は奇弦。
   偶 w=3 タイプは実在する（(8,18,24) = K1665 の C=24 偶パリティ初、
   幾何検証済み: 3×25 盤・中心 (12,33)・r²=1105）。
3. **系2**: 5平方問題（K1665 未解決）の偶パリティケースは全 C で閉鎖。
   w=5 タイプの探索・カタログは奇パリティのみでよい。w=6,7 も prefix カスケードで同様。
4. **系3**: K0317/K0446 の w=4 15タイプ全奇は必然。4×m q=8 の 8点円カタログは
   全 m で奇タイプのみで完結する。
5. **記録（奇ケース）**: 奇パリティ w=5 の系は局所可解。
   2進: 解集合 mod 2^k はちょうど {s_0 ≡ 1, δ ≡ 4 (mod 8)}（4^(k−3) 個・k≤14 機械確認）。
   奇素数: p ≤ 200 すべて可解（最小は p=7 の 1 解 (s_0,δ)=(2,2)）。
   よって奇ケースの空性証明は本質的に大域的で、未解決のまま
   （ヒューリスティックには期待個数 O(1/B) → 空と予想）。

## 証明の骨子

- **mod 4 交代補題**: 平方 ≡ 0,1 (mod 4) と 2階差 −2 ≡ 2 (mod 4) から、
  d_{y+1} 偶 ⟺ (d_y, d_{y+2}) が両奇、d_{y+1} 奇 ⟺ 両偶。パリティは厳密交代。
- **放物線形式**: u = d_0², v = d_1² − d_0² + 1 で d_y² = u + vy − y²。
- **mod 8 矛盾**: (偶,奇,偶,奇) は y=1,3 の条件から v ≡ 0 (mod 4)・u ≡ 2 (mod 4)
  だが u = d_0² ≡ 0 (mod 4) で矛盾。(奇,偶,奇,偶) は y=1 から v ≡ 0 (mod 4)、
  y=2 から v ≡ 2 (mod 4) で矛盾。
- **機械証明書**: 整数解は mod M 解に落ちるので、mod 8（+ mod 16）全列挙が完全証明。
  列空間（4096/65536 組）とパラメータ空間 (u,v)（独立実装）の両方で 0 解。
  対照として長さ 3（32 解 mod 8）と 2階差 −8 長さ 4（320 解 mod 8）は
  正しく非零を返し、証明書の空振りでないことを確認。

## 範囲と限界

- 定理・系1〜3 は全称で証明済み（mod 8 全列挙は有限計算の外挿でなく完全証明）。
- 奇パリティ w=5 の空性は未解決（本項は偶側のみ閉鎖）。K1665 の観測的空性
  （C ≤ 10⁸）と合わせ、w=5 は「奇パリティかつ C > 10⁸」のみが残る。
- w=3 の偶タイプリストの漸近挙動（個数・密度）は未解析。
- 11×11 への直接影響なし（w=11 の C ≤ 10 は K1665 の空性で既に被覆）。

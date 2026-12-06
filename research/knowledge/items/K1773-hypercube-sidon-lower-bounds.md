---
id: K1773
title: 二値超立方体の共円4点容量 a(d) の下界大幅更新 (a(6) ≥ 15・a(7) ≥ 22・a(8) ≥ 31・a(9) ≥ 43・a(10) ≥ 60) と経験則 a(d) ≈ 1.9·2^{d/2}、seed 初期化完全 B&B (sidon_bb2.js) による a(6) 確定計算の開始
kind: proposition
status: proved
topics: [circle-4, hypercube, capacity, lower-bound, sidon-set, greedy-witness, dimension-generalization]
aliases: [a(6) lower bound 15, hypercircle capacity d=7..10, sidon greedy hypercube, 1.9 times 2^{d/2} law]
relations:
- type: depends_on
  target: K0545
  note: 命題 D (共円 safe ⟺ Z^d-Sidon) の証明は K0545/K0713 の中点構造に基づく。本項の witness 構成・検証はすべてこの特徴づけの上に立つ
- type: related
  target: K0526
  note: a(3)=5 と一致する既知値 (d=3)。本項は d=6..10 に下界を新設
- type: related
  target: K0714
  note: a(4)=7 と一致する既知値 (d=4)
- type: related
  target: K1758
  note: 同レーン (d次元共円・高速レーン) 第7ラウンドの平面系成果。本項はその後半として超立方体系に戻った作業
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/greedy_sidon_hypercube.js
  role: verifier
  note: ランダム化貪欲 (決定論 PRNG mulberry32・WLOG 0∈S・対和キーふるい) による任意 d の Sidon witness 構成。d=6 は 40,000 restarts で 15 が plateau
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/verify_sidon_hypercube.py
  role: verifier
  note: Python (JS とコード非共有) の独立検証器。C1: 全対和相異性 (証明済み Sidon 特徴づけ)。C2: 全 C(n,4) 組の 4 点共面性を整数ガウス消去ランクで直接判定 (橋渡し命題により {0,1}^d の禁止 ≡ 共面)。d 任意
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/sidon_bb2.js
  role: verifier
  note: published sidon_bb.js + BEST_INIT/SEED (検証済み下界 witness で枝刈り初期化・起動時 seed 再検証・枝刈り規則 chosen+alive≤best は不変なので完全性保存) + 進捗ログ。d=2..5 で published 版とノード数完全一致 (5/33/1261/197859)・best 完全一致 (3/5/7/12)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon/sidon_d6_witness.json
  role: data
  note: a(6) ≥ 15 の witness (15 点・整数エンコード・0 含む)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon/sidon_d7_witness.json
  role: data
  note: a(7) ≥ 22 の witness
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon/sidon_d8_witness.json
  role: data
  note: a(8) ≥ 31 の witness
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon/sidon_d9_witness.json
  role: data
  note: a(9) ≥ 43 の witness
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon/sidon_d10_witness.json
  role: data
  note: a(10) ≥ 60 の witness
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon/verify_sidon_lower_bounds.json
  role: data
  note: 統合検証レポート (d=6..10・C1+C2 すべて PASS・all_pass=true。d=10 は C(60,4)=487,635 組すべて非共面)
---

## 主張

二値超立方体 {0,1}^d の共円4点容量を a(d) とする (禁止 = 4 相異点が同一円周上 or 同一直線上。命題 C/D により safe ⟺ Z^d-Sidon (B_2) 集合、⟺ 4 点共面組なし)。

**下界 (有限構成・全称でない)**: a(6) ≥ 15、a(7) ≥ 22、a(8) ≥ 31、a(9) ≥ 43、a(10) ≥ 60。
いずれも明示 witness による (artifacts 参照)。a(6) の従来下界は d=5 witness の埋め込みによる 12 で、**15 への更新は超立方体の構造を使わない自明埋め込みを 3 点上回る**。d=7..10 は本項が初着手 (従来 ≥12 のみ)。

**上界 (既知・計数上界)**: a(d)(|a(d)|−1) ≤ 3^d − 1 より a(6) ≤ 27・a(7) ≤ 47・a(8) ≤ 81・a(9) ≤ 140・a(10) ≤ 243。

**経験則 (予想)**: c(d) := a(d)/2^{d/2} は d=4..10 の既知値・下界で 1.75, 2.13, 1.875, 1.945, 1.938, 1.90, 1.875 と安定し、

  **a(d) = Θ(2^{d/2})、より具体的には a(d) ≈ 1.9·2^{d/2}**

と予想する。計数上界 3^{d/2} との比 (3/2)^{d/2} は指数的に開くので、計数上界は a(d) の正しいオーダーを与えない。部分集合表示 (点 ↔ A ⊂ [d]) で条件は「全対 {A,B} の (A∩B, A△B) が相異なる」族であり、(交わり, 対称差) による対の復元性を問う recovering pair 型の族に対応する。既知の組合せ論的界との厳密な対応 (上界側の 2^{d/2}·poly 証明の可否) は未調査で次課題。

## 構成と証明

**witness の正当性**: 各 witness S について (i) すべての相異なる対の整数ベクトル和 p_i+p_j が相異なること (命題 D により safe と同値)、(ii) 4 点共面組が存在しないこと (命題 C により禁止と同値)、の 2 系統を独立に検証した (verify_sidon_hypercube.py・全対全数判定・C2 は全 C(n,4) 組の整数ランク計算)。(i) と (ii) は理論上同値だが検証コード系が独立 (対和の辞書順比較 vs 差分行列のガウス消去) なので、実装バグに対する二重防護である。よって各 witness は安全集合であり、a(d) ≥ |S| が確定する。

**貪欲の性質**: greedy_sidon_hypercube.js は候択順序を決定論 PRNG でランダム化し、対和キーが既使用と衝突する候補を棄却する貪欲を多点 restart する (WLOG 0∈S は XOR 平行移動不変性による)。d=6 では 40,000 restarts すべて 15 を超えなかった (plateau)。これは a(6)=15 の弱い証拠 (決定的でない) であり、確定には完全 B&B を要する。

**B&B の完全性**: sidon_bb2.js は published sidon_bb.js の探索木を不改変とし、初期値 best を検証済み下界 witness で置き換えるのみ。枝刈り規則「chosen+alive ≤ best で打ち切り」は best が真の最大値以下である限り健全で、seed は下界 (達成可能値) なので a(6) の正確な決定を保存する (best は単調に増加し、seed を超える集合が存在すれば必ず発見される)。d=2..5 で published 版とノード数・best が完全一致することを較正済み。実行は BEST_INIT=15・SEED=d=6 witness で開始し、完了時に a(6) の確定値として反映する。

## 検証

- **C1 (対和相異性)**: d=6..10 の各 witness で全対和が相異なる (105/231/465/903/1770 対和・重複 0)。
- **C2 (非共面・幾何独立)**: 全 4 点組 C(15,4)=1,365・C(22,4)=7,315・C(31,4)=31,465・C(43,4)=123,410・C(60,4)=487,635 組を整数ランクで判定し、共面組 0 (直線 4 点組も 0)。
- **較正 (sidon_bb2 vs published)**: d=2..5 のノード数 5/33/1261/197859・best 3/5/7/12 が sidon_bb_d{2..5}.json と完全一致。
- **seed 起動時検証**: B&B は seed の対和相異性を再検証してから探索を開始 (不正 seed は即時 abort)。
- 統合レポート: output/sidon/verify_sidon_lower_bounds.json (all_pass=true)。

## エピステミック状態

下界 a(6) ≥ 15・a(7) ≥ 22・a(8) ≥ 31・a(9) ≥ 43・a(10) ≥ 60 は明示 witness の 2 系統独立有限検証による確定値 (全称主張ではない)。a(d) ≈ 1.9·2^{d/2} は d=4..10 の 7 点に基づく予想 (上界側の理論的裏付けなし)。a(6) の上界 27 は計数上界の引用。a(6) の確定値は実行中の完全 B&B の完了待ち (本項執筆時点では [15,27])。標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行 (sandbox に repo なし・SCHEMA.md と K1743/K1758 型に手動準拠・慣例開示)。

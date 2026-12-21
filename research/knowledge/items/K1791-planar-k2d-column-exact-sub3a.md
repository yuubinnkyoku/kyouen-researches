---
id: K1791
title: 平面 K_2D 飽和未満厳密値の確定: K_2D(6,10)=15・K_2D(6,11)=16・K_2D(6,12)=17・K_2D(7,14)=20。k=3a−1 ペア列モード（pack_enum3）と k=3a−2 の 2ペア列/単独列モード（pack_enum4）の完全被覆論法、(4,7) 構造仮定なしブートフォース交叉検証。線形域の素朴な延長は a=7 で反例（(7,14)=20≠19・値の停滞）
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, decision-procedure, exhaustive-enumeration, incremental-pruning, brute-force-crosscheck]
aliases: [k2d 6x10 = 15, k2d 6x11 = 16, k2d 6x12 = 17, k2d 7x14 = 20, pack_enum3 pair mode, pack_enum4 2P S modes, sub-3a column deficit argument, linear regime a7 counterexample]
relations:
- type: extends
  target: K1784
  note: K1784 主張2 の K_2D(6,12)≤17 を witness で =17 に確定し、a=6 列に (6,10)=15・(6,11)=16 を加える。pack_enum2 v2.2 の T モードを byte-exact に含む汎化 pack_enum3 に k=3a−1 ペア列モードを追加
- type: extends
  target: K1790
  note: K1790 主張3 の K_2D(7,14)≤20 を witness で =20 に確定。a=7 列の線形域 K=m+5 の下端が m=15 であることを確定し、「m∈[m_stab−2,m_stab] で K=m+(3a−m_stab)」という素朴な延長が a=7 で反例であることを示す
- type: depends_on
  target: K1758
  note: 2D 予算定理・行間対和補題（C2）・列/行キャップの必要条件を使用。(4,7)=10 の交叉検証は K1758 出版値と一致
- type: depends_on
  target: K1759
  note: 3軸対和非交補題の c=1 平面インスタンス（C1・C2）
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/pack_enum3.js
  role: verifier
  note: T/P モード列挙器。T は pack_enum2 v2.2 と同一探索（(6,12) フル較正で nodes/dead 出版値完全一致）。P は k=3a−1 を c=0..⌊(a−1)/2⌋ の x 反射軌道被覆で完全列挙。catalog/box mismatch guard 付き（2026-12-07 の誤 catalog 事故の対策）
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/pack_enum4.js
  role: verifier
  note: 本命の新設計。T/P に加え k=3a−2 の 2P（2ペア列・PAIRS=c1,c2・c1+c2≤a−1 を実行）と S（単独列・SINGLEC=c・c=0..⌊(a−1)/2⌋）モード。列不足和2の強制（空列は不足3で不可能）により k=3a−2 の列構造は 2P/S のみ。ラン内標準化なし（過被覆で健全）
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/brute.js
  role: verifier
  note: 構造仮定なしの C(N,k) 全部分集合 catalog ビットマップ検査器。(4,7) で k=9..12 を検査し列挙器の意味論を独立検証
- path: research/experiments/planar-k2d-column-exact-20261207/output/results_6x10_suite.txt
  role: data
  note: (6,10) k=16 の 2P 9ラン + S 3ラン全 found:false（計 374,801,940 nodes）→ K_2D(6,10) ≤ 15
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_p611_c0.json
  role: data
  note: (6,11) k=17 P-mode c=0 found:false・93,033,820 nodes。c=1（81,477,880）・c=2（81,636,280）も同梱、全 found:false → K_2D(6,11) ≤ 16
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_p612_c1.json
  role: data
  note: (6,12) k=17 witness [0,1,5,7,12,14,23,26,32,39,51,53,58,60,63,64,70]・981,998 nodes・0.47s。c=2 witness [0,1,2,7,11,13,24,33,38,39,47,58,60,64,69,70,71] も同梱 → K_2D(6,12) ≥ 17
- path: research/experiments/planar-k2d-column-exact-20261207/output/out_t714_c0.json
  role: data
  note: (7,14) k=20 witness [0,2,3,12,17,19,22,29,31,41,50,58,63,74,81,83,86,88,89,97]・3,187,874,828 nodes → K_2D(7,14) ≥ 20。ペア列は x=0（2点）+ x=1..6 トリプル
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_6x10_k15_s1.json
  role: data
  note: (6,10) k=15 witness [0,3,4,6,7,15,17,25,32,40,44,50,52,54,59]・SA seed 1・11.6s。seed 2・3 も発見（全 Fraction safe 1365 組）→ K_2D(6,10) ≥ 15
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_6x11_k16_s1.json
  role: data
  note: (6,11) k=16 witness [1,5,11,12,14,15,23,26,30,38,46,52,54,55,63,64]・61.6s・Fraction safe 1820 組 → K_2D(6,11) ≥ 16
- path: research/experiments/planar-k2d-column-exact-20261207/output/xv/xcheck_47_summary.json
  role: data
  note: (4,7) 交叉検証の統括。brute 484 安全集合 = 2P 420 + S 64（他構造ゼロ）、実行 6ラン全 found:true・全 witness が 484 のメンバー、k=11/k=12 陰性一致
- path: research/experiments/planar-k2d-column-exact-20261207/output/xv/brute_47_k10_all.json
  role: data
  note: (4,7) k=10 の全 484 安全集合（13,123,110 部分集合検査・--all）
- path: research/experiments/planar-k2d-column-exact-20261207/output/cal3_6x12.json
  role: data
  note: pack_enum3 T-mode (6,12) フル較正・nodes 106,147,030 / dead 105,664,544 が K1784 出版値と完全一致
- path: research/experiments/planar-k2d-column-exact-20261207/output/cal3_6x13p0.json
  role: data
  note: (6,13) k=17 P-mode 陽性対照 c=0 witness・15,159,972 nodes。c=1・c=2 も同梱、すべて witness 発見・Fraction safe
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x14_k20_summary.json
  role: data
  note: (7,14) k=20 の SA 7 seed 全敗（best_score 1）の記録。列挙が witness を発見したため、SA 停滞が非存在の証拠にならない実例
- path: research/experiments/planar-k2d-column-exact-20261207/output/catalog_sha256.txt
  role: data
  note: 使用 catalog の sha256 pin（4x7/6x10/6x11/6x12/6x13/7x13/7x14）。7x14 の f7f22cea… は K1790 出版 pin と一致
scope: >-
  平面格子 {0..a−1}×{0..m−1}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズ K_2D(a,m) の飽和未満 (k<3a) 厳密値 4件の確定
  （(6,10)=15・(6,11)=16・(6,12)=17・(7,14)=20）、k=3a−1 ペア列モードと
  k=3a−2 の 2ペア列/単独列モードによる完全列挙の被覆論法、(4,7) での
  構造仮定なしブートフォース交叉検証、および a=6/a=7 列の線形域の観測
  （素朴な延長は a=7 で反例・(7,14) で値が停滞）。
---

## 主張

1. **K_2D(6,10) = 15**（新厳密値）。上界: k=16 の完全列挙（2P 9ラン +
   S 3ラン、すべて found:false、計 374,801,940 nodes）で 16点安全集合は
   存在しない。下界: k=15 witness
   `[0,3,4,6,7,15,17,25,32,40,44,50,52,54,59]`
   （SA seed 1・11.6s。seed 2・3 も別 witness を発見）。
   すべて catalog-free Fraction 検査（C(15,4)=1365 組）で 0違反。
2. **K_2D(6,11) = 16**（新厳密値）。上界: k=17 の完全列挙（P モード
   c=0,1,2、すべて found:false、計 256,147,980 nodes）。下界: k=16 witness
   `[1,5,11,12,14,15,23,26,30,38,46,52,54,55,63,64]`
   （SA・61.6s・Fraction 検査 C(16,4)=1820 組 0違反）。
3. **K_2D(6,12) = 17**（新厳密値）。上界: K1784 主張2（18点非存在・出版済み）。
   下界: k=17 witness ×2（P モード c=1 が 0.47s・c=2 が 19.3s で発見）。
   c=1 witness `[0,1,5,7,12,14,23,26,32,39,51,53,58,60,63,64,70]`
   （Fraction 検査 C(17,4)=2380 組 0違反）。
4. **K_2D(7,14) = 20**（新厳密値）。上界: K1790 主張3（21点非存在・出版済み）。
   下界: k=20 witness（P モード c=0・3,187,874,828 nodes）
   `[0,2,3,12,17,19,22,29,31,41,50,58,63,74,81,83,86,88,89,97]`
   （ペア列 x=0・他6列トリプル。Fraction 検査 C(20,4)=4845 組 0違反）。
   補助: k=19 witness ×2 も同梱（3876 組 0違反）。
5. **方式（k=3a−1）**: 列キャップ ≤3（同一列4点は共線禁止）と鳩の巣により、
   k=3a−1 点安全集合の列構造は「1ペア列 + (a−1)トリプル列」に強制される
   （列不足 d_i=3−n_i≥0 の和が 1）。x 反射 x→a−1−x はペア列 c を a−1−c に
   写すので、c=0..⌊(a−1)/2⌋ の実行で各反射軌道を少なくとも1回被覆する
   （自己反射列 2c=a−1 は y1+y2≤m−1 標準化で過被覆を削減。過被覆は健全）。
6. **方式（k=3a−2）**: 列不足の和が 2で、空列は単独で不足3となるため各列は
   非空。よって列構造は「2ペア列（2P）」または「1単独列（S）」のみ。
   2P は (c1,c2), c1<c2, c1+c2≤a−1 を、S は c=0..⌊(a−1)/2⌋ を実行して
   完全被覆する（ラン内標準化なし・Y 反射像の冗長列挙は健全）。
7. **(4,7) 交叉検証**: 構造仮定なしブートフォース（C(28,k) 全部分集合・
   catalog ビットマップ検査）が k=12: 0・k=11: 0・k=10: 484・k=9: 12,640 を
   確定。484 は 2P 型 420 + S 型 64 に完全分解（他構造ゼロ=主張6の実証）。
   実行 6ラン（2P×4+S×2）すべて found:true・witness は全て 484 のメンバー、
   k=11 の P モード c=0,1 と k=12 の T モードは found:false で陰性一致。
   **P モードの陰性意味論（found:false ⟺ 非存在）が独立手段で検証された**。
   (4,7)=10 は K1758 出版値と一致。

## 根拠

必要条件と catalog 適用時点強制は K1784/K1790 と同一（C1・C2・行帽 ≤3・
完全 catalog の CSR 適用時点検査で完全割付は自動的に catalog-clean）。
k=3a−1/k=3a−2 では上の列構造強制により、モード別の列挙が全安全集合を
被覆する: 発見 ⟺ witness、全ラン尽くし ⟺ 当該 k の安全集合なし。

- (6,10) k=16: 2P (0,1)(0,2)(0,3)(0,4)(0,5)(1,2)(1,3)(1,4)(2,3) +
  S 0,1,2 の 12ラン。nodes 31.7M/30.9M/35.0M/40.7M/61.6M/27.9M/29.4M/
  44.2M/29.9M/17.5M/13.0M/12.9M、すべて found:false。
- (6,11) k=17: P c=0: 93,033,820 / c=1: 81,477,880 / c=2: 81,636,280 nodes、
  すべて found:false。
- (6,12) k=17: P c=1 が 981,998 nodes で witness 発見（(6,13) k=17 陽性対照
  c=1 と同一 witness・埋め込み整合）。
- (7,14) k=20: P c=0 が 3,187,874,828 nodes で witness 発見。SA は 7 seed
  すべて best_score 1 で停滞しており、列挙でのみ到達した深い witness。
- (6,13) k=17 陽性対照: c=0,1,2 すべて witness 発見（15.2M/4.7M/5.9M nodes）。

## 検証

- **T モード較正**: pack_enum3 (6,12) フル 106,147,030/105,664,544/found:false
  が K1784 出版値と完全一致。pack_enum4 の T/P は pack_enum3 と L0 スライス
  実行で nodes/dead/witness 完全一致。
- **陽性対照**: (6,13) k=17 が 3 c すべてで既知規模の witness を発見。
- **(4,7) 交叉検証**: 主張7のとおり。ブートフォースは列挙器とコード非共有。
- **witness 独立検査**: 採用 witness すべて（(6,10)×3・(6,11)・(6,12)×2・
  (7,14) k20・k19×2・(6,13) 対照×3・(4,7)×6）が catalog-free Fraction 3D
  検査で safe。
- **catalog**: gen_catalog.js --verify PASS・sha256 pin。7×14 は K1790 pin と
  一致（byte-identical 再生成）。
- **事故の開示**: (6,11) の最初の実行は誤って 6×12 catalog で走り、CSR 索引
  衝突により健全でない（偽拒絶の可能性）と判明・全廃棄。pack_enum3 に
  catalog/box mismatch guard（maxId ≥ N で exit 5）を追加し、正しい
  quads_6x11.json で再実行した結果のみを採用。

## エピステミック状態

4 厳密値は有限完全列挙（上界）と Fraction 検査 witness（下界）による厳密値。
列挙の健全性は列構造強制（全称的事実）・反射軌道被覆の被覆論法・C1/C2 出版
補題・catalog 二重構成・較正・(4,7) 交叉検証で支えられる。SA は
ヒューリスティックであり失敗は何も証明しない（(7,14) k=20 の 7 seed 停滞と
その後の列挙発見が実例）。線形域の観測（下記）は有限データに基づく予想。

## 観測（予想・定理ではない）

- a=6 列: (6,6)=11, (6,7)=13, **(6,10)=15, (6,11)=16, (6,12)=17**, (6,13)=18。
  傾き1の線形域 K=m+5 は m=10..13 で成立（m_stab(6)=13 の3つ下まで）。
- a=7 列: **(7,14)=20, (7,15)=20**, (7,16)=21。線形域 K=m+5 は m=15,16 のみ。
  m=14 では値が停滞（K_2D(7,14)=K_2D(7,15)=20）し、素朴な延長
  「K=m+(3a−m_stab) が m∈[m_stab−2,m_stab] で成立」は **a=7 で反例**
  （予測19に対し実際は20）。線形域の下端は a により異なる。
- (7,13) k=20 の P モード列挙は本項目出版時点で進行中（c=0・c=1 完走
  found:false・計 6,946,829,588 nodes。c=2,3 残り）。完了すれば別途報告。

## 更新（2026-12-07: K1792 による）

(7,13) k=20 の P モード列挙が完走した。c=2: 3,110,420,534 nodes・
c=3: 1,951,638,874 nodes、4ラン計 12,008,888,596 nodes すべて
found:false → K_2D(7,13) ≤ 19。k=19 witness（SA seed 4・Fraction 検査
3876 組 0違反）と合わせ **K_2D(7,13) = 19**（K1792）。a=7 列の観測は
m=13 まで拡張され、m=13,14 は K=m+6、m=15,16 は K=m+5 と傾き1域の
切片が飽和近傍で 6→5 に落ちる（停滞 (7,14)=(7,15)=20 の別表現）。
本項目の「素朴な延長は a=7 で反例」観測は確定値で補強された。

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure
class は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
（sandbox に repo 全体なし・慣例開示）。

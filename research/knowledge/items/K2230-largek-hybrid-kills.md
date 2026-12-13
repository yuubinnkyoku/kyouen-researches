---
id: K2230
title: "残存 moment 生存盤の hybrid 一掃: (143,238,666)・(1362,210,084,640)・(2679,1,600,481,928)・(7887,40,868,538,490) がいずれも q=2 でkill（(56,13,887) は K2228 の第三系統確認）。K2226 生存12盤は k=4（実在）を除き全滅し、4≤k≤10⁴ の素朴鳩の巣境界盤 n_b(k) は完全閉鎖。先験的連鎖は n≥115 s≥13 から n≥83,308,339,999 s≥10001 まで全 s=13..10001 で無段差（組み立て機械検証済み）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-budget0-moment-0200z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- hybrid kills of the remaining moment-surviving boards (143, 1362, 2679, 7887) all at q=2
- third-system confirmation of the K2228 kill of (56, 13887)
- budget-1 boundary boards closed for all 4<=k<=10^4 except k=4 (real)
- a priori chain gapless for every s=13..10001 (n>=83,308,339,999 => s>=10001)
relations:
- type: extends
  target: K2227
  note: "正確勘定ハイブリッドを残存生存盤に適用。ボトルネック修正: modpigeon_b1.mjs の盤剰余計数が O(n) の愚直ループだったため k=7887（n≈4.1e10）が完走不能だったのを閉形式で O(q) 化（naive と回帰全一致）。k=56..2679 の既存killは修正後も同一結果"
- type: extends
  target: K2228
  note: "K2228「次の未処理 moment 生存盤は k=143」を実行し、k=143・1362・2679・7887 をkill。また本項の Python 検証（対称関数畳み込み tri 計数・j範囲閉形式盤計数）が K2228 の (56,13887) kill（q=2 可行1件・q=3 可行0）を第三系統として独立確認（K2228 は第三者検証未実施と明記していた）"
- type: related
  target: K2226
  note: "moment 掃引 k=4..10⁴ の生存12盤（k=4,8,11,12,16,19,28,56,143,1362,2679,7887）のうち k=4 を除く11盤が K2227（6盤）+K2228（1盤）+本項（4盤）で全滅"
- type: related
  target: K2223
  note: "k≡1 (mod 4) 側の境界盤は K2223 紙証明（x²+7=23·2^c 完全解 K2229 により天井なし）で全滅。k=5 n=7 は完全列挙で不在。よって 4≤k≤10⁴ の境界盤は k=4（実在する飽和4点集合6件）を除き完全閉鎖"
artifacts:
- path: research/experiments/parabola-budget0-moment-0200z-20261213/README.md
  role: proof
  note: "§9（addendum 4）: ボトルネック修正・kill表・10⁴ 以下の完全閉鎖・連鎖延伸・エピステミクス"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/modpigeon_b1.mjs
  role: verifier
  note: "主実装（盤剰余計数の閉形式化のみ変更・列挙ロジック不変）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/verify_modpigeon_b1.py
  role: verifier
  note: "独立Python実装の拡張: board_counts_fast（j範囲閉形式）・tri_counts_conv（対称関数恒等式 e₃=(p₁³−3p₁p₂+2p₃)/6・JS/要素展開と無共有の第三アルゴリズム）・両者の回帰全一致・大規模kクレームの完全分布列挙・board(3) 飽和4点集合の全6件化（0150zエラッタ整合）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/chain_assembly.py
  role: verifier
  note: "連鎖組み立ての機械検証: kill台帳（K2223/K2226/K2227/K2228/K2230）から k=5..10⁴ の未killが空・n_b 単調増加・s=13..10001 の無段差・アンカー列の算術"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/modpigeon_b1.log
  role: data
  note: "addendum 4 セクション: 5盤の走査ログ（k=143/1362/2679/7887 の新規kill・k=56 の再現・正の対照 (4,3) の q=2..12 拡張）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/verify_modpigeon_b1.log
  role: data
  note: "Python独立検証の実行ログ（total failures: 0）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/chain_assembly.log
  role: data
  note: "連鎖組み立て機械検証のログ（total failures: 0）"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤 (143, 238,666)・(1362, 210,084,640)・(2679, 1,600,481,928)・(7887, 40,868,538,490) における飽和 k 点集合の不可能性（K2227 の紙証明補題2本 + 有限完全列挙・無条件）+ 10⁴ 以下の境界盤閉鎖と先験的連鎖の組み立て"
evidence: "kill 4盤（いずれも q=2）: (143,238,666) S=±20・Σt²=918,171,699,502 / (1362,210,084,640) S=±174・Σt²=6,689,024,843,415,486,916 / (2679,1,600,481,928) S=±558・Σt²=763,056,085,030,948,881,628 / (7887,40,868,538,490) S=±631・Σt²=1,464,056,141,079,105,932,925,751。各盤で moment 合同条件 + 正確勘定等式を満たす剰余分布が q=2 で1つも存在せずkill（2実装交叉: joint-DP JS と Python 完全分布列挙・後者は閉形式盤計数と対称関数畳み込み tri 計数を使用）。k=56 は q=2 可行1件（c=[28,28]）・q=3 可行0で K2228 と一致（第三系統確認）。連鎖: 各 k=5..10⁴ の境界盤kill + 鳩の巣（n>n_b(k) は外点数>C(k,3) で自明不可能）+ n_b 単調性から n≥n_b(s−1) ⇒ s(n)≥s が s=13..10001 の全列で成立（chain_assembly.py で機械検証・失敗 0）"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "K2226 moment 生存12盤の残り4盤（k=143,1362,2679,7887）+ K2228 の第三系統確認。coverage of the boundary closure: 4≤k≤10⁴（k=4 を除く全 k）"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: K2227 の正確勘定補題 + K2226 のモーメント補題（両方紙証明・K2227 は4実装検証済み）+ 各盤 killing q での有限完全列挙（2実装交叉）
  independent_check: "verify_modpigeon_b1.py: 新規4盤の q=2 可行 0・k=56 の q=3 可行 0/q=2 可行 1（K2228 一致）・board_counts_fast/tri_counts_conv の回帰全一致・board(3) 飽和4点集合全6件の整数レベル等式検証（全 q=2..12）・失敗 0。tri_counts_conv は JS の場合分け閉形式・要素展開のいずれとも異なる第三アルゴリズム"
  note: "k>10⁴ の budget-1 生存盤の数論的特徴づけは次の課題（K2226 §6 と共通）→ 0315z セッション（K2231）で完了: 合同式直接求解で掃引を 94,906,268 まで延伸し新規生存6盤を確定・全滅、本項の4盤は第三アルゴリズム（直接 c[0] 列挙）で第三者検証済み。実行環境: Node v22.23.5・Python 3.12・単一コンテナ（cgroup 実質1コア）。11×11 空盤の勝敗には影響しない（放物線盤の計数下界）"
---

# K2230: 残存生存盤の一掃と 10⁴ 以下の完全閉鎖

## 1. ボトルネック修正

`modpigeon_b1.mjs` の盤剰余計数 `boardResidueCounts` は p を −n..n で
愚直にループする O(n) 実装だったため、k=7887（n = 40,868,538,490）では
約 8×10¹⁰ 反復が必要で完走しなかった（280s タイムアウト）。閉形式
（非負側 ⌊(n−r)/q⌋+1 ＋ 負側 ⌊(n−rr)/q⌋+1, rr = (q−r) mod q）で
O(q) 化し、naive ループと n=0..255・q=2..18 で全一致回帰。
k=56..2679 の既存killは修正後も完全に同一結果（S候補・kill q・
q=2 の k=56 生存分布 1件まで一致）。列挙ロジック（joint DP・DFS・
正確勘定検査）は不変。

## 2. kill 4盤 + K2228 第三系統確認

| k | n | kill q | S候補 | Σt² |
|---|---|---|---|---|
| 56 | 13,887 | 3 | ±16 | 1,247,311,816（K2228 一致の再確認） |
| **143** | **238,666** | **2** | ±20 | 918,171,699,502 |
| **1362** | **210,084,640** | **2** | ±174 | 6,689,024,843,415,486,916 |
| **2679** | **1,600,481,928** | **2** | ±558 | 763,056,085,030,948,881,628 |
| **7887** | **40,868,538,490** | **2** | ±631 | 1,464,056,141,079,105,932,925,751 |

いずれも moment 合同条件（Σc_r·r ≡ S・Σc_r·r² ≡ Σt² mod q）と
正確勘定等式 tri[s] = ext[−s] + [s ≡ sum(u)] を満たす分布が killing q
で1つもない。2実装交叉: 出版 joint-DP JS と、拡張 Python 検証器
（q≤3 は葉数 ≤ (k+1)² の完全分布列挙）が一致・失敗 0。

Python 側は大規模 k 向けに2つの独立アルゴリズムを追加した:
`board_counts_fast`（p = r + q·j の j 範囲による閉形式・naive と全一致
回帰）と `tri_counts_conv`（対称関数恒等式 e₃ = (p₁³−3p₁p₂+2p₃)/6 を
Z[z]/(z^q−1) で評価・JS の場合分け閉形式とも要素展開とも無共有。
300件ランダム回帰で要素展開と全一致。これにより k=56 のkill判定は
第三系統確認となり（K2228 は「第三者検証未実施」と明記していた）、
本項の4盤は2実装交叉（第三者検証は次回候補）→ 0315z セッション（K2231）で第三者検証済み: 直接 c[0] 列挙（第三系統）で4盤とも q=2 kill を再現。

## 3. 10⁴ 以下の境界盤の完全閉鎖

K2226 moment 掃引（k=4..10⁴, k ≢ 1 mod 4）の生存12盤
k = 4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887 のうち:

- §K2227（0200z）: k=8, 11, 12, 16, 19, 28 をkill
- K2228（0150z）: k=56 をkill
- 本項: k=143, 1362, 2679, 7887 をkill

よって **k=4（board(3) に実在する飽和4点集合6件・正の対照）を除く
全11盤がkill**。k ≡ 1 (mod 4) 側は K2223 紙証明（x²+7 = 23·2^c の
完全解 K2229（0300z）により天井なし）、k=5 は完全列挙で不在。
**帰結: 4 ≤ k ≤ 10⁴ の素朴鳩の巣境界盤 n_b(k) に飽和 k 点集合は
k=4 を除いて存在しない**（すべて紙証明補題 + 有限完全列挙の無条件結果）。

## 4. 先験的連鎖の無段差延伸（s = 13..10001）

各 k の境界盤killは n ≥ n_b(k) の全盤で飽和 k 点集合を排除する
（n_b(k) でkill・n > n_b(k) は外点数 > C(k,3) で鳩の巣により自明）。
n_b は厳密単調増加なので、k = s−1 がkill済みなら列
「n ≥ n_b(s−1) ⇒ s(n) ≥ s」が立つ。k=5..10⁴ の未killが空になった
ため、連鎖は:

| n ≥ | 115 | 4,959 | 13,887 | 238,666 | 210,084,640 | 1,600,481,928 | 40,868,538,490 | 83,308,339,999 |
|---|---|---|---|---|---|---|---|---|
| s ≥ | 13 | 41 | 57 | 144 | 1363 | 2680 | 7888 | 10001 |

の**全 s = 13..10001 で無段差**（アンカー列のみ表示。最終列は k=10⁴ が
moment 整数性でkill済みによる）。組み立ては `chain_assembly.py` が
機械検証（kill台帳から未kill空・n_b 単調・被覆 ALL PASS・失敗 0）。

## 5. エピステミクス

- kill判定は K2227 の2補題（紙証明・4実装検証済み）+ killing q での
  有限完全列挙で無条件。新規4盤は2実装交叉・第三者検証は次回候補 → 0315z（K2231）で第三者検証済み（直接 c[0] 列挙で4盤とも q=2 kill を再現）。
  k=56 は本項で第三系統確認（K2228 の2実装と合わせ3実装）。
- counting-feasible は存在主張ではない。k=4 n=3 の生存は必要条件の
  通過であり、実在6件（0150zエラッタ）は完全列挙による別確認。
- 11×11 空盤の勝敗に影響しない（放物線盤の計数下界）。
  **11×11 は UNKNOWN のまま**。
- k > 10⁴ の budget-1 生存盤の数論的特徴づけ（二次合同式 2A·S² ≡ −N
  (mod D) の直接求解）は次回課題 → 0315z（K2231）で実施済み: 合同式
  直接求解で掃引を 94,906,268 まで延伸し生存18盤を確定（新規6盤は
  hybrid で全滅・k=4 のみ実在の正の対照）。k > 10⁴ では moment 掃引が
  未実施（生存盤リスト未知）→ 同セッションで 94,906,268 まで実施済み
  （生存盤リスト確定済み）。

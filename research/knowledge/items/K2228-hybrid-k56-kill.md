---
id: K2228
title: "k=56 (n=13,887) の budget-1 境界盤が moment+正確勘定 hybrid で q=3 kill（2実装交叉）: K2226 moment 生存12盤のうち最小のものが崩壊し、素朴鳩の巣境界の閉鎖は k≤56 に拡大。先験的下界は n≥5,350 で s≥42 から n≥13,887 で s≥57 まで16列が無段差で延伸"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-k2228-hybrid-k56-0150z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- hybrid kill of the smallest moment-surviving board (56, 13887) at q=3
- a priori chain extended to s(n) >= 57 at n >= 13887 (16 new gapless columns)
relations:
- type: extends
  target: K2227
  note: "K2227 §6 の次回課題「k=56 への hybrid 適用」を実行。S候補は ±16 のみ（Σt² = 1,247,311,816・D=2,864）。q=2 は可行（c=[28,28]）・q=3 で可行分布 0 → kill。2実装交叉: 出版 joint-DP JS（modpigeon_b1.mjs・親キット pin 445b1ab4）と枝刈りなし全数列挙（k56_check.py・q=3 は C(58,2)=1,653 分布の全走査）。第三者検証は K2230（0200z・2026-12-13）で完了: 拡張 verify_modpigeon_b1.py（対称関数畳み込み tri 計数・j範囲閉形式盤計数・出版2実装と無共有）が q=2 可行1件・q=3 可行0を再現（kill 3実装化）"
- type: related
  target: K2226
  note: "K2226 の走査で k=56 は moment 整数性を生存した12盤の一つ。本項で kill され、k≤56 の budget-1 境界盤は全滅（k=42..55 は整数性 kill を 0150z が独立再確認・k=41,45,49,53 は K2223 budget-0 紙証明）"
artifacts:
- path: research/experiments/parabola-k2228-hybrid-k56-0150z-20261213/README.md
  role: proof
  note: "kill の意味論・S候補算術・連鎖延伸16列・エピステミクス"
- path: research/experiments/parabola-k2228-hybrid-k56-0150z-20261213/scripts/k56_check.py
  role: verifier
  note: "自己完結型（他キット無依存）・K2227 本文のみから実装・枝刈りなし全数列挙"
- path: research/experiments/parabola-k2228-hybrid-k56-0150z-20261213/output/modpigeon_b1_k56.log
  role: data
  note: "出版 joint-DP JS による走査ログ（q=2 可行1件・q=3 kill）"
- path: research/experiments/parabola-k2228-hybrid-k56-0150z-20261213/output/indep_k56_fullenum.log
  role: data
  note: "独立全数列挙のログ（q=2: 2件・q=3: 0件・q=4: 10件・±S規約）"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤 (56, 13,887) における飽和56点集合の不可能性（K2227 の紙証明補題2本 + 有限完全列挙・無条件）"
evidence: "S候補: |S|≤28 のうち Σt² が整数になるのは S=±16 のみ（Σt² = 2·13887·13888·27775/(3·2864) + 2·256·2,202,202/2864 = 1,247,311,816）。q=2 は c=[28,28] が正確勘定等式を満たし可行。q=3 は1,653分布すべてが moment 合同または正確勘定等式に違反し可行0 → kill（2実装: joint-DP JS と枝刈りなし全数列挙が一致）。帰結: n_b(k)≤13,887 なる全 k≤56 の境界盤がkill済み（41,45,49,53 は K2223・42..55 は K2226 整数性・56 は本項）なので、鳩の巣（n>n_b(k)）と合わせて n≥13,887 で飽和集合サイズは57以上"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "budget-1 境界盤 (56, 13,887) の1盤。k=143 (n=238,666) が次の未処理 moment 生存盤"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: K2227 の正確勘定補題 + K2226 のモーメント補題（両方とも紙証明・K2227 は4実装検証済み）+ q=3 の有限完全列挙（2実装交叉・第三者検証は K2230 で完了・kill 3実装化）
  independent_check: "k56_check.py（自己完結・本文のみから実装）: q=3 全数列挙で可行0を再現。K2230（0200z）: verify_modpigeon_b1.py 拡張版（第三系統）が q=2 可行1件・q=3 可行0・board(3) 飽和4点集合6件の整数レベル検証で一致"
  note: "連鎖延伸16列: n≥5,350 s≥42・5,760 s≥43・6,191 s≥44・6,643 s≥45・7,117 s≥46・7,612 s≥47・8,130 s≥48・8,671 s≥49・9,236 s≥50・9,824 s≥51・10,437 s≥52・11,075 s≥53・11,739 s≥54・12,428 s≥55・13,144 s≥56・13,887 s≥57（各列で k=s−1 が n_b(k) でkill・被覆機械検証 ALL PASS）。11×11 空盤の勝敗には影響しない"
---

# K2228: k=56 境界盤の hybrid kill と先験的連鎖の延伸

## 1. kill の内容

K2227 §6 の次回課題だった (56, 13,887)（K2226 moment 生存12盤のうち最小）
に hybrid を適用した。

- **S候補**: |S| ≤ 6n/(k(k−3)) = 28 のうち Σt² 整数は **S = ±16 のみ**
  （Σt² = 1,247,311,816・D = k²−5k+8 = 2,864）。
- **q=2**: c = [28,28] が moment 合同 + 正確勘定等式を満たし**可行**
  （出版JSのS≥0規約で1件・±S規約で2件）。
- **q=3**: 全1,653分布のうち moment 合同を通るものも正確勘定等式
  tri[s] = ext[(3−s)%3] + [s ≡ sum(u)] を満たさず**可行 0 → kill**。

2実装交叉: 出版 joint-DP JS（`modpigeon_b1.mjs`・親キットのpinをそのまま
使用・改変なし）と、本キットの自己完結型 `k56_check.py`（K2227 本文のみ
から実装・**枝刈りなし**の全数列挙）が完全一致。~~第三者検証は未実施~~
→ **完了（K2230・0200z・2026-12-13）**: 拡張 verify_modpigeon_b1.py
（対称関数畳み込み tri 計数・j範囲閉形式盤計数・出版2実装と無共有の
第三系統）が q=2 可行1件・q=3 可行0を再現し、kill判定は3実装化。

## 2. 境界閉鎖の拡大と連鎖延伸

- **k ≤ 56 の素朴鳩の巣境界盤は k=4（実在）を除き全滅**: k=41,45,49,53
  は K2223 budget-0 紙証明・k=42..55 は K2226 moment 整数性
  （0150z が S候補空集合を独立再確認）・k=56 は本項。
- **先験的連鎖が16列延伸**（各列で k = s−1 が n_b(k) でkill・
  n > n_b(k) は鳩の巣・被覆機械検証 ALL PASS・n_b 単調で無段差）:

| n ≥ | 5350 | 5760 | 6191 | 6643 | 7117 | 7612 | 8130 | 8671 | 9236 | 9824 | 10437 | 11075 | 11739 | 12428 | 13144 | **13887** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s ≥ | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 | 56 | **57** |

- 次の未処理 moment 生存盤: **k=143 (n=238,666)**（その次は
  k=1362・2679・7887・qの必要値が大きくなるため joint-DP でも重い）。

## 3. エピステミクス

- kill判定は K2227 の2補題（紙証明・K2227 は出版2実装+0250z第三系統+
  0150z第4系統の4実装で検証済み）+ q=3 有限完全列挙（2実装交叉）で
  無条件。~~ただし本項自体の第三者検証は未実施~~ → K2230（0200z）が
第三系統で確認（kill 3実装化）。
- counting-feasible は存在主張ではない。11×11 空盤の勝敗に影響しない
  （放物線盤の計数下界）。**11×11 は UNKNOWN のまま**。
- 実行環境: Node v22.23.5・Python 3.12.14・単一コンテナ（cgroup 実質1コア）。

---
id: K2171
title: "2D列満杯ペア和緩和（R1/R2）の完全列挙: ペア和構造が排除するのは K2166 パリティ族（a≡3 mod 4 境界）のみで、slack≥1 の全 UNSAT 盤と奇数b境界 (5,9)@15 は R1/R2 とも豊富に feasible（(9,15)@27 は R1=11,072,803・R2=4,081,964）——単純組合せルートでは a≡1 mod 4 境界は決着不能 + (5,9)@15 の全14,640配置分類: 全配置が 2+1+1 円を含み cap(5,9)≤14 を別分解から再導出 + DFS完了条件バグ（slack>0 過小計上）を独立DP実装が捕捉"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, column-full, pair-sum, relaxation, complete-enumeration, stabilization-length, strip-theorem, engine, mutual-verification]
aliases: [pairsum relaxation, R1 R2 feasibility, 9x15 boundary feasible, 5x9 classification, parity family exact reach]
relations:
- type: extends
  target: K2167
  note: 境界族（slack 0）のペア和緩和計数は 2d-all2-pairs-20261212（K2167・sumsys.js）が先に出版（b=6:0・b=9:126・b=12:0・b=15:>200,000・b=21:>200,000）。本項は同一緩和を独立実装で再現（b=9 で 126=126・b=6/12 で 0=0 の交叉確認）し、(9,15)@27 を 11,072,803 に精確化、R2（水平4直線禁止）と slack≥1 盤面全表・(5,9)@15 全配置分類を追加した拡張。
- type: extends
  target: K2159
  note: 補題Sのペア和必要条件（3a個のペア和が全域相異なる・2+2共円⟺ペア和一致）を「割当自由緩和問題」として完全列挙した。補題Sの到達範囲の実測による特定。
- type: related
  target: K2166
  note: K2166 パリティ境界定理の到達範囲を実測で確定: R1（ペア和緩和）の非存在はパリティ族（3a=2b−3・b偶数）と一致し、開放側 (9,15)@27・(13,21)@39 は R1/R2 とも多数解を持つ。よってパリティを超える紙議論には 2+1+1/1+1+1+1 円・斜め直線の構造（K2170 の補題が代数的基盤）が必要。
- type: verifies
  target: K2156
  note: cap(5,9) ≤ 14 の上界側を、出版エンジン（列ごとDFS）とは別の分解（R2 集合分割 122 解 × 列割当 120 = 全 14,640 配置の全四点組両述語検査）から再導出。述語ライブラリ（ablib）は共有のため述語レベルでは完全独立ではない。
- type: related
  target: K2170
  note: (5,9)@15 の分類で全配置を殺すのは 2+1+1 円（14,640/14,640）で、K2170 がその判定を代数的に特徴付ける。
artifacts:
- path: research/experiments/2d-pairsum-relaxation-20261212/README.md
  role: proof
  note: 緩和の定義・結果表・分類・バグ捕捉の一次記録
- path: research/experiments/2d-pairsum-relaxation-20261212/scripts/pairsum_relax.js
  role: code
  note: R1/R2 完全列挙 DFS（修正済み・cap・noprecheck 付き）
- path: research/experiments/2d-pairsum-relaxation-20261212/scripts/dp_count.js
  role: code
  note: 独立サブセットDP再計数（バグ検出に使用・10盤面でDFSと完全一致）
- path: research/experiments/2d-pairsum-relaxation-20261212/scripts/classify_59.js
  role: code
  note: (5,9)@15 全配置分類（122 R2解 × 120割当 × C(15,4)両述語）
- path: research/experiments/2d-pairsum-relaxation-20261212/output/relax_r1_a9_b15.json
  role: data
  note: (9,15)@27 R1 = 11,072,803（完走・nodes=37,733,325）
- path: research/experiments/2d-pairsum-relaxation-20261212/output/relax_r1_a7_b12.json
  role: data
  note: (7,12)@21 R1 = 0（全DFS・nodes=53,169・K2166 の独立機械確認）
- path: research/experiments/2d-pairsum-relaxation-20261212/output/classify_59.txt
  role: data
  note: (5,9)@15 分類（2回実行 byte-identical）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の列満杯設定（各列ちょうど3点・T=3a）
  に対する割当自由ペア和緩和 R1（+水平4直線禁止 R2）の完全列挙。
  有限計算（列挙した盤面の集合に対する主張）。R1 非存在 ⟹ UNSAT(a,b)@3a
  は全称含意だが、feasible は判定に使えない。(9,15)@27・(13,21)@39 の
  ゲーム判定は未知のまま。
---

## 主結果

### 1. R1/R2 完全列挙表（2実装交差検証・DFS+サブセットDP）

R1 = 「[1,2b−3] から 3a 個の相異なる値を、幾何的に実現可能な3点組
{v₁<v₂<v₃}（y₂=(v₁+v₃−v₂)/2 整数・0≤y₁<y₂<y₃≤b−1）a 個に分割」
（割当自由・列の x 位置を無視）。妥当な列満杯設定は必ず R1 を満たす
（補題S）。R2 はさらに各 z 値の使用回数 ≤ 3（水平4直線禁止）。

| 盤 | ゲーム側 | R1 | R2 |
|---|---|---|---|
| (1,3)@3 | SAT | 1 | — |
| (3,6)@9 | UNSAT（K2166） | **0** | — |
| (4,9)@12 | SAT | 3,068 | — |
| (5,9)@15 | UNSAT | 126 | 122 |
| (5,10)@15 | UNSAT | 8,360 | 7,984 |
| (5,11)@15 | UNSAT | 214,511 | 204,635 |
| (5,12)@15 | SAT | 2,806,476 | — |
| (6,11)@18 | UNSAT | 13,902 | 11,676 |
| (6,12)@18 | UNSAT | 897,027 | 765,511 |
| (6,13)@18, (6,14)@18 | SAT | ≥100 | — |
| (7,12)@21 | UNSAT（K2166） | **0** | **0** |
| (7,13)@21..(7,21)@21 | 未解決/実行中 | ≥100 / feasible | ≥100（b=13） |
| (9,15)@27 | **開放** | **11,072,803** | 4,081,964 |
| (11,18)@33 他パリティ族 | UNSAT（K2166 紙） | 0（和パリティ事前チェック） | — |
| (13,21)@39 | **開放** | >10⁸（cap打切り） | >10⁸ |

**構造的読み**: R1 の非存在はパリティ族（3a = 2b−3・b 偶数）と正確に一致。
(3,6)@9 と (7,12)@21 は事前チェックなし全 DFS でも 0（K2166 の独立機械確認）。
slack ≥ 1 の全 UNSAT 盤と (5,9)@15 は R1 が豊富——**ペア和構造の到達範囲は
K2166 パリティ定理そのもので、それ以上の paper 証明には 2+1+1 円・
1+1+1+1 円・斜め直線の構造が必要**。(9,15)@27・(13,21)@39（a ≡ 1 mod 4
開放境界）は単純組合せ論（ペア和+水平線）では決着できないことが
完全列挙で確定した。

### 2. (5,9)@15 全配置分類（cap(5,9) ≤ 14 の別分解による再導出）

R2 解 122（集合分割として重複なし）× 5! = 120 割当の全 14,640 配置を
C(15,4) = 1,365 四点組×両 ablib 述語で全文検査:

- **全 14,640 配置が禁止4点組を含む**（違反計 288,202）
- **2+1+1 円: 14,640/14,640**（最初の違反として 13,776）
- 1+1+1+1 円: 14,634 配置・斜め直線: 6,554 配置

完全性: 妥当な列満杯設定 ⟹ R1+R2 充足 ⟺（解、割当）対と一対一対応。
全列挙完了ゆえ妥当設定は存在しない ⟹ UNSAT(5,9)@15 ⟹ cap(5,9) ≤ 14
（下限14の証人と合わせ cap(5,9)=14・position(5)=12 は不変）。
支配的な障害は 2+1+1 円（K2170 が代数的特徴付けを供給）。

### 3. 実装バグの捕捉（相互検証）

初版 DFS の完了条件 `V − unusedCount === T` は最後の3点組配置後に残る
未処理値を「未使用」と数え損ね、slack > 0 の解数を過小計上
（(6,12)@18: 371,835 ← 正 897,027）。独立実装 dp_count.js（サブセットDP）の
照合で検出・修正し、修正後に **10 盤面すべてで2実装完全一致**
（(1,3)=1, (3,6)=0, (5,9)=126, (7,12)=0, (4,9)=3,068, (5,10)=8,360,
(5,11)=214,511, (5,12)=2,806,476, (6,11)=13,902, (6,12)=897,027）。
slack-0 の値は初版から不変。feasibility 判定は全盤面で修正不変
（過小計上は解を失う方向のみ）。検証文化における同種の捕捉の
継続（bitOf→word0→正規化→word1→今回の完了条件で5件目）。

## エピステミック状態

- 解数は完全列挙（「≥」「>」は打切りを明示）。2実装一致・再実行で
  解数・nodes 同一（JSON の ms/date は変動）。
- R1 非存在 ⟹ UNSAT は含意。R1/R2 feasible は何も主張しない。
  **(9,15)@27・(13,21)@39 のゲーム判定は未知のまま**（予想しない）。
- (5,9)@15 分類は完全列挙だが述語は出版 ablib と共有。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

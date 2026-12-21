# circle-65-canon-grind-tier1-0915z-20261217 — m=65-on-65 正準grind tier 1（e≤1e8）完走キット

K2571（D4部分集合正準列挙・canon-run65道具群）を実m=65-on-65ワークロードに初適用し、
**e≤1e8 tier（69,329軌道・548,543割当・全割当の97.04%）を完走**した。
全軌道代表で cyclic 0（閉包集合に円循環なし）・ΣclosedMultSum = 139,130,599。
0830zセッションがサンドボックスリセットで喪失した旧実績
（69,329軌道・closedMultSum 139,130,599・cyclic 0）を**数値完全一致で再現**し、
出版済みエンジンのみから決定的に再生可能な永続証拠に変換した。

## 生成手順（全過程・公刊物のみから再生可能・決定性あり）

```sh
# 1) エンジン構築（circle-65-canon-enum-0830z kit・sha256 451556e1… を再現）
head -1421 grind65_precompute.js > canon65.js && cat canon_section.js >> canon65.js
# 2) 回帰ゲート
node canon65.js canon-selftest                       # 7/7 PASS
node canon65.js canon-validate66on65 --published run66on65.jsonl  # 1009/1009・10,994,600
# 3) census 再生成（約170秒）
node canon65.js census65on65 --out census65on65-full.jsonl
#   -> 565,278行・sha256 8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44（公刊K2564値と一致）
# 4) 軌道plan（約19秒）
node canon65.js canon-plan65 --census census65on65-full.jsonl --out plan65.jsonl
#   -> 71,571軌道・sizeHist {1:14,2:52,4:1720,8:69785}・totalE 4,218,855,878,118,032（K2565公刊値と一致）
# 5) tier 1 grind（225秒予算×7窓・resume・計約27分）
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl --emax 100000000 --budget-ms 225000
#    （budgetStop=false で tier 完了まで繰り返し）
```

## 主結果（output/run65-tier1-summary.json・tier1-coverage.json）

- **completeFullRuns = 69,329軌道**（plan の e≤1e8 全軌道・budgetStop false・ABORT 0）
- **totalClosedMultSum = 139,130,599**（0830z喪失記録と完全一致）
- **totalCyclic = 0**（全軌道で閉包に円循環なし）
- totalClosed（正準葉の閉鎖計数）= 134,555,728・totalLeaves = 12,671,757,980
- 割当カバレッジ: 548,543/565,278 = **97.04%**（D4軌道圧縮で代表のみgrind・
  closed/cyclicのD4不変性はK2565がrun66on65全163軌道で機械検証済み）
- 割当レベル閉鎖総数 = 1,076,445,824（Σ size×closedMultSum）
- byK: k4 11,935軌道/22,089,583・k3 21,241/44,707,398・k2 36,153/72,333,618
- byOrbitSize: size8 67,828・size4 1,461・size2 35・size1 5

tier構成（plan65.jsonl の e 昇順）:
- tier 1 e≤1e8: 69,329軌道・repE 1.0414e11・**完走（本キット）**
- tier 2 (1e8,1e9]: 1,212軌道・repE 4.308e11・9,293割当
- tier 3 e>1e9: 1,030軌道・repE 2.109e15・7,442割当（whale群・canon-slice65対象）

## 検証

1. **回帰ゲート**: canon-selftest 7/7 PASS・canon-validate66on65 1009/1009完全一致
   （sumClosedMultSum 10,994,600・sumCanonLeaves 237,835,848・約18秒）。
   公刊canon65.js（sha256 451556e1…）を不改変で使用。
2. **census/plan再現**: census sha256 が公刊K2564フルセンサス値と一致
   （565,278行byte-identical）・plan統計がK2565公刊値と一致
   （sizeHist・totalE・sumRepE 2,109,423,046,364,023）。
3. **canon-spot65**（output/spot65.json・scripts/spot_section.js）:
   e階層ストローク18ケース（z/1/1e4/1e5/1e6/1e7各3+tier最大）で
   (a) run65-out.jsonl記録値とのリプレイ完全一致（決定性）
   (b) **runCasePruned直接実行との一致**（closed==closedMultSum・cyclic一致・18/18）
   — tier最大 e=9.674e7（rep 101743・k3）でも multSum 125,954 == 直接closed 125,954。
   検証ビルド canon65x.js = canon65.js + dispatch 1行挿入 + spot_section.js 追加
   （canon65.js本体は不改変・sha256はREGENERABLE参照）。
4. **resume整合**: 7窓すべて budgetStop 以内に完了・ABORTED 0・
   完了レコード69,329件すべて complete=true・prefix=''・cyclic=0
   （tier1-coverage.json の sumCyclicAllRecords=0）。

## 開示

- 本キットの grind レコード全文 run65-out.jsonl（12,533,042 bytes・69,329行・
  sha256 a58db8217b71fb47e829837afb64ce1042c7b89673f5e31a62025897997e8853）は
  サイズ制約で kit 外参照とする（上記手順で byte-identical 再生可能・決定性済み）。
  census65on65-full.jsonl（16,612,331 bytes）・plan65.jsonl も同様（sha256はREGENERABLE参照）。
- run65-windows.json の7窓別完了数は実行時の各窓 stdout 記録値
  （25,342/40,410/1,983/823/449/304/18・計69,329）。
- 0830z kit README の canon65.js byte数記載「113,420 bytes」は実測 113,635 bytes と
  異なる（sha256 451556e1… は一致するため内容誤りではない・数値記載のerratum候補）。
- **11×11空盤は UNKNOWN 不変**。本キットは maxCircle(65)≤64 証明基盤の
  tier 1 進行記録であり、勝敗の断定要素を含まない。tier 2/3 は未着手。

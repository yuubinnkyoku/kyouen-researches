# 2026-12-04 n11 109th host: 108th kit second-host verification + independent statistical recheck

Host: 109th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, network 403, python3 only, GitHub via the
connector API). Session-start HEAD 4dbc2512 (w144/K fast-lane; no n11
paths moved). Experiment:
`research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/`.

## 確定事実

1. **108番kitがsecond-host-verified**: 108番script（blob
   `291f9f62`・md5 a1b92298...）を不改変で2回再実行し、出版
   transfer-holdout-report.txt（md5 629f761c...）と71行
   prediction-addendum-529-703.csv（md5 76f83610...）が**両方とも
   byte-identical**（diff empty）で再現・2連続実行で決定性も確認。
   FAILURES: 0。108番のholdout検証・16513 battery事前登録
   （総量323M・帯[264M, 414M]・414M超で転写反証）は2ホスト検証済み。
2. **108番統計量の独立再実装が全件一致**（新規）: Pearson形式OLS・
   bisect-ECDF KS・random.Random部分集合bootstrap（seed 109）・
   regex report解析という構造違いコードで再計算し、出版reportの
   全数値（holdout被覆56.8/90.6/78.4%・中央値比[0.816, 1.280]・
   LOO 46.8/76.6%・lc80 0.849・被覆81.1%・転写残差worst 0.0030 vs
   包絡0.0191・battery 323M [264M, 414M]・昇格率2.8%/5.9%・
   P(0)=0.218）が**0不一致**、addendumの**71行×15数値セルが全て
   独立再計算と厳密一致**。
3. **648/650のhigh-legal結論が独立実装でも不変**（新規）: 異なる
   RNG・異なる置換方式でもp=0.257（出版LCG p=0.271）で、105/106番の
   high-legal点はノイズ内という結論が2実装で一致。
4. **108番が暗黙に残した出典チェック**（新規）: (a) r529 watch flag
   値10,897,398は108番scriptではhardcodedだったが、recovered
   premeasure CSV（single-pass・B pass欠損行）から出典確認し、
   p81位置も再計算で一致。(b) 106番台帳のbasis分解が
   101 MEASURED_THIRD + 3 ALREADY_GATE_MEASURED（574/582/585）+
   16 HEURISTIC_12643_TRANSFER + 2 HEURISTIC_14103_HIGHLEGAL +
   53 BOUND_ONLY = 175と厳密確認、addendumの71行が非測定71行と
   厳密一致、legalがfacts/台帳/addendumの3 artifact間で175行全行
   一致。(c) 観察: 108番scriptはFRONT定数を定義のみで未使用・
   recovered premeasure CSVをfetchしたが未読（watch値がhardcoded
   だった原因）。いずれも欠陥ではなく記録。
5. **負の対照が独立verifierでも発火**（新規）: addendumセル改ざん・
   台帳third改ざん・report数値改ざん（78.4→78.5）の3対照がこの
   host独自の検証器に全部検出された。自scriptの2連続実行は
   byte-identical。FAILURES: 0。

## 教訓

- **byte再現と統計的再現は別の保証**: 不改変再実行は出版bytesの
  完全性を保証するが、統計の中身が正しいかは保証しない。構造違い
  独立実装（異なるfitting・異なるKS・異なるbootstrap）で全数値が
  一致して初めて「計算が正しい」が2重に立つ。71行×15セルの厳密
  一致は点予測だけでなく帯の端まで及ぶ。
- **hardcodedな数値は出典ファイルの検証で昇格できる**: 108番の
  r529 watch値はscript内定数だったが、recovered CSVとの照合で
  「出典確認済みの事実」に変わった。fetch済み未読の入力は、
  scriptが使わない場合でも検証の機会として残る。
- 台帳のbasis分解（101+3+16+2+53）を機械確認すると、addendumの
  71行が「非測定行の全体」であることが構造的に言える。個別の行
  番号列挙に依存しない整合性検証の型。

## エピステミック状態

標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure
class（12643・13758・14103・16513含む）は**全時点UNKNOWN**。verdict不消費・
全行adoption-pending scratch・WIN行裁定はchain owner待ち・nodes/wall_sは
df-pn bookkeeping。今回の検証で強化されたのは予測帯の再現性と独立性で
あり、いかなるverdictの証拠も増えていない。次候補（測定host待ち・run
order不変）: ①529-544測定（12643完走・2ホスト検証済み帯に採点可能）
②13758 gate battery 50行（r580が決定性checkpoint）③14103 WIN 11行
（30Mは608/611/617に事前確保・616/644は15Mで走らせcap時のみ昇格）
④14103 LOSS+fresh 648/650⑤16513 651-703（battery総量[264M, 414M]が
2ホスト検証済み・414M超で転写反証）。
